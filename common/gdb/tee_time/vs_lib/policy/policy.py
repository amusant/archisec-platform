import gdb
import gdb_mem
from gdb_mem import GdbAddr
import re
class DumpHelper:
    def entries_to_state(self,list_entry):
        return {}
    def update_state(self,state:dict,entry):
        return {}
    def dump_to_entries(self,dump:str):
        return []
    def tracker_to_entries(self,dump:str):
        return []
class _VictimScanPolicyBase:
    def tracker(self,tracker_dump:str,init_state_dump:str):
         return [[]],[[]]
    def dump(self,dump_data:str):
        return [],[]
class KDS_Base:
    def __config__(self):#report the attak unique config/id
        return "EMPTY_KDS_ID"
class VictimScanPolicyBase(_VictimScanPolicyBase):
    @staticmethod
    def match(code,*args, **kwargs)->_VictimScanPolicyBase:
        return None
    @classmethod
    def __all_subclasses(cls):
        return set(cls.__subclasses__()).union(
                [s for c in cls.__subclasses__() for s in c.__all_subclasses()])
    @staticmethod
    def all_subclasses():
        return VictimScanPolicyBase.__all_subclasses()
    @staticmethod
    def match_policy(code,*args, **kwargs)-> _VictimScanPolicyBase:
        for cls in VictimScanPolicyBase.all_subclasses():
            m=cls.match(code,*args, **kwargs)
            if type(m)!=type(None):
                return m
        print("No vs policy found for",code)
        return None
    def descr(self):
        return "BasePolicy: incomplete"
    def __init__(self,dump_helper:DumpHelper,reject_unsecure,add_orig_state=False) -> None:
        self.kep_out=[]
        self.dump_helper=dump_helper
        self.reject_unsecure=reject_unsecure
        self.continuous=False
        self.noisy_out=[]
        self.add_orig_state=add_orig_state
    def init_kds_output(self):
        self.kep_out=[]
        self.noisy_out=[]
    
    #DICT definition
    #key: KDS
    #value: list of GdbAddr
    
    
    #cache state
    #k:index
    #value: list(assoc) of GdbAddr|None
    
    
    #entries:
    #POLICY overide function
    def emit_kds_for_update(self,state:dict,update_entry):
        return [((update_entry.cset,),[update_entry.addr])]#list of tuple (KDS,addr)
    def emit_kds_for_state(self,state:dict):
        return []
    
    
    def output_dict_add(self,out,kds,list_addr):
        if not kds in out:
            out[kds]=list_addr
        else:
            out[kds]+=list_addr
    def output_dict_to_kds_list(self,out_d,key_fun=lambda k:k):
        out_list=[]
        for k,la in out_d.items():
            out_list.append((k,la))
        sorted(out_list,key=lambda x:key_fun(x[0]))
        return out_list
    def tracker(self,tracker_dump:str,init_state_dump:str):
        #return a list of (KDS,list_of_addr) for KEP and for Dump_Noise
        self.init_kds_output()
        init_state_entries=self.dump_helper.dump_to_entries(init_state_dump)
        tracker_entries=self.dump_helper.tracker_to_entries(tracker_dump)
        state=self.dump_helper.entries_to_state(init_state_entries)
        
        kep_out={}
        noise_out={}
        kds_touched_secure=set()
        if self.continuous:
            kep_out=[]
            noise_out=[]
        if self.add_orig_state:
            kds_list,noise_kds_list=self.emit_kds_for_state(state)
            if self.continuous:
                 kep_out.append(kds_list)
                 noise_out.append(noise_kds_list)
            else:
                for kds,addrs in kds_list:
                    self.output_dict_add(kep_out,kds,addrs)
                for kds,addrs in noise_kds_list:
                    self.output_dict_add(noise_out,kds,addrs)
                    
        for e in tracker_entries:
            self.dump_helper.update_state(state,e)
            ukds_list,noise_ukds_list=self.emit_kds_for_update(state,e)
            if self.continuous:#add all KDS associated with state
                if e.secure():
                    for kds,addrs in ukds_list:#adding KDS to
                        kds_touched_secure.add(kds)
                kds_list,noise_kds_list=self.emit_kds_for_state(state)
                kep_out.append(kds_list)
                noise_out.append(noise_kds_list)
            else: #only add recent update

                if self.reject_unsecure:#reject unsecure
                    if not e.secure():
                        noise_ukds_list=noise_ukds_list+ukds_list
                        ukds_list=[]
                #treat output as a single dict(each KDS is unique an addres accumulate)
                for kds,addrs in ukds_list:
                    self.output_dict_add(kep_out,kds,addrs)
                for kds,addrs in noise_ukds_list:
                    self.output_dict_add(noise_out,kds,addrs)
        if self.continuous:
           
            if self.reject_unsecure:
                _kep_out,_noise_out=[],noise_out
                for list_kds in _kep_out:
                    _new_kep_l,_new_noise_l=[],[]
                    for kds,addrs in list_kds:
                       if kds in kds_touched_secure:
                           _new_kep_l.append((kds,addrs))
                       else:
                            _new_noise_l.append((kds,addrs))
                    _kep_out.append(_new_kep_l)
                    _noise_out.append(_new_noise_l)
                return _kep_out,_noise_out
            else:  
                return kep_out,noise_out
        else:
            return [self.output_dict_to_kds_list(kep_out)],[self.output_dict_to_kds_list(noise_out)]
    def dump(self,dump_data:str):
        self.init_kds_output()
        dump_entries=self.dump_helper.dump_to_entries(dump_data)
        dump_state=self.dump_helper.entries_to_state(dump_entries)
        kds_list,noise_kds_list=self.emit_kds_for_state(dump_state)
        return [kds_list],[noise_kds_list]
        #we can ignore

