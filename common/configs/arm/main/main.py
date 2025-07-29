import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import sys
from m5.util.dot_writer import do_dot, do_dvfs_dot
from m5.util.dot_writer_ruby import do_ruby_dot
import m5.core

from contextlib import redirect_stderr
import m5out
import tools
import g5_fork_handler
import importlib
import traceback
root=None

BOOTPOINT_M5OUT="m5out/boot"

def run(args):
    import gdbmon
    from arm.main import auto_events
    global root
    exit_code=0
    print("M5OUT:",m5.options.outdir)
    #FirstCycleEvent(root,args)
    event=None
    with auto_events.WhileRunningEvents(root,args) as wre:
        while True:   
                try:
                    event = m5.simulate()
                except:
                    print("Simulation Error")
                    traceback.print_exc(file=sys.stdout)
                exit_msg = event.getCause()
                if exit_msg == "checkpoint":
                    if args.build_bootpoint:
                        print("Dropping checkpoint at tick %d (bootmode)" % m5.curTick())
                        cpt_dir = os.path.join(BOOTPOINT_M5OUT, "bootpoint")
                        m5.checkpoint(os.path.join(cpt_dir))
                        print("Checkpoint done.")
                        break
                    else:
                        print("Dropping checkpoint at tick %d" % m5.curTick())
                        cpt_dir = os.path.join(m5.options.outdir, "cpt.%d" % m5.curTick())
                        m5.checkpoint(os.path.join(cpt_dir))
                        print("Checkpoint done.")
                        #continue simulation
                elif exit_msg == "m5_fail instruction encountered":
                    exit_code=tools.handle_m5fail(event.getCode(),args)
                    break
                elif "GDB_MONITOR:" in exit_msg:
                    print("gdb:",exit_msg)
                    msg=exit_msg.split(":",1)[1]
                    if gdbmon.handle_GBD_MONITOR(msg,root,args):
                        exit_code=event.getCode()
                        break
                else:
                    print(exit_msg, "@", m5.curTick() ,"with",event.getCode())
                    exit_code=event.getCode()
                    break
    return exit_code

def build_gem5_root_and_system(args,full_system=True):
    #late import
    import arm.main.system as system
    importlib.reload(system)

    root = Root(full_system=full_system,)
    root.system = system.ClusterBasedSystem(root,args)
    root.system.system_init(args)
    return root

def main(restart_msg):
    from args import main_args
    from g5_restartmsg import parse_and_apply_restart_msg
    import soc_families
    global root
    args = main_args()

    #M5OUT MAINTENANCE
    #backup mode (updating backup if needed)
    if args.backup_all_m5out:
        m5out.backup_all_m5out(args)
        sys.exit(0)
        return
    if args.create_m5out:
        m5out.create_m5out(args)
        sys.exit(0)
        return
    
    full_system=True
    #boot mode overwrite (only boot and create)
    if args.build_bootpoint:
        soc_config=soc_families.soc_conf_resolver(args)
        args.soc_config=soc_config.fs_workload._bootpoint_soc_config()
        if not os.path.exists(BOOTPOINT_M5OUT):
            os.mkdir()
        m5.options.outdir=BOOTPOINT_M5OUT
        m5.core.setOutputDir(m5.options.outdir)
    else:
        m5out.init_m5out(args)
    #From this point onward, m5out dir should not change

    #detecting is we are in full system mode
    if args.run_fs or args.dtb_gen:
        full_system=True
    elif args.run_se:
        full_system=False

    #ROOT init
    root = build_gem5_root_and_system(args,full_system)
    root.apply_config(args.param)

    #Setting checkpoint
    if args.from_bootpoint:
        root._cpt=f"{BOOTPOINT_M5OUT}/bootpoint"
    if args.from_cpt is not None:
        root._cpt=args.from_cpt
    #The restart message can also modify "root._cpt"
    parse_and_apply_restart_msg(args,root,restart_msg)

    if hasattr(root,"_cpt"):#instantiate with a checkpoint
        if not os.path.exists(root._cpt):
            alternative=m5.options.outdir+"/"+root._cpt
            if os.path.exists(alternative):
                root._cpt=alternative
        if os.path.exists(root._cpt):
            print(f"Instantiating from checkpoint:{root._cpt}")
            m5.instantiate(root._cpt)
        else:
            print(f"Checkpoint missing:{root._cpt}")
            sys.exit(1)
            return
    else:
        if args.build_bootpoint:
            print("BOOT MODE:",root.system.get_soc_config_str())
        m5.instantiate()
    
    if args.build_bootpoint:
        do_dot(root,m5.options.outdir, "system.dot")
        do_ruby_dot(root,m5.options.outdir, "system.dot")

    #Post-instantiation
    root.system.post_instantiation_init()
    
    #INSTANTIATED

    if args.dtb_gen:
        # No run, autogenerate DTB and exit
        root.system.generateDtb(os.path.join(m5.options.outdir, 'system.dtb'))
    else:
        exit_code=run(args)
        sys.exit(exit_code)


if __name__ == "__m5_main__":
    g5_fork_handler.fork_gem5(main)
