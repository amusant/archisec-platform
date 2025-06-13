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
from optee_args import *
from optee_tools import *
from contextlib import redirect_stderr
from optee_monfun import *
import code
import readline

#(match,code,fun)
#fun are function like fun(root,code,match,line)
#return True to quit
GDB_MONITOR_FUNC=[
    ("^debug_flag:(\w+)(?::(on|off)|)",0,debug_flag),
    ("^interact",0,interact),
    ("^restart:(.*)",0,restart_gem5),
    ("^restart_msg:(\d+):(.*)",0,restart_gem5_msg),
    ("^i$",1,interact),
    ("^disableAttack$",0,gdbDisableAttack),
    ("^dumpCacheRaw:",0,dumpCacheRaw),
    ("^dumpCache:",0,dumpCache),
    ("^callibrateCacheCheck",0,callibrateCacheCheck),
    ("^cacheCheck",0,cacheCheck),
    ("^checkpoint:(\w[\w\d]+)",0,checkpoint),
    ("^exit:(\w+)",0,gdbexit),
    ("^restore:(\w+)",0,restore),
    ("^flush",0,flush),
    ("^step:(\w+),(\w+)$",0,step),
    ("^step:(\w+),(\w+),(.+)",1,step),#thread,inst_count,reason
    ("^getGdbReason",1,gdbReason),
    ("^fast",0,fast),
    ("^slow",0,slow),
    ("^stdout:((?:\/?[\w\d_-]+)+)$",0,stdout),
    ("^PMCCNTR:(\d+),(\d+)",0,pmccntr),
    ("^tick",0,tick),
    ("^m5out",0,m5out),
    ("^translate:(\d+),(\d+)",0,translate),
    ("^phyWp:(.+)",0,setPhysicalWp),
    ("^setenv:([^,]+),(.*)",0,setenv),
    ("exec:(.+)",0,mon_exec),
    ("^fs_se",0,fullsystem_systemcall),
    ("^elf:(\d+),(.+)",0,add_elf_file),
    ("^updateStats",0,update_stats)
]

def handle_GBD_MONITOR(message,root,args):
    print("GDB mon:",message)
    cmds=message.split(";")
    for c in cmds:
        for f in GDB_MONITOR_FUNC:
            m=re.search(f[0],c)
            if m:
                return f[-1](root,f[1],m,c)
        else:
            print("unknow monitor cmd:",c)
            return False

