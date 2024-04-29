import gdb
from .dump_format import *
from .scanner import  DynamicVScan

_tracker_original_state={}
class CacheTracker:
    _tracker_original_state={}
    def AUTOLOCK_MODE(self):
        return True
    def DUMP_TARGET(self):
        return "1,l2"
    def TRACKER_MODE(self):
        return "1_hit"
    def DROP_UNSECURE(self):
        return True
    def TRACKER_ADD_ORIGIN(self):
        return False
    def FIN_TRACK_CMD(self):
       return "monitor exec:print(system.cpu_cluster[1].l2.tags.finishTracking())"
    def TRACK_CMD(self):
        return "monitor exec:system.cpu_cluster[1].l2.tags.startTracking()"
    def SCAN(self)->  DynamicVScan:
        return None
    def init_cache_tracker(self):
        self.SCAN().register_none("dump_noise")
  #SCAN DATA

    def scan_add_dump(self,name,dump):
        #scan.add_dump_info(dump)
        state_list=None
        if self.AUTOLOCK_MODE() and False:
            state_list=n_hit_per_set(dump,self.DROP_UNSECURE())
        else:
            state_list=one_hit_per_set(dump,self.DROP_UNSECURE())
        if(name=="None"):
            self.SCAN().add_kep_state_list(name,state_list[0]+state_list[1])
        else:
            self.SCAN().add_kep_state_list(name,state_list[0])
            self.SCAN().add_kep_state_list("dump_noise",state_list[1])
    def scan_add_track(self,name,dump,orig_state):
        state_list=None
        print(self.TRACKER_MODE())
        state_list=tag_tracker_dump(dump,self.TRACKER_MODE()
                                    ,orig_state,self.DROP_UNSECURE()
                                    ,self.TRACKER_ADD_ORIGIN())
        for detectable_st,noisy_st in state_list:
            #None count as 2 seprate point
            self.SCAN().add_kep_state_list(name,detectable_st)
            #Dump noise sistematically to avoid statistical anomaly
            self.SCAN().add_kep_state_list("dump_noise",noisy_st)
    #Tracking
    def isTracking(self):
        for k in self._tracker_original_state:
            if self._tracker_original_state[k]!=None:
                return True
        return False 
    def startTracking(self,unknown=False):
        
        #Finishing all the tracker
        self.finishTrackingCurr(fill_unknown=False)
        
        name =self.name()
        if unknown:
            name=""#using an empty name
        self._tracker_original_state[name]=dump_cache(self.DUMP_TARGET())
        gdb.execute(self.TRACK_CMD())
    def finishTrackingName(self,name,cancel=False,fill_unknown=True):
        
        if name in self._tracker_original_state:
            dump=gdb.execute(self.FIN_TRACK_CMD(), to_string=True)
            if not cancel:
                #if name="" it is a special name that mean that the exit name 
                # will determine to which class it belongs
                kep_name=self.name() if name=="" else name
                if name=="" and not fill_unknown:
                    #in this cases we are not autorized to fill unknown name
                    print("Automatically canceling pending unkownTracker")
                elif kep_name!="":
                    print("adding tracker with name",kep_name)
                    self.scan_add_track(kep_name,dump,self._tracker_original_state[name])
                else:
                    print("ILLEGAL UNKNOWTRACKER is finishing another unkownTracker")
            self._tracker_original_state[name]=None
    def finishTrackingCurr(self,cancel=False,fill_unknown=True):
        for k in self._tracker_original_state:
            if self._tracker_original_state[k]!=None:
                self.finishTrackingName(k,cancel,fill_unknown)
    def finishTracking(self):
        self.finishTrackingName(self.name())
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
    def dump(self):
        print("dumping cache :",self.name())
        dump=dump_cache(self.DUMP_TARGET())
        self.scan_add_dump(self.name(),dump)
    def dump_diff(self):
        diff_block=[]
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(self.DUMP_TARGET())
            for b in blocks:
                if not b in self._dump_blocks:
                    diff_block.append(b)
            #Not processing differential dump
            self.scan_add_dump(self.name(),diff_block)
    def dump_accumulate(self):
        #avoid delay label influence
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(self.DUMP_TARGET())
            for b in self._dump_blocks:
                if not b in blocks:
                    blocks.append(b)
            self.scan_add_dump(self.name(),blocks)
    def pre_dump(self):
        print("pre_dumping cache :",self.name())
        self._dump_blocks=gdb_mem.dump_cache(self.DUMP_TARGET())
    def dump_none(self):
        print("dumping cache :","None")
        blocks=dump_cache(self.DUMP_TARGET())
        self.scan_add_dump("None",blocks)