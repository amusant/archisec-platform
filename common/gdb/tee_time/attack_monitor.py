#This file have to be imported inside gdb 
import gdb
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
from tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from tee_time.implem.am_base import AM_HandlerBase
import os
#import my_commands
#from tools import*
#import gdb_mem 
#from random_bp import StepBp
#from binary_inv import *
#import sys
#import random
#import datetime
#from auto_elf import *
#
#import os
#import shutil
#import re
#from victim_scan.vs_lib import *
from tee_time.vs_lib import kep
#import time
#import asyncio
#
#from victim_scan.vs_lib.dump_helper.cache import CacheDumpHelper

from tee_time.vs_lib.ini_param import IniFile
from attack_helper.res_extract import AttackResExtracter




class AttackMonitorBase(AM_HandlerBase):
    #GENERAL CALLS
    def SCHEDULE_STEP_CALL(self,thread,inst_count,reason):
        return gdb.execute({f"monitor step:{thread},{inst_count},{reason}"})
    def GET_GDB_REASON_CALL(self):
        return gdb.execute("monitor getGdbReason",to_string=True)
    def GET_SIMULATOR_TICK_CALL(self):
        return int(gdb.execute("monitor tick",to_string=True))
    def THREAD_TO_CPU(self,thread):
        return thread-4
    def LABEL_CSV_FILE(self):
        return self.INI["general"]["label"]
    def M5_EXIT(self):
        return self.INI["general"]("M5_EXIT").flag(False)
    def VS_REPORT_FILE(self):
        return "report.txt"
    def ATTACK_START(self):
        return self.INI["attack"]["start"]
    def ATTACK_END(self):
        return self.INI["attack"]["end"]
    def EXTRACTER_POS(self):
        return self.INI["attack"]["extract"]
    def IRQ_POS_VICTIM(self):
        return "*0xfffffbfffdbf9c84","*0x30002104"
    def IRQ_POS_ATTACK(self):
        return "*0xfffffbfffdbf9c84","*0x30002104"
    def GET_CNT_CMD(self):
        return "monitor PMCCNTR:1,"+str(self.attack_thread()-4)
    def IRQ_DEBUG(self):
        return self.INI["attack"]("IRQ_DEBUG").flag(False)
    def IS_SYSTEMCALL(self):
        return is_systemcall()
    def IS_FULLSYSTEM(self):
        return is_fullsystem()
    def M5_SET_ENV(self,k,var):
        return m5setenv(k,var)
    def GO_FAST_ENABLED(self):
        return self.INI["general"]("FAST").flag(True)
    def GO_FAST(self):
        goFast()
    def GO_SLOW(self):
        goSlow()
        gdb.execute(f"anotateMMU {self.CLUSTER_TARGET()}:{1}:on")
        gdb.execute(f"anotateMMU {self.CLUSTER_TARGET()}:{0}:on")
    def OUTPUT_GDB(self):
        return "output.gdb"
    def EXTRACT_RES_OUT(self):
        return "extract.res"
    def CLUSTER_TARGET(self):
        return "1"
    def GET_EXTRACTER(self):
        return AttackResExtracter(self.EXTRACT_RES_OUT(),[conf.config_id for conf in self.kds_config.values()])
    def _GET_VICTIM_ELFI(self):
        _elf_file=self.INI["general"]["VICTIM_ELF"]
        _elf_file_system_name=self.INI["general"]["VICTIM_FS_NAME"]
        _elf_type=self.INI["general"]["VICTIM_TYPE"]
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)
    def _GET_ATTACK_ELFI(self):
        _elf_file=self.INI["attack"]["ATTACK_ELF"]
        _elf_file_system_name=self.INI["attack"]["ATTACK_FS_NAME"]
        _elf_type=self.INI["attack"]["ATTACK_TYPE"]
        _elf_offset=self.INI["attack"]("ATTACK_ELF_OFFSET").hex()
        _elf_thread=self.INI["attack"]("thread").int()+1
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name,_elf_offset,_elf_thread)
    def setup(self):
        kep_list=kep.gen_label_list(self.LABEL_CSV_FILE())
        super().setup_am(kep_list)
        return #M5env applied here

    def __init__(self):

        INIT_GDB_GEM5()
        gdb.execute("set pagination off")
        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.INI=IniFile("gdb.ini")
        self.INI.add_completing_prop("general","label","label.csv","path is relative to m5out subfolders",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_ELF",'',"victim binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_TYPE","ta","victim type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        self.INI.add_completing_prop("attack","ATTACK_ELF",'',"attacl binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("attack","ATTACK_TYPE","ta","attack elf type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        self.INI.add_completing_prop("attack","ATTACK_ELF_OFFSET","ta","attack elf offset",
                                )
        self.INI.add_completing_prop("attack","thread","ta","attack current thread",
                                )

        #normal init
        m5env=self.INI["m5env"].__dict__()
        super().__init__("schedule",m5env)
        
        #configuring scan
        if self.INI["attack"]("AUTO_LABELS").flag():
            self.extract_label_from_report(self.VS_REPORT_FILE())
        if self.INI["attack"]("AUTO_VICTIMS").flag():
            self.extract_info_from_report(self.VS_REPORT_FILE())
            self.configure_attack_victims()
        else:
            #m5env attack_victims value is alreadt good
            #we just need to import detectable states
            #from INI
            self.KD_states=self.INI["attack"]["DETECTABLE_STATES"].split(" ")
        self.INI.save("gdb.ini",True)
        
if __name__ == "__main__":
    vbase=AttackMonitorBase()