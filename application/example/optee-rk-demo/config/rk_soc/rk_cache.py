import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
import math
from common import ObjectList
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big
from m5.util.fdthelper import *
import m5.debug
from common.Caches import *
from common import ObjectList
class CacheHelper():
    _autolock_policy_type=None
    def ccsidr(self):
        ccsidr=0x0
        #CCSIDR
        #NumSets, bits [27:13]
        #   (Number of sets in cache) - 1,  
        #   therefore a value of 0 indicates 1 set in the cache.
        #   The number of sets does not have to be a power of 2.
        ccsidr|=((int(self.size)//int(self.assoc)//64)-1)<<13
        #Associativity, bits [12:3]
        #   (Associativity of cache) - 1, 
        #   therefore a value of 0 indicates an associativity of 1. 
        #   The associativity does not have to be a power of 2.
        ccsidr|=(int(self.assoc-1))<<3
        #LineSize, bits [2:0]
        #   (Log2(Number of bytes in cache line)) - 4. For example:
        #   
        #   For a line length of 16 bytes: Log2(16) = 4, LineSize entry = 0. This is the minimum line length.
        #   For a line length of 32 bytes: Log2(32) = 5, LineSize entry = 1.
        #64 byte line
        ccsidr|=(int(math.log2(64))-4)<<(0)
        return ccsidr
    def autolock_tags(self):
            if type(self.tags)!=AutoLockTags:
                self.tags=AutoLockTags(tags=self.tags)
    def autolock_policy(self,l2=None):
        base_policy=self.replacement_policy
        if type(l2)!=type(None):
            self.replacement_policy=self._autolock_policy_type(l2_policy=l2.replacement_policy)
        else:
            self.replacement_policy=self._autolock_policy_type()
        self.replacement_policy.policy=base_policy
    def tag_tracker(self):
        if type(self.tags)!=TagTracker:
                self.tags=TagTracker(tags=self.tags)
    def has_autolock(self):
        if hasattr(self,"_autolock_policy_type"):
            return self._autolock_policy_type!=None    


class AXX_RK3399_L2XBar(CoherentXBar):
    # 512-bit crossbar by default
    width = 64

    # Assume that most of this is covered by the cache latencies, with
    # no more than a single pipeline stage for any packet.
    frontend_latency = 1
    forward_latency = 0
    response_latency = 1
    snoop_response_latency = 1

    # Use a snoop-filter by default, and set the latency to zero as
    # the lookup is assumed to overlap with the frontend latency of
    # the crossbar
    snoop_filter = SnoopFilter(lookup_latency=0)

    # This specialisation of the coherent crossbar is to be considered
    # the point of unification, it connects the dcache and the icache
    # to the first level of unified cache.
    point_of_unification = True
class A53_RK3399_L1(Cache,CacheHelper):
    tag_latency = 15#2
    data_latency = 15#2
    response_latency = 15#2
    tgts_per_mshr = 8
    # Consider the L2 a victim cache also for clean lines
    writeback_clean = False
    clusivity = "mostly_excl"
    tags = BaseSetAssoc()
    replacement_policy = RandomRP()#RandomRP()
class A53_RK3399_L1I(A53_RK3399_L1):
    size = '32kB'
    assoc = 4
    mshrs = 2
    is_read_only = True
    tgts_per_mshr = 20


class A53_RK3399_L1D(A53_RK3399_L1):
    size = '32kB'
    assoc = 4
    mshrs = 4
    write_buffers = 4
class A53_RK3399_L2XBar(AXX_RK3399_L2XBar):
    pass
class A53_RK3399_L2(Cache,CacheHelper):
    _L2XBar_type=A53_RK3399_L2XBar
    size = '512kB'
    assoc = 16 
    #default 
    tag_latency = 80#9
    data_latency = 80#9
    response_latency = 80#9
    mshrs = 8
    tgts_per_mshr = 12
    write_buffers = 16
    prefetch_on_access = False
    clusivity = "mostly_excl"
    # Simple stride prefetcher
    prefetcher = NULL#StridePrefetcher(degree=1, latency=1)
    tags = BaseSetAssoc()
    replacement_policy = NRURP()#RandomRP()#NRURP


class A72_RK3399_L1(Cache,CacheHelper):
    clusivity = "mostly_incl"
    tag_latency = 15#2
    data_latency = 15#2
    response_latency = 5#2
    tgts_per_mshr = 8
    # Consider the L2 a victim cache also for clean lines
    writeback_clean = False
    tags = BaseSetAssoc()
    _autolock_policy_type=AutoLockL1
    replacement_policy = LRURP()
    

class A72_RK3399_L1I(A72_RK3399_L1):
    size = '48kB'
    assoc = 3
    mshrs = 2
    is_read_only = True


class A72_RK3399_L1D(A72_RK3399_L1):
    size = '32kB'
    assoc = 2
    mshrs = 2

    write_buffers = 16
class A72_RK3399_L2XBar(AXX_RK3399_L2XBar):
    pass
class RK_NRURP(BRRIPRP):
    btp = 100#100(%of the time is RPV lowered when reseting an entry (entry will start lower than saturation))
    
    hit_priority=True
    num_bits = 4
class RK_TreePLRURP(TreePLRURP):
    num_leaves=16#assoc
class A72_RK3399_L2(Cache,CacheHelper):
    _L2XBar_type=A72_RK3399_L2XBar
    size = '1MB'
    assoc = 16
    tag_latency = 2#15
    data_latency = 2#15
    response_latency =94#15
    mshrs = 4
    tgts_per_mshr = 4
    write_buffers = 4
    prefetch_on_access = True
    wb_invalidate_above = False
    clusivity = "mostly_incl"#,mostly_incl,"mostly_excl"
    # Simple stride prefetcher
    prefetcher = StridePrefetcher(degree=8, latency=1)
    tags = BaseSetAssoc()
    _autolock_policy_type=AutoLockL2

    replacement_policy=RK_TreePLRURP() #NRURP()# LRURP()#RandomRP(),SecondChanceRP,
    

class A72_RK3399_L2_LRU(A72_RK3399_L2):
    replacement_policy=LRURP()
class A72_RK3399_L2_LRU_NO_PREF(A72_RK3399_L2_LRU):
    prefetcher = NULL

class A72_RK3399_L2_NO_PREF(A72_RK3399_L2):
    prefetcher = NULL
    
class A72_RK3399_L2_NO_L1(A72_RK3399_L2_LRU):
    prefetcher = NULL
    tag_latency = 20#15
    data_latency = 20#15