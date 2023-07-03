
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
        self._start_addr=0#0xffff0000
        system.reset_addr=self._start_addr
        super(RKPiFirmware, self).__init__(**kwargs)

        self.extras = [binary("rk3399_ddr_800MHz_v"),binary("rk3399_usbplug_v1.1"),
                       binary("FlashBoot"),binary("rk3399_usbplug_v1.1")]
        self.extras_addrs = [
            system.realview.intmem0.range.start,
            system.realview.bootrom.range.start,
            int(0x0),
            system.realview.intmem0_bootrom.range.start,
        ]
        
        # Arm Trusted Firmware will provide a PSCI implementation
        system._have_psci = True
    def start_addr(self):
        return self._start_addr