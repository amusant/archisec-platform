import os
import shutil
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import argparse
import sys
m5.util.addToPath('../..')
m5.util.addToPath('config')

from common import SysPaths
from common import MemConfig
from common import ObjectList
from common.cores.arm import HPI
from m5.util.fdthelper import *
import m5.debug
import m5.core
from common.Caches import *
from common import ObjectList
from optee_misc import *
from optee_cluster import *
from optee_args import *
from optee_system import *
from optee_tools import *
import optee_gdbmon
from contextlib import redirect_stderr

have_kvm = "ArmV8KvmCPU" in ObjectList.cpu_list.get_names()
have_fastmodel = "FastModelCortexA76" in ObjectList.cpu_list.get_names()
root=None
def run(args):
    global root
    print("M5OUT:",m5.options.outdir)
    root.system.setM5env("test","1234")
    cptdir = m5.options.outdir
    while True:   
            event = m5.simulate()
            exit_msg = event.getCause()
            if exit_msg == "checkpoint":
                if args.build_bootpoint:
                    print("Dropping checkpoint at tick %d (bootmode)" % m5.curTick())
                    cpt_dir = os.path.join(m5.options.outdir, "bootpoint")
                    m5.checkpoint(os.path.join(cpt_dir))
                    print("Checkpoint done.")
                    sys.exit(0)
                else:
                    print("Dropping checkpoint at tick %d" % m5.curTick())
                    cpt_dir = os.path.join(m5.options.outdir, "cpt.%d" % m5.curTick())
                    m5.checkpoint(os.path.join(cpt_dir))
                    print("Checkpoint done.")
            elif exit_msg == "m5_fail instruction encountered":
                handle_m5fail(event.getCode(),args)
            elif "GDB_MONITOR:" in exit_msg:
                msg=exit_msg.split(":",1)[1]
                if optee_gdbmon.handle_GBD_MONITOR(msg,root,args):
                    sys.exit(event.getCode())
            elif "CacheFilter" in exit_msg:
                print(exit_msg)
                root.system.workload.sendToGdb(exit_msg+"\n")
                root.system.workload.triggerGDB(0,0,"",0);
            else:
                print(exit_msg, "@", m5.curTick() ,"with",event.getCode())
                sys.exit(event.getCode())



def main():
    global root
    args = main_args()
    
    #boot mode overwrite (only boot and create)
    if args.build_bootpoint:
        args.cpu="atomic"
        if not os.path.exists("m5out/boot"):
            os.mkdir("m5out/boot")
        f=open("m5out/boot/readfile","w")
        f.write("cat /proc/cpuinfo;cat /proc/meminfo;m5 checkpoint;m5 readfile|sh")
        f.close()
        args.readfile="m5out/boot/readfile"
        m5.options.outdir="m5out/boot"
        m5.core.setOutputDir(m5.options.outdir)
    elif os.path.exists(args.readfile):
        #readfile copy phase
        shutil.copy(args.readfile,m5.options.outdir+"/readfile")
        args.readfile=m5.options.outdir+"/readfile"
    
    root = Root(full_system=True,sim_quantum=1)
    
    if args.dtb_gen:
        root.system = OpteeSystem(args)
    elif args.mode=="se":
        root.system = SESystem(args)
    elif args.mode=="fs":
        root.system = OpteeSystem(args)
    else:
        exit(0)
    root.full_system=root.system.is_fullsystem()
    root.apply_config(args.param)

    if root.system.is_fullsystem():
        if args.build_bootpoint:
            print("BOOT MODE")
            m5.instantiate()
            root.system.post_instantiation_init()
        elif args.from_bootpoint:
            if os.path.exists("m5out/boot/bootpoint"):
                m5.instantiate("m5out/boot/bootpoint")
                root.system.post_instantiation_init()
            else:
                print("bootpoint missing")
                sys.exit(1)
        elif args.restore is not None:
            m5.instantiate(args.restore)
            root.system.post_instantiation_init()
        else:
            m5.instantiate()
            root.system.post_instantiation_init()
        #INSTANTIATED
        if args.dtb_gen:
            print("DTB_GEN")
            # No run, autogenerate DTB and exit
            root.system.generateDtb(os.path.join(m5.options.outdir, 'system.dtb'))
        else:
            run(args)
    else:
        print("SE MODE")
        m5.instantiate()
        root.system.post_instantiation_init()
        run(args)

if __name__ == "__m5_main__":
    main()