#This file have to be imported inside gdb 
import os
import sys
import gdb
import re
from my_commands import *
from label import Label,gen_label_list
import random
import datetime
import bin_master
from binary_inv import *
from tools import *
import shutil


first=None
NEXTI_ADDRESS=0
ATTACK_THREAD=0


ATTACK_BIN="../../bin/attack"
VICTIM_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"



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
        super(SetupBreakpoint,self).__init__(spec,"")
        
    def stop(self):
        self.changeBin()
        
        self.enabled=False
        m5setenv("attack_th",self.attack_th)
        m5setenv("victim_th",self.victim_th)
        m5setenv("attack_args","0x60631c0 0x60c3c40")
        m5setenv("victim_args",'1024 "test-message"')
        self.attack_bp=FirsAttackBreakpoint("main")
        return BP_CONTINUE

        


#gdb.events.stop.connect(event_handler)




INIT_GDB_GEM5()

gdb.execute("symbol-file")
gdb.execute("symbol-file "+HOST_BIN)

setupBp=SetupBreakpoint("*0xffff80001000782c")