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
from binary_inv import *
from tools import *
import shutil


first=None
NEXTI_ADDRESS=0
ATTACK_THREAD=0


ATTACK_BIN="../../bin/attack"
TEE_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
TA_BIN="../../bin/a734eed9-d6a1-4244-aa50-7c99719e7b7b.elf"
VICTIM_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
ATTACK_GENERATED_SRC="../../src/attack/generated/core.cpp"
OS_BIN="../../../../lib/optee_tf-a/linux/vmlinux"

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
    
class FirstVictimBreakpoint(BinIndpBP):
    def __init__(self,spec,ta_offset):
          super(FirstVictimBreakpoint,self).__init__(spec,TA_BIN,symbol_offset=ta_offset)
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

class TAEntryBreakpoint(BinIndpBP):
    def __init__(self,victim_entry):
          self._victim_entry=victim_entry
          super(TAEntryBreakpoint,self).__init__("thread_enter_user_mode",TEE_BIN)
          self.enabled = True
    def main(self):
        try:
            thread=gdb.selected_thread().num-1
            frame= gdb.selected_frame()
            print("current thread:",thread)
            print(frame.older().function().name)
            if(frame.older().function().name != "user_ta_enter"):
                return BP_CONTINUE
            frame.older().select()
            print("entry_func:",gdb.parse_and_eval("utc->uctx.entry_func"))
            self.enabled=False
        except:
            self.enabled=True
            return BP_CONTINUE
        self.compute_ta_offset()
        self.victimBP=FirstVictimBreakpoint(self._victim_entry,self._ta_offset)
        goSlow()
        return BP_CONTINUE
    def compute_ta_offset(self):
        entry_func=int(gdb.parse_and_eval("utc->uctx.entry_func"))
        entry_ta=0
        with open(TA_BIN.replace(".elf",".map")) as f:
            for l in f.readlines():
                m=re.match(".+ (0x[a-f\d]+) +__ta_entry",l)
                if m:
                    entry_ta=int(m.group(1),16)
        self._ta_offset=entry_func-entry_ta         
        
    def stop(self):
        self.changeBin()
        return self.main()


        



class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.attack_th=2
        self.victim_th=1
        super(SetupBreakpoint,self).__init__(spec,"")
        
    def stop(self):
        self.changeBin()
        
        self.enabled=False
        m5setenv("attack_th",1<<self.attack_th)
        m5setenv("victim_th",1<<self.victim_th)
        m5setenv("attack_args","0x60631c0 0x60c3c40")
        m5setenv("victim_args",'1024 "test-message"')
        m5setenv("disable_attack","true")
        #m5setenv("dont_install_ta","true")
        self.attack_bp=TAEntryBreakpoint("TA_OpenSessionEntryPoint")
        monitor("flush")
        #goFast()
        return BP_CONTINUE

        


#gdb.events.stop.connect(event_handler)

gdb.execute("set pagination off")
gdb.execute("set max-value-size unlimited")


gdb.execute("symbol-file")
gdb.execute("symbol-file "+OS_BIN)

setupBp=SetupBreakpoint("*0xffff80001000782c")

M5OUT_DIR=m5out()
os.chdir(M5OUT_DIR)
print("gem5:",M5OUT_DIR)
print("debug_victim.py:",os.getcwd())
TelnetHandler.open("system.terminal")
