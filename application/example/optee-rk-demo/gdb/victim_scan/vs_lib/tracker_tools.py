import gdb
from .dump_format import *
from .policy.policy import VictimScanPolicyBase
from .policy.nhit import N_Hit_VSPolicy
from .policy.onehit import One_Hit_VSPolicy
from .dump_helper.cache import CacheDumpHelper
from .scanner import  DynamicVScan

_tracker_original_state={}
class CacheTracker:
    _tracker_original_state={}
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
    def TRACK_CMD(self):
        return f"monitor exec:system.cpu_cluster[{self.CLUSTER_TARGET()}].{self.CACHE_TARGET()}.tags.startTracking()"
    def SCAN(self)->  DynamicVScan:
        return None
    def VS_POLICY(self) -> VictimScanPolicyBase:
        return None
    def init_cache_tracker(self):
        self.SCAN().register_none("dump_noise")
  #SCAN DATA

    def scan_add_dump(self,name,dump):
        #scan.add_dump_info(dump)
        state_list=None
        print(self.VS_POLICY().descr())
        kep_kds,noise_kds=self.VS_POLICY().dump(dump)
        self.SCAN().add_kep_state_list(name,kep_kds)
        self.SCAN().add_kep_state_list("dump_noise",noise_kds)
        
    def scan_add_track(self,name,dump,orig_state):
        state_list=None
        print(self.VS_POLICY().descr())
        kep_kds,noise_kds=self.VS_POLICY().tracker(dump,orig_state)
        for kds_list in kep_kds:
            self.SCAN().add_kep_state_list(name,kds_list)
        for noise_kds_list in noise_kds:
            self.SCAN().add_kep_state_list("dump_noise",noise_kds_list)
    #Tracking
    def isTracking(self):
        for k in self._tracker_original_state:
            if self._tracker_original_state[k]!=None:
                return True
        return False 
    def startTracking(self,kep,unknown=False):
        
        #Finishing all the tracker
        self.finishTrackingCurr(kep,fill_unknown=False)
        
        name =kep.name()
        if unknown:
            name=""#using an empty name
        self._tracker_original_state[name]=self.__call_dump()
        self.__call_start_tracker()
    def finishTrackingName(self,kep,name,cancel=False,fill_unknown=True):
        
        if name in self._tracker_original_state:
            dump=self.__call_close_tracker()
            if not cancel:
                #if name="" it is a special name that mean that the exit name 
                # will determine to which class it belongs
                kep_name=kep.name() if name=="" else name
                if name=="" and not fill_unknown:
                    #in this cases we are not autorized to fill unknown name
                    print("Automatically canceling pending unkownTracker")
                elif kep_name!="":
                    print("adding tracker with name",kep_name)
                    self.scan_add_track(kep_name,dump,self._tracker_original_state[name])
                else:
                    print("ILLEGAL UNKNOWTRACKER is finishing another unkownTracker")
            self._tracker_original_state[name]=None
    def finishTrackingCurr(self,kep,cancel=False,fill_unknown=True):
        for k in self._tracker_original_state:
            if self._tracker_original_state[k]!=None:
                self.finishTrackingName(kep,k,cancel,fill_unknown)
    def finishTracking(self,kep):
        self.finishTrackingName(kep,kep.name())
    def trackerRename(self,name):
        if name in self._tracker_original_state:
            if self._tracker_original_state[name]!=None:
                #Prevent orriding an existing scan with the same name
                return
        #we can thus rename 
        l=list(self._tracker_original_state.keys())
        for k in l:
            if self._tracker_original_state[k]!=None:
                if k!=name:
                    print("renaming",k ,"to",name)
                    self._tracker_original_state[name]=self._tracker_original_state[k]
                    self._tracker_original_state[k]=None
                
    #DUMP
    def dump_name(self,name):
        print("dumping cache :",name)
        data=self.__call_dump()
        self.scan_add_dump(name,data)
    def dump(self,kep):
        self.dump_name(kep.name())
        

    def dump_none(self):
        self.dump_name("None")

    #OLD DUMP FUNCTION NOT UPDATED:    
    def dump_diff(self,kep):
        diff_block=[]
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(self.DUMP_TARGET())
            for b in blocks:
                if not b in self._dump_blocks:
                    diff_block.append(b)
            #Not processing differential dump
            self.scan_add_dump(kep.name(),diff_block)
    def dump_accumulate(self,kep):
        #avoid delay label influence
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(self.DUMP_TARGET())
            for b in self._dump_blocks:
                if not b in blocks:
                    blocks.append(b)
            self.scan_add_dump(kep.name(),blocks)
    def pre_dump(self,kep):
        print("pre_dumping cache :",kep.name())
        self._dump_blocks=gdb_mem.dump_cache(self.DUMP_TARGET())
    ##INTERFACE WITH GEM5
    def __call_dump(self):
        return gdb.execute(self.DUMP_CACHE_CMD(), to_string=True)
    def __call_start_tracker(self):
        return gdb.execute(self.TRACK_CMD())
    def __call_close_tracker(self):
        return gdb.execute(self.FIN_TRACK_CMD(), to_string=True)
        