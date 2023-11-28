
import m5
from m5.objects import *
from m5.options import *
import shlex
import os
from common.ObjectList import ObjectList
from common.SysPaths import binary, disk
from rk_pi4.mmc import RK_img

class RKPiFirmware(ArmFsWorkload):

    dtb_addr = 0x26ed70
    #atf1 bl31_0x00040000.bin ARM Trusted Firmware 0x00040000
    #atf3 bl31_0xff8c0000.bin ARM Trusted Firmware
    #atf2 bl31_0xff3b0000.bin ARM Trusted Firmware
    #atf4 tee_0x30000000.bin 0x30000000
    #uboot :u-boot-nodtb.bin tee (0x00200000)
    #fdt_1 rk3399-rock-pi-4b.dtb
    #"uboot","atf_2","atf_3","atf_4"
    #u-boot.dtb
    def __init__(self, args, system, **kwargs):
        self._start_addr=0xFFFF0000
        system.reset_addr=self._start_addr
        self._disk_mode=args.disk_mode
        self._disk_path=args.disk_img
        self._disk_image=None
        super(RKPiFirmware, self).__init__(**kwargs)
        #binary("rk3399_ddr_800MHz_v"),binary("rk3399_ddr_800MHz_v"),
        self.extras = [ binary("bootrom.bin"),
                       #binary("tee_0x30000000.bin"),
                       #binary("bl31_0x00040000.bin"),
                       #binary("bl31_0xff8c0000.bin"),
                       #binary("bl31_0xff3b0000.bin"),
                       #binary("idbloader.img"),
                       #binary("u-boot-spl.bin"),
                       #binary("u-boot.dtb"),
                       ]
        self.extras_addrs = [
            int(0xFFFF0000),
            #TEE
            #int(0x30000000),
            #ATF
            #int(0x00040000),
            #int(0xff8c0000),
            #int(0xff3b0000),
            #U-BOOT SPL/TPl
            #int(0xff8c1800),#DTB:0xff8d08e0
            #int(0x00000000),#SPL
            #int(0x0026ed70),
            
        ]
        
        # Arm Trusted Firmware will provide a PSCI implementation
        system._have_psci = True
    def midr(self):#variant[4:7] and revision[0:3]
        return 0x4100d035 #0x4100d030(A53),0x4100d080(A72)
    def start_addr(self):
        return self._start_addr
    
    def disk_image(self):
        if not self._disk_image:
            print("Building disk images:",self._disk_path)
            self._disk_image=RK_img(self._disk_path,self._disk_mode)
        return self._disk_image