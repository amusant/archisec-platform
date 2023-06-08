
import m5
from m5.objects import *
from m5.options import *
import shlex
import os
from common.ObjectList import ObjectList
from common.SysPaths import binary, disk

class RKPiFirmware(ArmFsWorkload):

    dtb_addr = 0

    def __init__(self, obj, system, **kwargs):
        super(RKPiFirmware, self).__init__(**kwargs)

        self.extras = [binary("rk3399_loader_v1.20.119.bin")]
        self.extras_addrs = [
            system.realview.intmem0_bootrom.range.start,
        ]

        # Arm Trusted Firmware will provide a PSCI implementation
        system._have_psci = True