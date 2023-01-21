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
    



class FirsAttackBreakpoint(BinIndpBP):
    def __init__(self,spec):
          super(FirsAttackBreakpoint,self).__init__(spec,ATTACK_BIN)
          
          self.enabled = True
    def main(self):
        global ATTACK_THREAD
        ATTACK_THREAD=gdb.selected_thread().num-1
        frame= gdb.selected_frame()
        print("attack thread:",ATTACK_THREAD)
        goSlow()
    def stop(self):
        self.changeBin()
        self.enabled=False
        v=gdb.parse_and_eval("argv[0]")
        try:
            print("exec:",str(v))
            self.main()
            return BP_STOP
        except:
           pass
        self.enabled=True
        return BP_CONTINUE
        #self.dynamic_extract=DynamicExtractBP("dynamic.log")
        

        
class EndBreakpoint (BinIndpBP):
    def __init__(self,spec,*args,**kwargs):
        super(EndBreakpoint,self).__init__(spec,ATTACK_BIN,*args,**kwargs)
    def stop (self):
        self.changeBin()
        self.enabled=False
        goFast()
        #output_pp()
        return BP_CONTINUE


class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.attack_th=2
        self.victim_th=1
        #with open(ATTACK_GENERATED_SRC,"r") as f:
        #    for l in f.readlines():
        #        m=re.search("victim on thread (.+)",l)
        #        if m:
        #            self.victim_th=int(m.group(1),16)if m.group(1)[0:2]=="0x" else int(m.group(1))
        #        m=re.search("attack on thread (.+)",l)
        #        if m:
        #            self.attack_th=int(m.group(1),16)if m.group(1)[0:2]=="0x" else int(m.group(1))
        super(SetupBreakpoint,self).__init__(spec,"")
        
    def stop(self):
        self.changeBin()
        
        self.enabled=False
        m5setenv("attack_th",1<<self.attack_th)
        m5setenv("victim_th",1<<self.victim_th)
        m5setenv("attack_args","0x60631c0 0x60c3c40")
        m5setenv("victim_args",'1024 "test-message"')
        #m5setenv("dont_install_ta","true")
        #shutil.copy(ATTACK_GENERATED_SRC,"core.cpp")
        self.attack_bp=FirsAttackBreakpoint("main")
        #self.end=EndBreakpoint("output_function(unsigned long)") 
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
print("attack.py:",os.getcwd())

