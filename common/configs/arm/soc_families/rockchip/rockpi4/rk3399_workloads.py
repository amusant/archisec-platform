
import m5
from m5.objects import *
from m5.options import *
import shlex
import os
from common.ObjectList import ObjectList
from common.SysPaths import binary, disk
from ..rk33xx.mmc import RK_img
from arm.main.abstract.workload import Abstract_FsWorkload,Abstract_SeWorkload

class RkPi4FsWorkload(Abstract_FsWorkload):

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
        self._disk_image=None
        super().__init__(args, system,**kwargs)
        #binary("rk3399_ddr_800MHz_v"),binary("rk3399_ddr_800MHz_v"),
        self.extras = [ binary("rk3399_bootrom.bin"),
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
        # Using GICv3
        system.platform.gics500.gicv4 = False
        system.auto_reset_addr=False
        system.highest_el_is_64 = True
        system.release=Armv8()
        system.release.add(ArmExtension('SECURITY'))
        system.release.add(ArmExtension('VIRTUALIZATION'))
    def bootpoint_readfile(self):
        return ("cat /proc/cpuinfo;"+
                "cat /proc/meminfo;"+
                "ls /sys/devices/system/cpu/cpu*;"+
                "m5 checkpoint;m5 readfile|sh")
    @staticmethod
    def _bootpoint_soc_config():
        return "boot"
    def start_addr(self):
        return self._start_addr
    
    def disk_image(self,disk_n=0):
        if not self._disk_image:
            diskpath,diskmode=self._disk_config(0)
            print("Building disk images:",diskpath,diskmode)
            self._disk_image=RK_img(diskpath,diskmode)
        return self._disk_image
    
class RkPi4SeWorkload(Abstract_SeWorkload):
    def __init__(self,args, system, **kwargs):
        self.init_redirect_path(system,args.se_ld_root)
        self.init_processes(args.se_binaries,args.se_args)
        super().__init__(args, system,**kwargs)
        self.init_cpu_workloads(system)
        #System setup
        system.platform.gics500.gicv4 = False
        system.auto_reset_addr=False
        system.highest_el_is_64 = True
        system.release=Armv8()
        system.release.add(ArmExtension('SECURITY'))
        system.release.add(ArmExtension('VIRTUALIZATION'))
    def disk_image(self,disk_n=0):
        if not self._disk_image:
            diskpath,diskmode=self._disk_config(0)
            print("Building disk images:",diskpath,diskmode)
            self._disk_image=RK_img(diskpath,diskmode)
        return self._disk_image