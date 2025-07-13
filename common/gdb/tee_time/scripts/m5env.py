#This file have to be imported inside gdb 
import gdb
from gdb_tools.gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from gdb_tools.tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from .implem.am_base import AM_HandlerBase,ScriptHandlerBase
import os
from tee_time.tt_ini import TeeTimeIniFile

from tee_time.vs_lib import kep


from tee_time.vs_lib.ini_param import IniFile
from tee_time.tt_gem5 import TEETimeGem5Interface
from attack_helper.res_extract import AttackResExtracter

from common.raw_elf import RawElfInfo,RawElfBp,BP_CONTINUE


class M5envScriptHandler(TEETimeGem5Interface,ScriptHandlerBase):
    class AttackStartBP(RawElfBp):
        def __init__(self, handler,spec, elfi: RawElfInfo, **kwargs):
            self.handler=handler
            super().__init__(spec, elfi, **kwargs)
        def stop(self):
            self.handler.GO_SLOW()
            return BP_CONTINUE
    def setup(self):
        self.clock_start()
        self.attack_elfi=self.GET_ATTACK_ELFI()
        self.victim_elfi=self.GET_VICTIM_ELFI()
        self.res_extracter=self.GET_EXTRACTER()
        self.main_attack_bp=M5envScriptHandler.AttackStartBP(self,"main",self.attack_elfi)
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
            

        #normal init
        m5env=self.INI["m5env"].__dict__()
        m5env["disable_attack"]="false"
        super().__init__("schedule",m5env)
        self.INI.save("gdb.ini",True)
vbase=None
def main_f(reset_count):
    global vbase
    print("Running m5env:",reset_count)
    if (reset_count>0):
        vbase.clean()
        del vbase
    vbase=M5envScriptHandler()
if __name__ == "__main__":
    RESETABLE_GDB_GEM5(main_f)