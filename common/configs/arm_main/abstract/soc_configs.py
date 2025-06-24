import os
import m5
import _m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import shutil
import argparse
import sys
m5.util.addToPath('../..')
from rockchip.rk33xx.rk3399 import soc_conf

from common import ObjectList
from m5.util.fdthelper import *
import m5.debug

import abstract.mem_config as mem_config
from common import ObjectList
from .platform import Abstract_PlatformModel
from .workload import Abstract_FsWorkload,Abstract_SeWorkload

class SoCCluster_Config:
    slow_cpu_type=ArmO3CPU
    fast_cpu_type=ArmAtomicSimpleCPU
    l1d_type=None
    l1i_type=None
    l2_type=None
    tlbi_cache_type=None
    tlbd_cache_type=None
    mmu_type=ArmMMU
    pmu_type=ArmPMU
    pmu_ints=[]
    cpu_count=1
    cpu_clock="1.0GHz"
    cpu_voltage="1.0V"
    autolock_enabled=True
    


class SoC_Config:
    clusters=[]
    platform_class=Abstract_PlatformModel
    fs_workload=Abstract_FsWorkload
    se_workload=Abstract_SeWorkload
    mem_config=mem_config.MemConfigurator
    memory_mode="atomic"
    cache_line_size=64
    def __init__(self,system,args) -> None:
        """
        Initialize the CPU config using Argparser argument to tweak properties (cpu_count,etc)
        Args:
            args (Argparser): Argparser
        """
        pass
