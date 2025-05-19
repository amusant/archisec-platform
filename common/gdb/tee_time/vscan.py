#This file have to be imported inside gdb 
import gdb
from gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from tee_time.implem.vscan_base import VictimScanHandlerBase
import os
from tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from tee_time.tt_ini import TeeTimeIniFile
import my_commands

from tee_time.vs_lib import kep
from tee_time.tt_gem5 import TEETimeGem5Interface






class VictimScanBase(TEETimeGem5Interface,VictimScanHandlerBase):
   
    def setup(self):
        kep_list=kep.gen_label_list(self.LABEL_CSV_FILE())
        super().setup_vs(kep_list)

    def __init__(self):

        
        gdb.execute("set pagination off")
        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.INI=TeeTimeIniFile("gdb.ini")
        self.INI.add_completing_prop("general","label","label.csv","path is relative to m5out subfolders",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_ELF",'',"victim binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_TYPE","ta","victim type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        #m5env (forcing props)
        self.INI.add_completing_prop("m5env","disable_attack",None,"disabling attack?[true/false]")

        self.INI.add_completing_prop("m5env","attack_args","","attack args")
        
        #victim_scan
        self.INI.add_completing_prop("victim_scan","NONE_RAND_MIN",'80000',"rand max [int]",
              check_lambda=lambda x: x.isnumeric(),translate_lambda=lambda x:x)                  
        self.INI.add_completing_prop("victim_scan","NONE_RAND_MAX",'800000',"rand min [int]",
               check_lambda=lambda x: x.isnumeric()and int(x)>=int(self.INI["victim_scan"]["NONE_RAND_MIN"]),translate_lambda=lambda x:x)    




        self.INI.complete("general","label")


        self.INI.complete("victim_scan","NONE_RAND_MIN")
        self.INI.complete("victim_scan","NONE_RAND_MAX")
        print("RandomBP:",self.INI["victim_scan"]["NONE_RAND_MIN"],self.INI["victim_scan"]["NONE_RAND_MAX"])

        #monitor("fast")

        #Configuring
        self.TRACKER_MODE=self.INI["victim_scan"]["TRACKER_MODE"]
        self.TRACKER_ADD_ORIGIN=(self.INI["victim_scan"]("TRACKER_ADD_ORIGIN").flag(True))
        self.L2_FLUSH=(self.INI["victim_scan"]("L2_FLUSH").flag())
        self.L1_FLUSH=(self.INI["victim_scan"]("L1_FLUSH").flag())
        self.INI["victim_scan"]("flush_victim").flag(False)
        self.DROP_UNSECURE=self.INI["victim_scan"]["DROP_UNSECURE"]

        #normal init
        m5env=self.INI["m5env"].__dict__()
        vs_m5env=self.INI["victim_scan.m5env"].__dict__()
        disable_on_fly_report=not(self.INI["victim_scan"]("on_fly_report").flag(True))
        super().__init__("schedule",m5env,disable_on_fly_report=disable_on_fly_report)
        self.setupBp.set_m5env(vs_m5env)
        
        #configuring scan
        self.SCAN().score_value["none"]=complex(self.INI["victim_scan"]["SCORE_NONE"])
        self.SCAN().score_value["kep"]=complex(self.INI["victim_scan"]["SCORE_KEP"])
        self.SCAN().score_value["conflict"]=complex(self.INI["victim_scan"]["SCORE_CONFLICT"])
        self.SCAN().report_count["noise"]=self.INI["victim_scan"]("REPORT_NOISE_SETS").int()

        self.INI.save("gdb.ini",True)
        
vbase=None
def main_f(reset_count):
    global vbase
    print("Running vscan:",reset_count)
    if (reset_count>0):
        vbase.clean()
        del vbase
    vbase=VictimScanBase()
if __name__ == "__main__":
    RESETABLE_GDB_GEM5(main_f)