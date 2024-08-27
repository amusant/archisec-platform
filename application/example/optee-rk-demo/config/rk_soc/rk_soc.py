import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import argparse
import sys
m5.util.addToPath('../..')

from common import SysPaths
from common import MemConfig
from common import ObjectList
from m5.util.fdthelper import *
from rk_misc import *
from .rk_cache import *
from .rk_cpu import *
from rk_pi4 import *
# Pre-defined CPU configurations. Each tuple must be ordered as : (cpu_class,
# l1_icache_class, l1_dcache_class, walk_cache_class, l2_Cache_class). Any of
# the cache class may be 'None' if the particular cache is not present.
HPI_WalkCacheI=HPI.HPI_WalkCache if hasattr(HPI, 'HPI_WalkCache') else None
HPI_WalkCacheD=HPI.HPI_WalkCache if hasattr(HPI, 'HPI_WalkCache') else None

class RKSocClass:
    #SOURCE: RK3399-T Datasheet
    A72_cpu_voltage="0.925V"
    A72_cpu_clock_highest="1.8GHz"#highest operating point from DTB
    A72_cpu_clock="1.5GHz"
    A53_cpu_voltage="0.925V"
    A53_cpu_clock_highest="1.416GHz"#highest operating point from DTB
    A53_cpu_clock="1.0GHz"
    A53_cpu_count=4
    A72_cpu_count=2
    A53_MMU=RK3399_A53_MMU
    A72_MMU=RK3399_A72_MMU
    A72_slowCPU_type=RK3399_A72
    A53_slowCPU_type=RK3399_A53
    A72_icache_type=A72_RK3399_L1I
    A72_dcache_type=A72_RK3399_L1D
    A53_icache_type=A53_RK3399_L1I
    A53_dcache_type=A53_RK3399_L1D
    A72_l2cache_type=A72_RK3399_L2
    A53_l2cache_type=A53_RK3399_L2
    platform_class=RkPi4
    autolock_enabled=True
    @classmethod
    def memory_mode(cls):
        return cls.A72_slowCPU_type.memory_mode()

class AtomicSocConf(RKSocClass):

    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_A72_Atomic
    A53_slowCPU_type=RK3399_A53_Atomic
    A72_icache_type=None
    A72_dcache_type=None
    A53_icache_type=None
    A53_dcache_type=None
    A72_l2cache_type=None
    A53_l2cache_type=None
    #l3cache_type=None
class TimingSocConf(RKSocClass):
    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_A72_Timing
    A53_slowCPU_type=RK3399_A53_Timing
    #l3cache_type=None
    
class CachesSocConf(RKSocClass):
    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_A72_Atomic
    A53_slowCPU_type=RK3399_A53_Atomic
    #l3cache_type=None
    platform_class=RkPi4
    @classmethod
    def memory_mode(cls):
        return "timing"

class SlowSocConf(RKSocClass):

    fastCPU_type=RK3399_AXX_Atomic

    #l3cache_type=RK3399_L3

class A72SlowSocConf(RKSocClass):

    fastCPU_type=RK3399_AXX_Atomic
    A53_slowCPU_type=RK3399_A53_Timing
class A53SlowSocConf(RKSocClass):

    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_A72_Timing
    
class A72SlowSocNOAUTOConf(A72SlowSocConf):
    autolock_enabled=False
    A72_l2cache_type=A72_RK3399_L2_LRU
class A72SlowSocLRUConf(A72SlowSocConf):
    A72_l2cache_type=A72_RK3399_L2_LRU

class A72SlowSocNOPREFConf(A72SlowSocConf):
    A72_l2cache_type=A72_RK3399_L2_LRU_NO_PREF



class A72SlowSocNOL1DConf(A72SlowSocConf):
    A72_l2cache_type=A72_RK3399_L2_NO_L1
    autolock_enabled=False
    A72_dcache_type=None
class A72SlowSocNOL1Conf(A72SlowSocNOL1DConf):
    A72_icache_type=None

class DebugSocConf(RKSocClass):
    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_AXX_Atomic
    A53_slowCPU_type=RK3399_AXX_Atomic
    A72_icache_type=None
    A72_dcache_type=None
    A53_icache_type=None
    A53_dcache_type=None
    A72_l2cache_type=None
    A53_l2cache_type=None
    A53_cpu_count=1
    A72_cpu_count=0
    platform_class=RkPi4

    #l3cache_type=RK3399_L3

soc_conf = {
    "debug" : DebugSocConf,
    "caches": CachesSocConf,
    "fast" : AtomicSocConf,
    "slow" : SlowSocConf,
    "a53" :A53SlowSocConf,
    "a72" :A72SlowSocConf,
    "a72_noautolock" :A72SlowSocNOAUTOConf,
    "a72_nopref" :A72SlowSocNOPREFConf,
    "a72_nol1" :A72SlowSocNOL1Conf,
    "a72_nol1d" :A72SlowSocNOL1DConf,
    "a72_lru":A72SlowSocLRUConf,
    "timing":TimingSocConf,
    "atomic" : AtomicSocConf,   
}
