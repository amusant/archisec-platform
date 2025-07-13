#This file have to be imported inside gdb 
import gdb
from gdb_tools.gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from gdb_tools.tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from .implem.am_base import AM_HandlerBase
import os
from tee_time.tt_ini import TeeTimeIniFile

from tee_time.vs_lib import kep,run_function_on_thread


from tee_time.vs_lib.ini_param import IniFile
from tee_time.tt_gem5 import TTGem5_ScriptHandler,TEETimeGem5Interface
from attack_helper.res_extract import AttackResExtracter




class AttackMonitorBase(TTGem5_ScriptHandler,AM_HandlerBase,):
    def setup(self):
        kep_list=kep.gen_label_list(self.LABEL_CSV_FILE())
        super().setup_am(kep_list)
        return #M5env applied here
    def scenario_end(self):
        pass #user defined scenario end
    def GO_FAST_ENABLED(self):
        if self.launching_from_attack_start():
            return False
        return super().GO_FAST_ENABLED()
    def __init__(self,scenario_name="attack_monitor",tt_gem5_intf=TEETimeGem5Interface()):
        gdb.execute("set pagination off")
        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.setup_tt_interface(tt_gem5_intf)
        self._am_scenario_name=scenario_name
        #fix INI
        #if self.am_scenario_ini_group()!=None and self.INI["attack"]!=None:
        #    for p in self.INI["attack"].keys():
        #         self.am_scenario_ini_group()[p]=self.INI["attack"][p]
        #    self.INI.remove_group("attack")
        
        #normal init
        m5env=self.INI["m5env"].__dict__()
        attack_monitor_m5env=self.INI.scenario_m5env_ini(scenario_name)
        super().__init__("schedule",m5env)
        self.setupBp.set_m5env(attack_monitor_m5env)
        #configuring scan
        if self.am_scenario_ini_group()("AUTO_LABELS").flag():
            self.extract_label_from_report(self.VS_REPORT_FILE())
        if self.am_scenario_ini_group()("AUTO_VICTIMS").flag():
            self.extract_info_from_report(self.VS_REPORT_FILE())
            self.configure_attack_victims()
        else:
            #m5env attack_victims value is alreadt good
            #we just need to import detectable states
            #from INI
            self.KD_states=self.am_scenario_ini_group()["DETECTABLE_STATES"].split(" ")
        self.INI.save("gdb.ini",True)
        if self.launching_from_attack_start():
            self.setupBp.stop()
            run_function_on_thread(self.GET_ATTACK_ELFI().thread()-1,self.attack_handler.start_stop)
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