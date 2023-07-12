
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
        self._start_addr=0x40000
        system.reset_addr=self._start_addr
        super(RKPiFirmware, self).__init__(**kwargs)
        #binary("rk3399_ddr_800MHz_v"),binary("rk3399_ddr_800MHz_v"),
        self.extras = [binary("bl31_0x00040000.bin"),
                       binary("bl31_0xff8c0000.bin"),
                       binary("bl31_0xff3b0000.bin"),
                       binary("u-boot-nodtb.bin"),
                       binary("u-boot.dtb"),
                       ]
        self.extras_addrs = [
            int(0x00040000),
            int(0xff8c0000),
            int(0xff3b0000),
            int(0x00200000),
            int(0x26ed70)
        ]
        
        # Arm Trusted Firmware will provide a PSCI implementation
        system._have_psci = True
    def start_addr(self):
        return self._start_addr