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
from raw_elf import RawElfInfo
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
import os
import shutil
import re
from victim_scan.vs_lib import *
import time
import asyncio
from victim_scan.vs_lib.dump_helper.cache import CacheDumpHelper
def PRINT(message):
    stars=['*']*os.get_terminal_size().columns
    s=(len(stars)-len(message))//2
    e=s+len(message)
    print(''.join(stars))
    print(''.join(stars[0:s])+message.upper()+''.join(stars[e:]))
    print(''.join(stars))
class ScriptHandlerBase:
    def LABEL_CSV_FILE(self):
        return "label.csv"
    def VS_REPORT_FILE(self):
        return "report.txt"
    def _GET_VICTIM_ELFI(self):
        _elf_file="example.elf"
        _elf_file_system_name=""
        _elf_type="ta"
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)
    def _GET_ATTACK_ELFI(self):
        _elf_file="example.elf"
        _elf_file_system_name=""
        _elf_type="ta"
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)
    def M5_EXIT(self):
        return False
    def GET_VICTIM_ELFI(self):
        if not hasattr(self,"_victim_elfi"):
            self._victim_elfi=self._GET_VICTIM_ELFI()
        return self._victim_elfi
    def GET_ATTACK_ELFI(self):
        if not hasattr(self,"_attack_elfi"):
            self._attack_elfi=self._GET_ATTACK_ELFI()
        return self._attack_elfi
    def _get_elfi(self,_elf_file,_elf_type="elf",_elf_system_name=None,
        _load_offset=0,_threads=None):
        if is_fullsystem():
            if _elf_type=="elf":
                return RawElfInfo(_elf_file,load_offset=_load_offset,thread=_threads)
            elif _elf_type=="ta":
                return TAElfInfo(_elf_file)
            elif _elf_type=="linux":
                return LinuxElfInfo(_elf_file,_elf_system_name)
                                    
            else:
                print("error")
        else:
            print("System Call mode")#no load offset
            return RawElfInfo(_elf_file,thread=_threads)
    def clock_start(self):
        self.start_time=time.time()
    def clock_end(self):
        self.end_time=time.time()
    def setup(self,):
        self.clock_start()
        #only stop if exception is raised
        return
    def global_start(self,kep,bp):
        return BP_CONTINUE
    def global_end(self,kep,bp):
        self.clock_end()
        print("m5out:",M5OUT_DIR())
        if self.M5_EXIT():
            monitor("exit:0")
        return BP_STOP
    def m5env(self):
        return self._m5env
    def __init__(self,m5env={}):
        self._m5env=m5env
        pass