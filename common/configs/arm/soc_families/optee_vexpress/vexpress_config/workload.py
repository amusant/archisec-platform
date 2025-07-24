from m5.objects import *
from m5.options import *
from arm.main.abstract.workload import Abstract_FsWorkload,Abstract_SeWorkload
from m5.params import NULL
import m5
import m5.options
class Vexpress_OpteeWorkload(Abstract_FsWorkload):
    dtb_addr = 0
    _disk_modes=["virtual","copy","original"]
    def __init__(self, args, system, **kwargs):
        super(Vexpress_OpteeWorkload, self).__init__( args, system,**kwargs)

        self.extras = [binary("bl1.bin"), binary("fip.bin")]
        self.extras_addrs = [
            system.platform.bootmem.range.start,
            system.platform.flash0.range.start,
        ]

        # Arm Trusted Firmware will provide a PSCI implementation
        system._have_psci = True #this is used to synthesized the DTB
        self._start_addr=0x0
        # Setup gem5's minimal Linux boot loader.
        system.reset_addr=0x0
        self.auto_reset_addr = True
        # Using GICv3
        self.platform.gic.gicv4 = False
        self.highest_el_is_64 = True
        system.release=Armv8()
        system.release.add(ArmExtension('SECURITY'))
        system.release.add(ArmExtension('VIRTUALIZATION'))

        #Configuring disks in platform
        # Create a VirtIO block device for the system's boot
        # disk. Attach the disk image using gem5's Copy-on-Write
        # functionality to avoid writing changes to the stored copy of
        # the disk image.
        #there is only 2 vio on this platform
        self.platform.vio[0].vio = self.virtioDisk(0)
        self.platform.vio[1].vio = self.virtioDisk(1)
    def create_cow_image(name):
        """Helper function to create a Copy-on-Write disk image"""
        image = CowDiskImage()
        image.child.image_file = name
        return image

    def virtioDisk(self,disk_n):
        path,mode=self._disk_config(disk_n)
        if path==None:
            return m5.objects.NULL
        img=path
        if mode=="virtual":
            img=self.create_cow_image(args.disk_image)
        elif mode=="copy":
            img=path
        return VirtIOBlock(image=img)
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
    
class Vexpress_SeWorkload(Abstract_SeWorkload):
    def __init__(self,args, system, **kwargs):
        self.init_redirect_path(system,args.se_ld_root)
        self.init_processes(args.se_binaries,args.se_args)
        super().__init__(args, system,**kwargs)
        self.init_cpu_workloads(system)
        system.highest_el_is_64 = True
        system.release=Armv8()
        system.release.add(ArmExtension('SECURITY'))
        system.release.add(ArmExtension('VIRTUALIZATION'))

        #Configuring disks in platform
        # Create a VirtIO block device for the system's boot
        # disk. Attach the disk image using gem5's Copy-on-Write
        # functionality to avoid writing changes to the stored copy of
        # the disk image.
        #there is only 2 vio on this platform
        self.platform.vio[0].vio = self.virtioDisk(0)
        self.platform.vio[1].vio = self.virtioDisk(1)
