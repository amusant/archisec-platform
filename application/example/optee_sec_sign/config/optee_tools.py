
import os
import m5
import re
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import _m5.drain
import _m5.core
from _m5.stats import updateEvents as updateStatEvents
import argparse
import sys
m5.util.addToPath('../..')

from common import SysPaths
from common import MemConfig
from common import ObjectList
from common.cores.arm import HPI
from m5.util.fdthelper import *
import m5.debug
import workloads
from common.Caches import *
from common import ObjectList
from optee_misc import *
from optee_cluster import *
from optee_args import *
from optee_system import *
from contextlib import redirect_stderr
from optee_cachecheck import *
import code
import readline
readline.parse_and_bind("tab: complete")

in_roi=False
def reset_root():
    global root
    del root

def restore_stderr():
    if hasattr(m5,"_redir_fd_stderr") and type(m5._redir_fd_stderr)!=type(None):
        os.dup2(0, sys.stdout.fileno())
        os.close(m5._redir_fd_stderr )
        m5._redir_fd_stderr=None
def restore_stdout():
    if hasattr(m5,"_redir_fd_stdout") and type(m5._redir_fd_stdout)!=type(None):
        os.dup2(0, sys.stdout.fileno())
        os.close(m5._redir_fd_stdout )
        m5._redir_fd_stdout=None

def change_stdout(new_stdout):
    print("changing STDOUT to ", new_stdout)
    restore_stdout()
    m5._redir_fd_stdout = os.open(new_stdout,os.O_RDWR| os.O_APPEND | os.O_CREAT )
    os.dup2(m5._redir_fd_stdout  , sys.stdout.fileno())

def change_stderr(new_stderr):
    print("changing STDERR to ", new_stdout)
    restore_stderr()
    m5._redir_fd_stderr = os.open(new_stderr,os.O_RDWR| os.O_APPEND | os.O_CREAT )
    os.dup2(m5._redir_fd_stderr  , sys.stdout.fileno())

def change_debug_flags(flags,turn_off=False):
    on_flags = []
    off_flags = []
    for flag in flags:
        off = False
        if flag.startswith('-'):
            flag = flag[1:]
            off = True
        if flag not in m5.debug.flags:
            print("invalid debug flag '%s'" % flag, file=sys.stderr)
            continue
        if turn_off or off:
            m5.debug.flags[flag].disable()
        else:
            m5.debug.flags[flag].enable()
roi_started_once=False
def enter_roi(args):
    if args.ignore_roi:
        print("ROI signal ignored")
        return
    global in_roi
    in_roi=True
    global roi_started_once
    if not args.start_in_roi and not roi_started_once:
        print("Entering ROI checkpoint at tick %d" % m5.curTick()) 
        cpt_dir = os.path.join(m5.options.outdir, "roi_cpt")
        m5.checkpoint(os.path.join(cpt_dir))
        print("ROI Checkpoint done.")     
    if(args.roi_debug_flags):
        change_debug_flags(args.roi_debug_flags)
    if args.roi_stdout!="":
        print("entering ROI => piping everything to ", args.roi_stdout)
        m5._redir_fd = os.open(args.roi_stdout,os.O_RDWR| os.O_APPEND | os.O_CREAT )
        os.dup2(m5._redir_fd, sys.stdout.fileno())
        os.dup2(m5._redir_fd, sys.stderr.fileno())
    else:
        print("stdout is preserved")
    print("Entering ROI @ ",m5.curTick())
    roi_started_once=True

def leave_roi(args):
    global in_roi
    in_roi=False
    print("Leaving ROI @ ",m5.curTick())
    if args.roi_stdout!="":
        os.dup2(0, sys.stdout.fileno())
        os.dup2(0, sys.stderr.fileno())
        os.close(m5._redir_fd)
        print("restoring stdout and stderr")
    else:
        print("stdout and stderr are unchanged")
    change_debug_flags(args.roi_debug_flags,True)
    change_debug_flags(m5.options.debug_flags)
    print("leaving ROI")
def checkpoint_restore(ckpt_dir):
    ckpt = _m5.core.getCheckpoint(ckpt_dir)
    for obj in root.descendants(): 
        m5._drain_manager.preCheckpointRestore()
        obj.loadState(ckpt)
    print("Checkpoint restored")
def disableAttack():
    file=open(m5.options.outdir+"/readfile","r")
    lines=file.readlines()
    attack_zone=False
    for i in range(len(lines)):
        if lines[i][0:3]=="#@@":
            attack_zone=not attack_zone
            continue
        if attack_zone:
            lines[i]="#"+lines[i]
    file.close()
    file=open(m5.options.outdir+"/readfile","w+")
    file.write("".join(lines))
    file.close()

def handle_m5fail(code,args):
    global in_roi
    if(code==3):
        if(not in_roi):
            enter_roi(args) 
        else:
            leave_roi(args)
            
    else:
        print("unknown m5fail code=",code)
