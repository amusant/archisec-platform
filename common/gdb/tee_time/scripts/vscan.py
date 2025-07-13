#This file have to be imported inside gdb 
import gdb
from gdb_tools.gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from .implem.vscan_base import VictimScanHandlerBase
import os
from gdb_tools.tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from tee_time.tt_ini import TeeTimeIniFile

from tee_time.vs_lib import kep
from tee_time.tt_gem5 import TTGem5_ScriptHandler,TEETimeGem5Interface

import gdb_tools.my_commands as my_commands




class VictimScanBase(TTGem5_ScriptHandler,VictimScanHandlerBase):
   
    def setup(self):
        kep_list=kep.gen_label_list(self.LABEL_CSV_FILE())
        super().setup_vs(kep_list)
    def scenario_end(self):
        pass #user defined scenario end
    def __init__(self,scenario_name="victim_scan",tt_gem5_intf=TEETimeGem5Interface()):

        self._vs_scenario_name=scenario_name
        gdb.execute("set pagination off")
        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.setup_tt_interface(tt_gem5_intf)

        #monitor("fast")
        
        #Configuring
        self.TRACKER_MODE=self.vs_scenario_ini_group()["TRACKER_MODE"]
        self.TRACKER_ADD_ORIGIN=(self.vs_scenario_ini_group()("TRACKER_ADD_ORIGIN").flag(True))
        self.L2_FLUSH=(self.vs_scenario_ini_group()("L2_FLUSH").flag())
        self.L1_FLUSH=(self.vs_scenario_ini_group()("L1_FLUSH").flag())
        self.vs_scenario_ini_group()("flush_victim").flag(False)
        self.DROP_UNSECURE=self.vs_scenario_ini_group()["DROP_UNSECURE"]

        #normal init
        m5env=self.INI["m5env"].__dict__()
        vs_m5env=self.INI.scenario_m5env_ini(scenario_name)
        disable_on_fly_report=not(self.vs_scenario_ini_group()("on_fly_report").flag(True))
        super().__init__("schedule",m5env,disable_on_fly_report=disable_on_fly_report)
        self.setupBp.set_m5env(vs_m5env)
        
        #configuring scan
        self.SCAN().score_value["none"]=complex(self.vs_scenario_ini_group()["SCORE_NONE"])
        self.SCAN().score_value["kep"]=complex(self.vs_scenario_ini_group()["SCORE_KEP"])
        self.SCAN().score_value["conflict"]=complex(self.vs_scenario_ini_group()["SCORE_CONFLICT"])
        self.SCAN().report_count["noise"]=self.vs_scenario_ini_group()("REPORT_NOISE_SETS").int()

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