import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')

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

class RK3399_A53(ex5_LITTLE.ex5_LITTLE):
    pass
class RK3399_A72(ex5_big.ex5_big):
    pass


class A53_RK3399_L1I(ex5_LITTLE.L1I):
    size = '32kB'
    assoc = 4


class A53_RK3399_L1D(ex5_LITTLE.L1D):
    size = '32kB'
    assoc = 4

class A53_RK3399_L2(ex5_LITTLE.L2):
    size = '512kB'
    assoc = 16
    #clusivity='mostly_incl'


class A72_RK3399_L1I(ex5_big.L1I):
    size = '48kB'
    assoc = 4


class A72_RK3399_L1D(ex5_big.L1D):
    size = '32kB'
    assoc = 4

class A72_RK3399_L2(ex5_big.L2):
    size = '1MB'
    assoc = 16

class OPTEE_firmware(SubSystem):
    def __init__(self, *args, **kwargs):
        super(OPTEE_firmware, self).__init__(*args,**kwargs)
        pass

    def generateDeviceTree(self, state):
        node = FdtNode("firmware")
        node_subnode = FdtNode("optee")
        node_subnode.appendCompatible("linaro,optee-tz")
        node_subnode.append(FdtPropertyStrings("method",["smc"]))
        node.append(node_subnode)

        yield node

class MemBus(SystemXBar):
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
