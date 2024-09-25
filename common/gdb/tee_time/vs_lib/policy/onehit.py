from .policy import VictimScanPolicyBase,KDS_Base
#from dump_helper.cache import CacheDumpHelper
#CacheEntry=CacheDumpHelper.CacheEntry

class One_Hit_VSPolicy(VictimScanPolicyBase):
    def descr(self):
        return "1hit"
    class One_Hit_KDS(KDS_Base):
        def __init__(self,cset):
            self.cset=cset
        def __eq__(self,other):
            if type(self)!=type(other):
                return False
            return self.cset==other.cset 
        def __gt__(self,other):
            return self.cset>other.cset
        def __hash__(self) -> int:
            return (self.cset).__hash__()
        def __str__(self) -> str:
            return f"(0x{self.cset:x})"
        def __repr__(self) -> str:
            return self.__str__()
        def __config__(self):
            return hex(self.cset)
    @staticmethod
    def match(code,*args, **kwargs):
        if(not "1hit" in code):
            return None
        else:
            return One_Hit_VSPolicy(*args, **kwargs)
    def __init__(self,*args, **kwargs):
        super().__init__(*args, **kwargs)
    def assoc(self):#from a cache Dump Helper
        return self.dump_helper.assoc
    
    #state:
    #-k:cset
    #-value:list(assoc)
    #
    # return list of tuple (KDS,addr)
    def emit_kds_for_cset(self, cset,cset_st):
        addrs=[w for w in cset_st if w!=None]
        kds=One_Hit_VSPolicy.One_Hit_KDS(cset)
        kep_list=[(kds,addrs)]
        noise_list=[]
        return kep_list,noise_list
    def emit_kds_for_update(self,state:dict,update_entry):
        cset=update_entry.cset
        if not cset in state:
            return [],[]
        return self.emit_kds_for_cset(cset,state[cset])
    def emit_kds_for_state(self,state:dict):
        kep_out,noise_out=[],[]
        for cset in state:
            _kep,_noise=self.emit_kds_for_cset(cset,state[cset])
            kep_out+=_kep
            noise_out+=_noise
        return kep_out,noise_out