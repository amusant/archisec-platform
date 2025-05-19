#This file have to be imported inside gdb 
import gdb
from gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from tee_time.implem.am_base import AM_HandlerBase
import os
from tee_time.tt_ini import TeeTimeIniFile

from tee_time.vs_lib import kep


from tee_time.vs_lib.ini_param import IniFile
from tee_time.tt_gem5 import TEETimeGem5Interface
from attack_helper.res_extract import AttackResExtracter




class AttackMonitorBase(TEETimeGem5Interface,AM_HandlerBase,):
    def setup(self):
        kep_list=kep.gen_label_list(self.LABEL_CSV_FILE())
        super().setup_am(kep_list)
        return #M5env applied here

    def __init__(self):
        gdb.execute("set pagination off")
        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.openINI()
        #fix INI
        #if self.INI["attack_monitor"]!=None and self.INI["attack"]!=None:
        #    for p in self.INI["attack"].keys():
        #         self.INI["attack_monitor"][p]=self.INI["attack"][p]
        #    self.INI.remove_group("attack")
            
        
        self.INI.add_completing_prop("attack_monitor","label","label.csv","path is relative to m5out subfolders",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("attack_monitor","VICTIM_ELF",'',"victim binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("attack_monitor","VICTIM_TYPE","ta","victim type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        self.INI.add_completing_prop("attack_monitor","ATTACK_ELF",'',"attacl binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("attack_monitor","ATTACK_TYPE","ta","attack elf type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        self.INI.add_completing_prop("attack_monitor","ATTACK_ELF_OFFSET","ta","attack elf offset",
                                )
        self.INI.add_completing_prop("attack_monitor","thread","ta","attack current thread",
                                )

        #normal init
        m5env=self.INI["m5env"].__dict__()
        attack_monitor_m5env=self.INI["attack_monitor.m5env"].__dict__()
        super().__init__("schedule",m5env)
        self.setupBp.set_m5env(attack_monitor_m5env)
        #configuring scan
        if self.INI["attack_monitor"]("AUTO_LABELS").flag():
            self.extract_label_from_report(self.VS_REPORT_FILE())
        if self.INI["attack_monitor"]("AUTO_VICTIMS").flag():
            self.extract_info_from_report(self.VS_REPORT_FILE())
            self.configure_attack_victims()
        else:
            #m5env attack_victims value is alreadt good
            #we just need to import detectable states
            #from INI
            self.KD_states=self.INI["attack_monitor"]["DETECTABLE_STATES"].split(" ")
        self.INI.save("gdb.ini",True)
vbase=None
def main_f(reset_count):
    global vbase
    print("Running attack_monitor:",reset_count)
    if (reset_count>0):
        vbase.clean()
        del vbase
    vbase=AttackMonitorBase()
if __name__ == "__main__":
    RESETABLE_GDB_GEM5(main_f)