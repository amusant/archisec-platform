
import m5
from m5.objects import *
from m5.options import *
import shlex
import os
from common.ObjectList import ObjectList
from common.SysPaths import binary, disk

class RKPiFirmware(ArmFsWorkload):

    dtb_addr = 0
    #atf1 bl31_0x00040000.bin ARM Trusted Firmware 0x00040000
    #atf3 bl31_0xff8c0000.bin ARM Trusted Firmware
    #atf2 bl31_0xff3b0000.bin ARM Trusted Firmware
    #atf4 tee_0x30000000.bin 0x30000000
    #uboot :u-boot-nodtb.bin tee (0x00200000)
    #fdt_1 rk3399-rock-pi-4b.dtb
    #"uboot","atf_2","atf_3","atf_4"
    #u-boot.dtb
    def __init__(self, obj, system, **kwargs):
        self._start_addr=0xff8c2000
        system.reset_addr=self._start_addr
        super(RKPiFirmware, self).__init__(**kwargs)
        #binary("rk3399_ddr_800MHz_v"),binary("rk3399_ddr_800MHz_v"),
        self.extras = [ binary("tee_0x30000000.bin"),
                       binary("bl31_0x00040000.bin"),
                       binary("bl31_0xff8c0000.bin"),
                       binary("bl31_0xff3b0000.bin"),
                       binary("u-boot-dtb.bin"),
                       binary("u-boot.dtb"),
                       binary("u-boot-spl.bin"),
                       binary("u-boot-tpl.bin"),
                       ]
        self.extras_addrs = [
            int(0x30000000),
            int(0x00040000),
            int(0xff8c0000),
            int(0xff3b0000),
            int(0x00200000),
            int(0x26ed70),
            int(0x00000),
            int(0xff8c2000),
        ]
        
        # Arm Trusted Firmware will provide a PSCI implementation
        system._have_psci = True
    def start_addr(self):
        return self._start_addr