import re
from .policy import VictimScanPolicyBase,KDS_Base
#from dump_helper.cache import CacheDumpHelper
#CacheEntry=CacheDumpHelper.CacheEntry

class N_Hit_VSPolicy(VictimScanPolicyBase):
    def descr(self):
        if hasattr(self,"_match_code"):
            return self._match_code
        if self.incl():
            return f"nhit_incl_rej{self.reject_assoc}"
        elif self.excl():
            return f"nhit_excl_rej{self.reject_assoc}"
        else:
            return f"nhit_rej{self.reject_assoc}"
    @staticmethod
    def match(code,*args, **kwargs):
        if(not "nhit"in code):
            return None
        incl_excl=""
        if "incl" in code:
            incl_excl="incl"
        if "excl" in code:
            incl_excl="excl"
        
            
        #reject
        rej_assoc=0
        m=re.search(r"_rej(\d+)",code)
        if m:
            rej_assoc=int(m.group(1))
            
        policy=N_Hit_VSPolicy(incl_excl,rej_assoc,*args,**kwargs)
        if "poly" in code:
            m=re.search(r"_poly(\d+)",code)
            if m:
                policy.poly_sample=True
                policy.sample_period=int(m.group(1))
        elif "cont" in code:
            m=re.search(r"_cont(\d+)",code)
            if m:
                policy.continuous=True
                policy.sample_period=int(m.group(1))
        if "_in_" in code:
             policy.ignore_out=True
        policy._match_code=code
        return policy
    class N_Hit_KDS (KDS_Base):
        def __init__(self,cset,cway):
            self.cset=cset
            self.cway=cway
        def __eq__(self,other):
            if type(self)!=type(other):
                return False
            return self.cset==other.cset and self.cway==other.cway
        def __gt__(self,other):
            return self.cway>other.cway
        def __hash__(self) -> int:
            return (self.cset,self.cway).__hash__()
        def __str__(self) -> str:
            return f"(0x{self.cset:x},{self.cway})"
        def __repr__(self) -> str:
            return self.__str__()
        def __config__(self):
            return hex(self.cset)
    def incl(self):
        return self.incl_excl=="incl"
    def excl(self):
        return self.incl_excl=="excl"
    def __init__(self,incl_excl="",reject_assoc=0,*args, **kwargs):
        self.reject_assoc=reject_assoc
        self.incl_excl=incl_excl
        self.ignore_out=False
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
        oway=len(addrs)
        
        kds=N_Hit_VSPolicy.N_Hit_KDS(cset,oway)
        kep_list=[(kds,addrs)]
        noise_list=[]
        incl_kds=[(N_Hit_VSPolicy.N_Hit_KDS(cset,w),addrs)for w in range(1,kds.cway)]
        #incl_excl
        if self.incl():
            kep_list+=incl_kds
        elif self.excl():
            noise_list+=incl_kds
        #reject assoc
        kep_list=[(kds,addr) for kds,addr in kep_list if kds.cway>self.reject_assoc]
        #adding complementary to noise_list
        noise_list+=[(kds,addr) for kds,addr in kep_list if kds.cway<=self.reject_assoc]
        if len(noise_list)>0:
            raise BaseException("error noise list filled (NHIT)")
        return kep_list,noise_list
    def emit_kds_for_update(self,state:dict,update_entry):
        cset=update_entry.cset
        if not cset in state:
            return [],[]
        if self.ignore_out and update_entry.OUT():
            return [],[]
        return self.emit_kds_for_cset(cset,state[cset])
    def emit_kds_for_state(self,state:dict):
        kep_out,noise_out=[],[]
        for cset in state:
            _kep,_noise=self.emit_kds_for_cset(cset,state[cset])
            kep_out+=_kep
            noise_out+=_noise
        return kep_out,noise_out