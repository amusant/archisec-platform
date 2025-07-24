
import m5
from m5.objects import *
from m5.options import *
import shlex
import os
from common.ObjectList import ObjectList
from common.SysPaths import binary, disk
class ArmTrustedFirmware(ArmFsWorkload):
    """
    Arm Trusted Firmware (TFA) workload.

    It models the firmware design described at:

    https://trustedfirmware-a.readthedocs.io/en/latest/design/firmware-design.html

    The Workload is expecting to find a set of firmare images under
    the M5_PATH/binaries path. Those images are:
        * bl1.bin (BL1 = Stage 1 Bootloader)
        * fip.bin (FIP = Firmware Image Package):
            BL2, BL31, BL33 binaries compiled under a singe package

    These are the results of the compilation of Arm Trusted Firmware.
    https://github.com/ARM-software/arm-trusted-firmware

    """

    dtb_addr = 0

    def __init__(self, obj, system, **kwargs):
        super(ArmTrustedFirmware, self).__init__(**kwargs)

        self.extras = [binary("bl1.bin"), binary("fip.bin")]
        self.extras_addrs = [
            system.realview.bootmem.range.start,
            system.realview.flash0.range.start,
        ]

        # Arm Trusted Firmware will provide a PSCI implementation
        system._have_psci = True
     
def get_processes(cmd):
    """Interprets commands to run and returns a list of processes"""

    cwd = os.getcwd()
    multiprocesses = []
    for idx, c in enumerate(cmd):
        argv = shlex.split(c)

        process = Process(pid=100 + idx, cwd=cwd, cmd=argv, executable=argv[0])
        process.gid = os.getgid()

        print("info: %d. command and arguments: %s" % (idx + 1, process.cmd))
        multiprocesses.append(process)

    return multiprocesses
def init_process(bin,args,pid):
    cwd = os.getcwd()
    argv=shlex.split(args)
    process = Process(pid=pid, cwd=cwd, cmd=[bin]+argv, executable=bin)
    process.output = f"process{pid}.cout"
    process.output = f"process{pid}.cout"
    print("info: %d. command and arguments: %s" % (pid, process.cmd))
    return process