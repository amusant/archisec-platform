#This file have to be imported inside gdb 
import gdb
import gdb_tools.my_commands as my_commands
from gdb_tools import*
from common.random_bp import StepBp
from common.binary_inv import *
import sys
import random
import datetime
from gdb_tools.auto_elf import *
from gdb_tools.gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME
from tee_time.vs_lib import *
from common.raw_elf import RawElfInfo,RawElfBp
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
        self.ATTACK_ELF_OFFSET=self.auto_executable_offset("system.platform.uart2.terminal")
        super(SetupBreakpoint,self).__init__(spec,"")
        if is_systemcall():
            self.stop()
    def auto_executable_offset(self,uart_file,help_str="attack"):
        try:
            with open(uart_file,"r") as f:
                for l in f.readlines():
                    if help_str in l:
                        #print(l)
                        m=re.search(r"__executable_start=([a-fA-F\d]+)",l)
                        if m:
                            #print(m.group(1))
                            try:
                                off=int(m.group(1),16)
                                return off
                            except:
                                pass
        except:
            pass
        return 0xaaaaaaaaa000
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
        if is_fullsystem():
            vtype=self.ini["general"]["VICTIM_TYPE"]
            if vtype=="elf":
                self.victim_elfi=RawElfInfo(self.ini["general"]["VICTIM_ELF"])
            elif vtype=="ta":
                self.victim_elfi=TAElfInfo(self.ini["general"]["VICTIM_ELF"])
            elif vtype=="linux":
                self.victim_elfi=LinuxElfInfo(self.ini["general"]["VICTIM_ELF"],self.ini["m5env"]["victim_fs_name"])
            else:
                print("error")
        else:
            print("System Call mode")
            self.victim_elfi=RawElfInfo(self.ini["general"]["VICTIM_ELF"])
        attack_th=int(self.ini["attack"]["thread"])
        if is_fullsystem():
            #self.attack_elfi=LinuxElfInfo(ATTACK_ELF,"/mnt/attack")
            self.attack_elfi=RawElfInfo(ATTACK_ELF,load_offset=self.ATTACK_ELF_OFFSET)
        else:
            self.attack_elfi=RawElfInfo(ATTACK_ELF)
        
            
        self._m5env["disable_attack"]="false"
        self.main_attack_bp=SetupBreakpoint.AttackStartBP("main",self.attack_elfi)
        self.res_extract=AttackResExtracter("extract.res",[100])
        #self._m5env["attack_args"]=self.attack_args
        self.apply_env()
        monitor("flush")
        #if (self.ini["general"]("FAST").flag(True)):
        goFast()



INIT_GDB_GEM5()
#RawElfInfo("../../bin/attack_mod.ko",0xffff800000cc0000)
CHANGE_CURRENT_ELF(OS_ELF)
setupBp=SetupBreakpoint("schedule")
 
   
#first.main()
#disabling attack