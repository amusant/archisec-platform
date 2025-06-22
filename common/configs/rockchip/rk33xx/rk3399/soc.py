import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import argparse
import sys
m5.util.addToPath('../..')

from m5.util.fdthelper import *
from .misc import *
from .cache import *
from .cpu import *
from .a72 import *
from .a53 import *
from .plat import*
from .arm_pmu import *

class RK3399_SocClass:
    #SOURCE: RK3399-T Datasheet
    A72_cpu_voltage="0.925V"
    A72_cpu_clock_highest="1.8GHz"#highest operating point from DTB
    A72_cpu_clock="1.5GHz"
    A53_cpu_voltage="0.925V"
    A53_cpu_clock_highest="1.416GHz"#highest operating point from DTB
    A53_cpu_clock="1.0GHz"
    A53_cpu_count=4
    A72_cpu_count=2
    A72_PMU_type=A72_PMU
    A53_PMU_type=A53_PMU
    A53_MMU=RK3399_A53_MMU
    A72_MMU=RK3399_A72_MMU
    A72_slowCPU_type=RK3399_A72
    A53_slowCPU_type=RK3399_A53
    A72_icache_type=RK3399_A72_L1I
    A72_dcache_type=RK3399_A72_L1D
    A53_icache_type=RK3399_A53_L1I
    A53_dcache_type=RK3399_A53_L1D
    A72_l2cache_type=RK3399_A72_L2
    A53_l2cache_type=RK3399_A53_L2
    fastCPU_type=RK3399_AXX_Atomic
    platform_class=RK3399_Platform
    autolock_enabled=True
    @classmethod
    def memory_mode(cls):
        return cls.A72_slowCPU_type.memory_mode()

class ExperimentalSocConf:
    #SOURCE: RK3399-T Datasheet
    A72_cpu_voltage="0.925V"
    A72_cpu_clock_highest="1.8GHz"#highest operating point from DTB
    A72_cpu_clock="1.5GHz"
    A53_cpu_voltage="0.925V"
    A53_cpu_clock_highest="1.416GHz"#highest operating point from DTB
    A53_cpu_clock="1.0GHz"
    A53_cpu_count=4
    A72_cpu_count=2
    A72_PMU_type=RK3399_A72_EXP.A72_PMU_EXP
    A53_PMU_type=A53_PMU
    A53_MMU=RK3399_A53_MMU
    A72_MMU=RK3399_A72_EXP.RK3399_A72_MMU_EXP
    A72_slowCPU_type=RK3399_A72_EXP
    A53_slowCPU_type=RK3399_A53_Timing
    A72_icache_type=RK3399_A72_EXP.RK3399_A72_L1I
    A72_dcache_type=RK3399_A72_EXP.RK3399_A72_L1D
    A53_icache_type=RK3399_A53_L1I
    A53_dcache_type=RK3399_A53_L1D
    A72_l2cache_type=RK3399_A72_EXP.RK3399_A72_L2
    A53_l2cache_type=RK3399_A53_L2
    fastCPU_type=RK3399_AXX_Atomic
    platform_class=RK3399_Platform
    autolock_enabled=True
    @classmethod
    def memory_mode(cls):
        return cls.A72_slowCPU_type.memory_mode()
class AtomicSocConf(RK3399_SocClass):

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
class TimingSocConf(RK3399_SocClass):
    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_A72_Timing
    A53_slowCPU_type=RK3399_A53_Timing
    A72_l2cache_type=RK3399_A72_L2_LRU
    #l3cache_type=None
    
class CachesSocConf(RK3399_SocClass):
    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_A72_Atomic
    A53_slowCPU_type=RK3399_A53_Atomic
    #l3cache_type=None
    @classmethod
    def memory_mode(cls):
        return "timing"

class SlowSocConf(RK3399_SocClass):

    fastCPU_type=RK3399_AXX_Atomic

    #l3cache_type=RK3399_L3

class A72SlowSocConf(RK3399_SocClass):

    fastCPU_type=RK3399_AXX_Atomic
    A53_slowCPU_type=RK3399_A53_Timing
class A53SlowSocConf(RK3399_SocClass):

    fastCPU_type=RK3399_AXX_Atomic
    A72_slowCPU_type=RK3399_A72_Timing
    
class A72SlowSocNOAUTOConf(A72SlowSocConf):
    autolock_enabled=False
    A72_l2cache_type=RK3399_A72_L2_LRU
class A72SlowSocLRUConf(A72SlowSocConf):
    A72_l2cache_type=RK3399_A72_L2_LRU

class A72SlowSocLRU_NOPREFConf(A72SlowSocConf):
    A72_l2cache_type=RK3399_A72_L2_LRU_NO_PREF

class A72SlowSocNOPREFConf(A72SlowSocConf):
    A72_l2cache_type=RK3399_A72_L2_NO_PREF


class A72SlowSocNOL1DConf(A72SlowSocConf):
    A72_l2cache_type=RK3399_A72_L2_NO_L1
    autolock_enabled=False
    A72_dcache_type=None
class A72SlowSocNOL1Conf(A72SlowSocNOL1DConf):
    A72_icache_type=None

class DebugSocConf(RK3399_SocClass):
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
    platform_class=RK3399_Platform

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
    "a72_lru_nopref":A72SlowSocLRU_NOPREFConf,
    "a72_nol1" :A72SlowSocNOL1Conf,
    "a72_nol1d" :A72SlowSocNOL1DConf,
    "a72_lru":A72SlowSocLRUConf,
    "exp":ExperimentalSocConf,
    "timing":TimingSocConf,
    "atomic" : AtomicSocConf,   
}
