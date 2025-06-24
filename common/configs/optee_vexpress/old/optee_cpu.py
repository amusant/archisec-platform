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
from common.cores.arm import HPI
from m5.util.fdthelper import *
from optee_misc import *

# Pre-defined CPU configurations. Each tuple must be ordered as : (cpu_class,
# l1_icache_class, l1_dcache_class, walk_cache_class, l2_Cache_class). Any of
# the cache class may be 'None' if the particular cache is not present.
HPI_WalkCacheI=HPI.HPI_WalkCache if hasattr(HPI, 'HPI_WalkCache') else None
HPI_WalkCacheD=HPI.HPI_WalkCache if hasattr(HPI, 'HPI_WalkCache') else None

class Vexpress_cpu_config:
    fast_cpu_type=AtomicSimpleCPU
    slow_cpu_type=MinorCPU
    l1d_type=L1D
    l1i_type=L1I
    tlbd_type=WalkCache
    tlbi_type=WalkCache
    l2_type=L2
    @classmethod
    def memory_mode(cls):
        return cls.slow_cpu_type.memory_mode()

class Vexpress_Minor_config(Vexpress_cpu_config):
    pass
class Vexpress_Atomic_config(Vexpress_cpu_config):
    slow_cpu_type=AtomicSimpleCPU
    l1d_type=None
    l1i_type=None
    tlbd_type=None
    tlbi_type=None
    l2_type=None
class Vexpress_HPI_config(Vexpress_cpu_config):
    slow_cpu_type=HPI.HPI
    l1d_type=HPI_DCache
    l1i_type=HPI_ICache
    tlbd_type=HPI_WalkCacheD
    tlbi_type=HPI_WalkCacheI
    l2_type=HPI_L2

class Vexpress_Timing_config(Vexpress_HPI_config):
    slow_cpu_type=TimingSimpleCPU
class Vexpress_O3_config(Vexpress_HPI_config):
    slow_cpu_type=DerivO3CPU
cpu_types = {
    "atomic" : Vexpress_Atomic_config,
    "minor" : Vexpress_Minor_config,
    "timing" : Vexpress_Timing_config,
    "hpi" : Vexpress_HPI_config,
    "O3" : Vexpress_O3_config
}

