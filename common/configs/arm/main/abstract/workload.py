import m5
from m5.objects import *
from m5.options import *
import shlex
import os
import _m5
import m5
from common.ObjectList import ObjectList
from common.SysPaths import binary, disk

class Abstract_Workload():
    def set_args(self,args):
        self._args=args
    def _disk_config(self,n=0):
        disk_mode="virtual"
        if n>=len(self._args.disk_image):
            return None,None
        img=self._args.disk_image[0]
        if n<len(self._args.disk_mode):
            disk_mode=self._args.disk_mode[n]
        return img,disk_mode
class Abstract_FsWorkload(ArmFsWorkload,Abstract_Workload):
    dtb_addr = 0
    _disk_modes=["virtual","copy","original"]
    def __init__(self, args, system, **kwargs):
        super(Abstract_FsWorkload, self).__init__(**kwargs)
        
        self._system=system
        self.set_args(args)

        self.extras = []#no bin
        self.extras_addrs = []

    def bootpoint_specific(self,system):
        #we are already in the right m5outdir
        m5out=m5.options.outdir
        readfile=f"{m5out}/readfile"
        system.readfile=readfile
        with open(readfile,"w") as f:
            f.write(self.bootpoint_readfile())
    def bootpoint_readfile(self):
        return ("cat /proc/cpuinfo;"+
                "cat /proc/meminfo;"+
                "ls /sys/devices/system/cpu/cpu*;"+
                "m5 checkpoint;m5 readfile|sh")
    @staticmethod
    def _bootpoint_soc_config():
        return "boot"
    

class Abstract_SeWorkload(ArmEmuLinux,Abstract_Workload):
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
        self.set_args(args)
        self._system=system
        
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
