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


class MemBus(SystemXBar):
    width=64
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
