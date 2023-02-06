#This file have to be imported inside gdb 
import os
import sys
import gdb
import re
sys.path.append("../../gdb")
sys.path.append("../../gdb/tools/")
sys.path.append("../../gdb/gdb_tools/")
from my_commands import *
from label import Label,gen_label_list
import random
import datetime
#import ta_bootstrap
import bin_master
from ta_bp import TABreakpoint
from binary_inv import *
import linux_gdb
from tools import *
import shutil
import traceback

first=None
NEXTI_ADDRESS=0
ATTACK_THREAD=0


ATTACK_BIN="../../bin/attack"
TA_BIN="../../bin/a734eed9-d6a1-4244-aa50-7c99719e7b7b.elf"
VICTIM_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
ATTACK_GENERATED_SRC="../../src/attack/generated/core.cpp"
HOST_BIN="../../bin/main"


gdb.execute("set pagination off")

def gdb_continue():
    gdb.execute("continue")

def monitor(fun,to_string=False):
    return gdb.execute("monitor "+fun,to_string=to_string)


def goSlow():
    monitor("slow")
    
def goFast():
    monitor("fast")
    pass
    
class FirstVictimBreakpoint(TABreakpoint):
    def __init__(self,spec):
          super(FirstVictimBreakpoint,self).__init__(spec,TA_BIN)
          self.enabled = True
    def main(self):
        self.thread=gdb.selected_thread().num-1
        frame= gdb.selected_frame()
        print("victim thread:",self.thread)
        goSlow()
    def stop(self):
        self.changeBin()
        self.enabled=False
        self.main()
        return BP_STOP
        #self.dynamic_extract=DynamicExtractBP("dynamic.log")

#class TAEntryBp(ta_bootstrap.TAEntryBreakpoint):
#    def __init__(self):
#        super(TAEntryBp,self).__init__(None)
#    def main(self,args):
#        if not hasattr(self,"victimBP"):
#            self.victimBP=FirstVictimBreakpoint("TA_OpenSessionEntryPoint",self.ta_offset())
#        return BP_CONTINUE



class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.attack_th=2
        self.victim_th=1
        super(SetupBreakpoint,self).__init__(spec,bin_master.OS_BIN)
        
    def stop(self):
        self.changeBin()
        
        self.enabled=False
        m5setenv("attack_th",self.attack_th)
        m5setenv("victim_th",self.victim_th)
        m5setenv("attack_args","0x60631c0 0x60c3c40")
        m5setenv("victim_args",'1024 "test-message"')
        m5setenv("disable_attack","true")
        m5setenv("dont_install_ta","false")
        #self.entry_bp=TAEntryBp()
        #self.ta_exit=ta_bootstrap.TAExitBreakpoint(None)
        try:
            if not hasattr(self,"victimBP"):
                self.victimBP=FirstVictimBreakpoint("TA_OpenSessionEntryPoint")
        except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
            
        monitor("flush")
        #goFast()
        return BP_CONTINUE

class HostBP(linux_gdb.LinuxBinBP):
    def __init__(self,spec):
        super(HostBP,self).__init__(spec,HOST_BIN,"/mnt/main")
    def stop(self):
        self.changeBin()
        return BP_STOP

#gdb.events.stop.connect(event_handler)

gdb.execute("set pagination off")
gdb.execute("set max-value-size unlimited")


gdb.execute("symbol-file")
gdb.execute("symbol-file "+HOST_BIN)

setupBp=SetupBreakpoint("*0xffff800010001c04")

host_bp=HostBP("main")
M5OUT_DIR=m5out()
os.chdir(M5OUT_DIR)
print("gem5:",M5OUT_DIR)
print("debug_victim.py:",os.getcwd())
TelnetHandler.open("system.terminal")
