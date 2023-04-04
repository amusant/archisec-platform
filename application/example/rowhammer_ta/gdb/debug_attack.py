#This file have to be imported inside gdb 
import os
import sys
import gdb
import re
from my_commands import *
import random
import datetime
from auto_elf import *
from binary_inv import *
from ta_bp import TABreakpoint
from tools import *
from gdb_config import INIT_GDB_GEM5
import shutil


first=None


class FirsAttackBreakpoint(BinIndpBP):
    def __init__(self,spec):
          super(FirsAttackBreakpoint,self).__init__(spec,ATTACK_ELF)
          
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
        super(EndBreakpoint,self).__init__(spec,ATTACK_ELF,*args,**kwargs)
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
        m5setenv("attack_args","")
        m5setenv("victim_args",'')
        self.attack_bp=FirsAttackBreakpoint("main")
        self.ta_init_cmd_bp=TABreakpoint("cmd_init",ATTACK_TA_ELF,True)
        return BP_CONTINUE

        




INIT_GDB_GEM5()
CHANGE_CURRENT_ELF(HOST_ELF)


setupBp=SetupBreakpoint("*0xffff800010001c04")
TelnetHandler.open("system.terminal")