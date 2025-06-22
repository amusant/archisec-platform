import m5
from m5.objects import *
from m5.options import *
import shlex
import os
import _m5
from common.ObjectList import ObjectList
from common.SysPaths import binary, disk
class Abstract_FsWorkload(ArmFsWorkload):
    dtb_addr = 0
    _disk_modes=["virtual","copy","original"]
    def __init__(self, args, system, **kwargs):
        super(Abstract_FsWorkload, self).__init__(**kwargs)

        self.extras = []#no bin
        self.extras_addrs = []

        # Using GICv3
        #system.platform.gics500.gicv4 = False
        system._have_psci = False
        system.auto_reset_addr=False
        system.highest_el_is_64 = True
        system.release.add(ArmExtension('SECURITY'))
        system.release.add(ArmExtension('VIRTUALIZATION'))
    def bootpoint_readfile(self):
        return "cat /proc/cpuinfo;cat /proc/meminfo;ls /sys/devices/system/cpu/cpu*;m5 checkpoint;m5 readfile|sh"
    def start_addr(self):
        return self._start_addr
    def disk_image(self,disk_n=0):
        if not hasattr(self,"_disk_image"):
            print("No disk image to build")
            self._disk_image=None
        return self._disk_image

class Abstract_SeWorkload(ArmEmuLinux):
    def init_process(self,bin,args,pid):
        cwd = os.getcwd()
        argv=shlex.split(args)
        process = Process(pid=pid, cwd=cwd, cmd=[bin]+argv, executable=bin)
        process.output = f"process{pid}.cout"
        process.output = f"process{pid}.cout"
        print("info: %d. command and arguments: %s" % (pid, process.cmd))
        return process
    def init_redirect_path(self,system,emu_root):
        _m5.loader.setInterpDir(emu_root)

        system.redirect_paths=[]
        for p in ["/lib64/","/etc/","/usr/"]:
            r_p=RedirectPath()
            r_p.app_path=p
            r_p.host_paths=[emu_root+p]
            system.redirect_paths.append(r_p)
        
    def disk_image(self,disk_n=0):
        if not hasattr(self,"_disk_image"):
            print("No disk image to build")
            self._disk_image=None
        return self._disk_image
    def init_processes(self,se_binaries,se_args):
        print("SE_BINARIES:",se_binaries)
        print("SE_ARGS:",se_args)
        cmds=zip(se_binaries,se_args)
        self._processes = []
        i=0
        for b,a in cmds:
            p=self.init_process(b,a,100+i)
            self._processes.append(p)
            i+=1
    def __init__(self,args, system, **kwargs):
        super(Abstract_SeWorkload, self).__init__(self._processes[0].executable)
    def init_cpu_workloads(self,system):
        print("SE_WORKLOAD:",str(type(self)))
        print("CPU_COUNT:",len(system.active_cpus()))
        print("CPU_COUNT:",len(system.switchedOut_cpus()))
        print("TASK_COUNT:",len(processes))
        processes=self._processes
        for cpu, workload in zip(system.active_cpus(), processes):
            cpu.workload = workload
        for cpu, workload in zip(system.switchedOut_cpus(), processes):
            cpu.workload = workload

#tools for SE Workload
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
