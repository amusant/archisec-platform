#This file have to be imported inside gdb 
import gdb
import my_commands
from tools import*
import gdb_mem 
from random_bp import StepBp
from binary_inv import *
import sys
import random
import datetime
from auto_elf import *
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
from tee_time.vs_lib import *
from raw_elf import RawElfInfo,RawElfBp
import os
import shutil
import re

import time


gdb.execute("set pagination off")

from attack_helper.res_extract import AttackResExtracter




class SetupBreakpoint (BinIndpBP):
    class AttackStartBP(RawElfBp):
        def stop(self):
            goSlow()
            return BP_CONTINUE
    def __init__(self,spec):
        self.ini=IniFile("gdb.ini")
        self._m5env=self.ini["m5env"]
        super(SetupBreakpoint,self).__init__(spec,"")
        if is_systemcall():
            self.stop()
    def stop(self):
        try:
            self.main()
            return BP_CONTINUE
        except BaseException as e:
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
            return BP_STOP
    def clock_start(self):
        self.start_time=time.time()
    def clock_end(self):
        self.end_time=time.time()
    def apply_env(self):
        for k in self._m5env.keys():
          m5setenv(k,str(self._m5env[k]))
        
    def main(self):
        self.changeBin()
        
        self.enabled=False
    
            
        self._m5env["disable_attack"]="false"
        #self._m5env["attack_args"]=self.attack_args
        self.apply_env()
        monitor("flush")
        #if (self.ini["general"]("FAST").flag(True)):
        #goFast()



INIT_GDB_GEM5()
#RawElfInfo("../../bin/attack_mod.ko",0xffff800000cc0000)
CHANGE_CURRENT_ELF(OS_ELF)
setupBp=SetupBreakpoint("schedule")
 
   
#first.main()
#disabling attack