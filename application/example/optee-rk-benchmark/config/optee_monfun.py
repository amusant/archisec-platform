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
from rk_tools import *
from contextlib import redirect_stderr
import code
import readline

#function are fun(root,code,match,line):

def debug_flag(root,code,m,line):
    f=m.group(1)
    on_off=m.group(2)
    if f in m5.debug.flags:
        if on_off=="off":
            m5.debug.flags[f].disable()
            print("debug flag",f,"switched off")
        elif on_off =="on":
            m5.debug.flags[f].enable()
            print("debug flag",f,"switched on")
    else:
        if f=="list":
            root.system.workload.sendToGdb(",".join(m5.debug.flags))
        else:
            print("debug flag",f,"don't exist")
def interact(root,c,m,line):
    try:
            code.interact(local=locals())
    except SystemExit:
            pass

def gdbDisableAttack(root,code,m,line):
    disableAttack()

def dumpCacheRaw(root,code,m,c):
    cache=None
    m=re.search("^dumpCacheRaw:(\d+),(\d+),(.+)",c)
    if m:
        cluster_i=int(m.group(1))
        cpu_i=int(m.group(2))
        cache_member=m.group(3)
        cache=root.system._clusters[cluster_i].cpus[cpu_i].__getattr__(cache_member)
    else:
        m=re.search("^dumpCacheRaw:(\d+),(.+)",c)
        cluster_i=int(m.group(1))
        cache_member=m.group(2)
        cache=root.system._clusters[cluster_i].__getattr__(cache_member)
    #dumping cache
    dump_cache(cache,root)

def dumpCache(root,code,m,c):
    cache=None
    m=re.search("^dumpCache:(\d+),(\d+),(.+)",c)
    if m:
        cluster_i=int(m.group(1))
        cpu_i=int(m.group(2))
        cache_member=m.group(3)
        cache=root.system._clusters[cluster_i].cpus[cpu_i].__getattr__(cache_member)
    else:
        m=re.search("^dumpCache:(\d+),(.+)",c)
        cluster_i=int(m.group(1))
        cache_member=m.group(2)
        cache=root.system._clusters[cluster_i].__getattr__(cache_member)
    dump_and_filter_cache(cache,root)
    
def callibrateCacheCheck(root,code,m,c):
    cache=None
    m=re.search("^callibrateCacheCheck:(\d+),(\d+),(.+)",c)
    if m:
        cluster_i=int(m.group(1))
        cpu_i=int(m.group(2))
        cache_member=m.group(3)
        cache=root.system._clusters[cluster_i].cpus[cpu_i].__getattr__(cache_member)
    else:
        m=re.search("^callibrateCacheCheck:(\d+),(.+)",c)
        cluster_i=int(m.group(1))
        cache_member=m.group(2)
        cache=root.system._clusters[cluster_i].__getattr__(cache_member)
    callibrate_cachecheck(cache,root)

def cacheCheck(root,code,m,c):
    cache=None
    m=re.search("^cacheCheck:(\d+),(\d+),(.+)",c)
    if m:
        cluster_i=int(m.group(1))
        cpu_i=int(m.group(2))
        cache_member=m.group(3)
        cache=root.system._clusters[cluster_i].cpus[cpu_i].__getattr__(cache_member)
    else:
        m=re.search("^cacheCheck:(\d+),(.+)",c)
        cluster_i=int(m.group(1))
        cache_member=m.group(2)
        cache=root.system._clusters[cluster_i].__getattr__(cache_member)
    cachecheck(cache,root)

def checkpoint(root,code,m,c):
    name=m.group(1)
    cpt_dir = os.path.join(m5.options.outdir, name)
    m5.checkpoint(os.path.join(cpt_dir))
    print("checkpoint taken")
    
def gdbexit(root,code,m,c):
    exit(int(m.group(1)))
    
def restore(root,code,m,c):
    name=m.group(1)
    cpt_dir = os.path.join(m5.options.outdir, name)
    checkpoint_restore(root,cpt_dir)

def add_elf_file(root,code,m,c):
    offset=int(m.group(1))
    file_name=m.group(2)
    root.system.workload.loadSymbolFromElf(file_name,offset)

def flush(root,code,m,c):
    m5.memWriteback(root)
    m5.memInvalidate(root)
    print("all cache flushed")
    
def step(root,code,m,c):
    thread=int(m.group(1))
    inst=int(m.group(2))
    reason=""
    if code>0:
        reason=str(m.group(3))
    print("c:",code,", schedule trap on ", thread, "in", inst,"with",reason)
    root.system.workload.triggerGDB(1,thread,reason,inst)

def fast(root,code,m,c):
    root.system.fast()
    root.system.workload.sendToGdb("switching cpu to fast\n")
    
def slow(root,code,m,c):
    root.system.slow()
    root.system.workload.sendToGdb("switching cpu to slow\n")

def stdout(root,code,m,c):
    change_stdout(m.group(1))

def pmccntr(root,code,m,c):
    i=int(m.group(1))
    j=int(m.group(2))
    print("PMCCNTR:",i,",",j,":",root.system._clusters[i].active_cpus()[j].isa[0].pmu.get_PMCCNTR())
    root.system.workload.sendToGdb(str(root.system._clusters[i].cpus[j].isa[0].pmu.get_PMCCNTR()))

def tick(root,c,m,line):
    #try:
    #        code.interact(local=locals())
    #except SystemExit:
    #        pass
    root.system.workload.sendToGdb(str(m5.curTick()))
    
def m5out(root,code,m,c):
    root.system.workload.sendToGdb(os.path.abspath(m5.options.outdir))
    
def translate(root,code,m,c):
    addr=int(m.group(2))
    thread_id=int(m.group(1))
    r=root.system.workload.translateAddr(thread_id,addr)
    root.system.workload.sendToGdb(hex(r))
def setenv(root,code,m,c):
    key=m.group(1)
    value=m.group(2)
    root.system.setM5env(key,value)
    root.system.workload.sendToGdb(f"m5env[{key}]={value}\n")

def setPhysicalWp(root,code,m,c):
    r=root.system.workload.setPhysicalWatch(bool(m.group(1)))
    
def mon_exec(root,code,m,c):
    try:
        exec(m.group(1),{"root":root,"system":root.system,"print":root.system.workload.sendToGdb})
    except BaseException as e:
        root.system.workload.sendToGdb(str(e))
        
def gdbReason(root,code,m,c):
    r=root.system.workload.getGDBStopReason()
    root.system.workload.sendToGdb(r)
    
def fullsystem_systemcall(root,code,m,c):
    if root.full_system:
        root.system.workload.sendToGdb("fs")
    else:
        root.system.workload.sendToGdb("se")