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
from TA_bp import TABreakpoint,TAElfInfo
from tools import *
from gdb_config import INIT_GDB_GEM5
from linux_bp import LinuxBreakpoint,LinuxElfInfo
import shutil


first=None


class AttackBreakpoint(LinuxBreakpoint):
    def __init__(self,spec,fs_name,elf):
        elfi=LinuxElfInfo(elf,fs_name)
        super(AttackBreakpoint,self).__init__(spec,elfi)
        self.enabled=True
    def stop(self):
        print("example")
        return BP_STOP
    
class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.attack_th=2
        self.victim_th=1
        super(SetupBreakpoint,self).__init__(spec,OS_ELF)
        
    def stop(self):
        self.changeBin()
        
        self.enabled=False
        m5setenv("attack_th",self.attack_th)
        m5setenv("victim_th",self.victim_th)
        m5setenv("attack_args","")
        m5setenv("victim_args",'')
        self.attack_bp=AttackBreakpoint("main","/mnt/attack",ATTACK_ELF)
        self.ta_init_cmd_bp=TABreakpoint("cmd_init",TAElfInfo(ATTACK_TA_ELF),True)
        return BP_CONTINUE

        




INIT_GDB_GEM5()
CHANGE_CURRENT_ELF(OS_ELF)


setupBp=SetupBreakpoint("*0xffff800010001c88")
TelnetHandler.open("system.terminal")