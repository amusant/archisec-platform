import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import argparse
import sys

from common import SysPaths
from common import MemConfig
from common import ObjectList
from common.Caches import *
from common.cores.arm import HPI
from m5.util.fdthelper import *
from arm_main.abstract.soc_configs import SoCCluster_Config,SoC_Config




# Pre-defined CPU configurations. Each tuple must be ordered as : (cpu_class,
# l1_icache_class, l1_dcache_class, walk_cache_class, l2_Cache_class). Any of
# the cache class may be 'None' if the particular cache is not present.
HPI_WalkCacheI=HPI.HPI_WalkCache if hasattr(HPI, 'HPI_WalkCache') else None
HPI_WalkCacheD=HPI.HPI_WalkCache if hasattr(HPI, 'HPI_WalkCache') else None

class L1I(L1_ICache):
    tag_latency = 1
    data_latency = 1
    response_latency = 1
    mshrs = 4
    tgts_per_mshr = 8
    size = '48kB'
    assoc = 3


class L1D(L1_DCache):
    tag_latency = 2
    data_latency = 2
    response_latency = 1
    mshrs = 16
    tgts_per_mshr = 16
    size = '32kB'
    assoc = 2
    write_buffers = 16


class WalkCache(PageTableWalkerCache):
    tag_latency = 4
    data_latency = 4
    response_latency = 4
    mshrs = 6
    tgts_per_mshr = 8
    size = '1kB'
    assoc = 8
    write_buffers = 16


class L2(L2Cache):
    tag_latency = 12
    data_latency = 12
    response_latency = 5
    mshrs = 32
    tgts_per_mshr = 8
    size = '1MB'
    assoc = 16
    write_buffers = 8
    #clusivity='mostly_incl'

class HPI_ICache(Cache):
    data_latency = 1
    tag_latency = 1
    response_latency = 1
    mshrs = 2
    tgts_per_mshr = 8
    size = "32kB"
    assoc = 2
    clusivity='mostly_incl'
    # No prefetcher, this is handled by the core


class HPI_DCache(Cache):
    data_latency = 1
    tag_latency = 1
    response_latency = 1
    mshrs = 4
    tgts_per_mshr = 8
    size = "32kB"
    assoc = 4
    write_buffers = 4
    clusivity='mostly_incl'
    prefetcher = StridePrefetcher(queue_size=4, degree=4)


class HPI_L2(Cache):
    data_latency = 6
    tag_latency = 6
    response_latency = 50
    mshrs = 4
    tgts_per_mshr = 8
    size = "1024kB"
    assoc = 16
    write_buffers = 16
    clusivity='mostly_incl'
    # prefetcher FIXME



class L3(Cache):
    size = '16MB'
    assoc = 16
    tag_latency = 20
    data_latency = 20
    response_latency = 20
    mshrs = 20
    tgts_per_mshr = 12
    clusivity='mostly_excl'