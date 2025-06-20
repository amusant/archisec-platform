import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import sys
m5.util.addToPath('../..')
m5.util.addToPath('config')
from m5.util.dot_writer import do_dot, do_dvfs_dot
from m5.util.dot_writer_ruby import do_ruby_dot
import m5.core

from contextlib import redirect_stderr
import optee_m5out
import g5_fork_handler
import importlib
root=None

def run(args):
    import optee_gdbmon
    from rk_firstcycle import FirstCycleEvent
    global root
    print("M5OUT:",m5.options.outdir)
    FirstCycleEvent(root,args)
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
                print("gdb:",exit_msg)
                msg=exit_msg.split(":",1)[1]
                if optee_gdbmon.handle_GBD_MONITOR(msg,root,args):
                    sys.exit(event.getCode())
            else:
                print(exit_msg, "@", m5.curTick() ,"with",event.getCode())
                sys.exit(event.getCode())

def build_gem5_root_and_system(args):
    #late import
    import rk_system
    importlib.reload(rk_system)
    root = Root(full_system=True,sim_quantum=1)
    root.system = rk_system.RkSystem(args)
    root.system.fs_init(args)
    return root

def main(restart_msg):
    from optee_args import main_args
    from g5_restartmsg import parse_and_apply_restart_msg
    global root
    args = main_args()
    #backup mode (updating backup if needed)
    if args.backup_all_m5out:
        optee_m5out.backup_all_m5out(args)
        sys.exit(0)
        return
    if args.create_m5out:
        optee_m5out.create_m5out(args)
        sys.exit(0)
        return
    #boot mode overwrite (only boot and create)
    if args.build_bootpoint:
        args.cpu="atomic"
        if not os.path.exists("m5out/boot"):
            os.mkdir("m5out/boot")
        f=open("m5out/boot/readfile","w")
        f.write("cat /proc/cpuinfo;cat /proc/meminfo;ls /sys/devices/system/cpu/cpu*;m5 checkpoint;m5 readfile|sh")
        f.close()
        args.readfile="m5out/boot/readfile"
        m5.options.outdir="m5out/boot"
        m5.core.setOutputDir(m5.options.outdir)
    else:
        optee_m5out.init_m5out(args)
    
    root = build_gem5_root_and_system(args)
    root.apply_config(args.param)
    parse_and_apply_restart_msg(args,root,restart_msg)
    if args.build_bootpoint:
        print("BOOT MODE:",args.cpu)
        m5.instantiate()
    elif hasattr(root,"_cpt"):
        m5.instantiate(root._cpt)
    elif args.from_bootpoint:
        if os.path.exists("m5out/boot/bootpoint"):
            m5.instantiate("m5out/boot/bootpoint")
        else:
            print("bootpoint missing")
            sys.exit(1)
    elif args.restore is not None:
        m5.instantiate(args.restore)
    else:
        m5.instantiate()
    if args.build_bootpoint:
        do_dot(root,m5.options.outdir, "system.dot")
        do_ruby_dot(root,m5.options.outdir, "system.dot")
    root.system.post_instantiation_init()
    
    #INSTANTIATED
    if args.dtb_gen:
        # No run, autogenerate DTB and exit
        root.system.generateDtb(os.path.join(m5.options.outdir, 'system.dtb'))
    else:
        run(args)
    
    #signal.signal(signal.SIGINT, lambda *args: None)
    #sleep()


if __name__ == "__m5_main__":
    g5_fork_handler.fork_gem5(main)
