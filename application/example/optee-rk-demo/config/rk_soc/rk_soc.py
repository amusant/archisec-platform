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
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big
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
    A72_cpu_voltage="1.15V"
    A72_cpu_clock="1.5GHz"
    A53_cpu_voltage="0.975V"
    A53_cpu_clock="1.0GHz"
    A53_cpu_count=4
    A72_cpu_count=2
    A72_slowCPU_type=RK3399_A72
    A53_slowCPU_type=RK3399_A53
    A72_icache_type=A72_RK3399_L1I
    A72_dcache_type=A72_RK3399_L1D
    A53_icache_type=A53_RK3399_L1I
    A53_dcache_type=A53_RK3399_L1D
    A72_l2cache_type=A72_RK3399_L2
    A53_l2cache_type=A53_RK3399_L2
    platform_class=RkPi4
    @classmethod
    def memory_mode(cls):
        return cls.A72_slowCPU_type.memory_mode()

class AtomicSocConf(RKSocClass):

    fastCPU_type=AtomicSimpleCPU
    A72_slowCPU_type=AtomicSimpleCPU
    A53_slowCPU_type=AtomicSimpleCPU
    A72_icache_type=None
    A72_dcache_type=None
    A53_icache_type=None
    A53_dcache_type=None
    A72_l2cache_type=None
    A53_l2cache_type=None
    #l3cache_type=None
    platform_class=RkPi4
class TimingSocConf(RKSocClass):
    fastCPU_type=AtomicSimpleCPU
    A72_slowCPU_type=TimingSimpleCPU
    A53_slowCPU_type=TimingSimpleCPU
    #l3cache_type=None
    platform_class=RkPi4
    
class CachesSocConf(RKSocClass):
    fastCPU_type=AtomicSimpleCPU
    A72_slowCPU_type=AtomicSimpleCPU
    A53_slowCPU_type=AtomicSimpleCPU
    #l3cache_type=None
    platform_class=RkPi4
    @classmethod
    def memory_mode(cls):
        return "timing"

class SlowSocConf(RKSocClass):

    fastCPU_type=AtomicSimpleCPU

    #l3cache_type=RK3399_L3

class DebugSocConf(RKSocClass):
    fastCPU_type=AtomicSimpleCPU
    A72_slowCPU_type=AtomicSimpleCPU
    A53_slowCPU_type=AtomicSimpleCPU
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
    "timing":TimingSocConf,
    "atomic" : AtomicSocConf,   
}
