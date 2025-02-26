import gdb
from .policy.policy import VictimScanPolicyBase
from .policy.nhit import N_Hit_VSPolicy
from .policy.onehit import One_Hit_VSPolicy
from .dump_helper.cache import CacheDumpHelper
from .scanner import  DynamicVScan
from .kep import KEP
from .kep_base_toolbox import KEP_BaseBp
_tracker_original_state={}

class CacheTracker_SimpleCommand(gdb.Command):
    def __init__ (self,command:str,func):
        self._command = command
        self._func = func
        super (CacheTracker_SimpleCommand, self).__init__ (command,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        self._func(arg)

class CacheTracker:    
    def CLUSTER_TARGET(self):
        return "1"
    def CACHE_TARGET(self):
        return "l2"
    def DUMP_TARGET(self):
        return f"{self.CACHE_TARGET()},{self.DUMP_TARGET()}"
    def DUMP_CACHE_CMD(self):
        return f"monitor dumpCacheRaw:{self.CLUSTER_TARGET()},{self.CACHE_TARGET()}"
    def FIN_TRACK_CMD(self):
       return f"monitor exec:print(system.cpu_cluster[{self.CLUSTER_TARGET()}].{self.CACHE_TARGET()}.tags.finishTracking())"
    def FLUSH_CACHE_CMDS(self):
       return [f"monitor exec:print(system.cpu_cluster[{self.CLUSTER_TARGET()}].{self.CACHE_TARGET()}.memEvict())" ]
    def TRACK_CMD(self):
        return f"monitor exec:system.cpu_cluster[{self.CLUSTER_TARGET()}].{self.CACHE_TARGET()}.tags.startTracking()"
    def SCAN(self)->  DynamicVScan:
        return None
    def VS_POLICY(self) -> VictimScanPolicyBase:
        return None
    def init_cache_tracker(self):
        self.SCAN().register_none("dump_noise")
        self._is_tracking=False
        self._tracker_original_state=None
        self._tracker_label_kep=None
        self._sampler_map={}
        CacheTracker_SimpleCommand("CacheTracker_start",self.cmd_start)
        CacheTracker_SimpleCommand("CacheTracker_stop",self.cmd_stop)
        CacheTracker_SimpleCommand("CacheTracker_flush",self.cmd_flush)
    #SCAN DATA
    def scan_add_kds(self,names:list,kds_list):
        for name in names:
            self.SCAN().add_kep_state_list(name,kds_list)
    def scan_add_dump(self,names:list,dump):
        #scan.add_dump_info(dump)
        state_list=None
        print("VictimScan Policy:",self.VS_POLICY().descr())
        kep_kds,noise_kds=self.VS_POLICY().dump(dump)
        for kds_list in kep_kds:
            self.scan_add_kds(names,kds_list)
        for noise_kds_list in noise_kds:
            self.scan_add_kds(["dump_noise"],noise_kds_list)
    def scan_add_diff_dump(self,names,dump,pre_dump):
        #scan.add_dump_info(dump)
        state_list=None
        print("VictimScan Policy:",self.VS_POLICY().descr())
        pre_kep_kds,pre_noise_kds=self.VS_POLICY().dump(pre_dump)
        kep_kds,noise_kds=self.VS_POLICY().dump(dump)
        for i in range(min(len(kep_kds),len(pre_kep_kds))):
            post_kds=kep_kds[i]
            pre_kds=pre_kep_kds[i]
            diff_kep_kds=[kds for kds in post_kds if kds not in pre_kds]
            self.scan_add_kds(names,diff_kep_kds)
        self.scan_add_kds(["dump_noise"],noise_kds)
        self.scan_add_kds(["dump_noise"],pre_noise_kds)
    def scan_add_track(self,names,dump,orig_state):
        state_list=None
        print("VictimScan Policy:",self.VS_POLICY().descr())
        kep_kds,noise_kds=self.VS_POLICY().tracker(dump,orig_state)
        if(len(kep_kds)==0):
            print("EMPTY KEP DUMP list: no dump produced by tracker")
        if(len(noise_kds)==0):
            print("EMPTY KEP NOISE DUMP list: no noise dump produced by tracker")
        for kds_list in kep_kds:
            if(len(kds_list)==0):
                print("NO KDS in KEP DUMP produced by tracker")
            self.scan_add_kds(names,kds_list)
        for noise_kds_list in noise_kds:
            self.scan_add_kds(["dump_noise"],noise_kds_list)
            
    #SAMPLE tool
    def startSample(self,kep:KEP,period:int,bp:KEP_BaseBp):
        name=kep.getName()
        if not name in self._sampler_map:
            self._sampler_map[name]=bp
            #creating the first samping period
            print("Creating sample stepBP with period",period)
            bp.step_create(period)
        else:
            print("ERROR:", name,"is already samping")
    def finishSample(self,kep:KEP,bp:KEP_BaseBp):
        name=kep.getName()
        if name in self._sampler_map:
            main_bp=self._sampler_map[name]
            step_bp=main_bp.step_bp
            step_bp.enabled=False#disabling step BP
            del self._sampler_map[name]
        else:
             print("ERROR:", name,"is already samping")
              
            
    #Tracking
    def isTracking(self):
        return self._is_tracking
    def startTracking(self,kep:KEP,unknown=False):
        
        #Finishing all the tracker
        self.finishTracking(kep,fill_unknown=False)
        
        name =kep.name()
        if unknown:
            self._tracker_label_kep=None
        else:
            self._tracker_label_kep=kep
        self._tracker_original_state=self._call_dump()
        self._call_start_tracker()
        self._is_tracking=True
    def getTrackerKEPNames(self,end_kep):
         #if label_kep is not define we have
        #to try with the end_kep
        
        label_kep=self._tracker_label_kep
        if type(label_kep) is list:#Special behavior where label kep is a list of name
            return label_kep
        #labelling KEP is label_kep if defined and a type KEP
        labeling_kep=end_kep if label_kep is None else label_kep
        return labeling_kep.getNames()
    def finishTracking(self,end_kep:KEP,cancel=False,fill_unknown=True):
        if self.isTracking():
            dump=self._call_close_tracker()
            if not cancel:
                names=self.getTrackerKEPNames(end_kep)
                if self._tracker_label_kep is None and not fill_unknown:
                    #in this cases we are not autorized to fill unknown name
                    print("Automatically canceling pending unkownTracker")
                elif (len(names)>0):
                    #effecitvely one name is at least present
                    print("adding tracker with names",names)
                    self.scan_add_track(names,dump,self._tracker_original_state)
                else:
                    print("ILLEGAL UNKNOWTRACKER is finishing another unkownTracker")
            self._tracker_original_state=None
            self._tracker_label_kep=None
            self._is_tracking=False

    def trackerRename(self,kep:KEP):
        if self.isTracking():
            self._tracker_label_kep=kep
    def trackerAddName(self,kep:KEP):
        if self.isTracking():
            if self._tracker_label_kep is None:
                self._tracker_label_kep=kep
            elif type(self._tracker_label_kep) is list:
                self._tracker_label_kep+=kep.getNames()
            else:
                self._tracker_label_kep=self._tracker_label_kep.getNames()+kep.getNames()
    #DUMP
    def dump_name(self,name):
        print("dumping cache :",name)
        data=self._call_dump()
        self.scan_add_dump([name],data)
    def dump(self,kep:KEP):
        names=kep.getNames()
        print("dumping cache :",names)
        data=self._call_dump()
        self.scan_add_dump(names,data)
        
    def dump_none(self):
        self.dump_name("None")

    #OLD DUMP FUNCTION NOT UPDATED:    
    def dump_diff(self,kep:KEP):
        diff_block=[]
        if hasattr(self,"_pre_dump_data"):
            blocks=self._call_dump()
            #Not processing differential dump
            self.scan_add_dump(kep.name(),diff_block)
    def dump_accumulate(self,kep):
        #avoid delay label influence
        if hasattr(self,"_dump_blocks"):
            blocks=self._call_dump()
            for b in self._dump_blocks:
                if not b in blocks:
                    blocks.append(b)
            self.scan_add_dump(kep.name(),blocks)
    def pre_dump(self,kep):
        print("pre_dumping cache :",kep.name())
        self._pre_dump_data=self._call_dump()
    #manual testing command
    def cmd_start(self,args):
        self._call_start_tracker()
    def cmd_stop(self,args):
        out=self._call_close_tracker()
        if args=="":
            args="track_out.log"
        with open(args,"w+") as f:
            f.write(out)
    def cmd_flush(self,args):
        print(type(self),getattr(self,"_call_cache_flush"))
        self._call_cache_flush()
    ##INTERFACE WITH GEM5
    def _call_get_tick(self):
        return self.getTick()
    def _call_dump(self):
        out=gdb.execute(self.DUMP_CACHE_CMD(), to_string=True)
        return f"tick={self._call_get_tick()};\n"+out
    def _call_start_tracker(self):
        return gdb.execute(self.TRACK_CMD())
    def _call_close_tracker(self):
        return gdb.execute(self.FIN_TRACK_CMD(), to_string=True)
    def _call_cache_flush(self):
        for cmd in self.FLUSH_CACHE_CMDS():
            gdb.execute(cmd)