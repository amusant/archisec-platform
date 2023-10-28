import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
import math
from common import SysPaths
from common import MemConfig
from common import ObjectList
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big
from m5.util.fdthelper import *
import m5.debug
from common.Caches import *
from common import ObjectList
from contextlib import redirect_stderr
have_kvm = "ArmV8KvmCPU" in ObjectList.cpu_list.get_names()
have_fastmodel = "FastModelCortexA76" in ObjectList.cpu_list.get_names()
class CacheHelper():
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


class RK3399_A53(ex5_LITTLE.ex5_LITTLE):
    pass
class RK3399_A72(ex5_big.ex5_big):
    pass


class A53_RK3399_L1I(ex5_LITTLE.L1I,CacheHelper):
    size = '32kB'
    assoc = 4


class A53_RK3399_L1D(ex5_LITTLE.L1D,CacheHelper):
    size = '32kB'
    assoc = 4

class A53_RK3399_L2(ex5_LITTLE.L2,CacheHelper):
    size = '512kB'
    assoc = 16 
    #clusivity='mostly_incl'


class A72_RK3399_L1I(ex5_big.L1I,CacheHelper):
    size = '32kB'
    assoc = 2


class A72_RK3399_L1D(ex5_big.L1D,CacheHelper):
    size = '32kB'
    assoc = 2

class A72_RK3399_L2(ex5_big.L2,CacheHelper):
    size = '1MB'
    assoc = 16


class MemBus(SystemXBar):
    width=64
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
