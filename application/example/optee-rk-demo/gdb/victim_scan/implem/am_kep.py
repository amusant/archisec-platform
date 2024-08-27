
import gdb
from tools import*
from random_bp import StepBp
from binary_inv import *
import datetime
from auto_elf import *
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
from victim_scan.vs_lib import *
from victim_scan.vs_lib.dump_helper.cache import CacheDumpHelper
from .base.kep import KEP_ScriptBp
from .base.base import ScriptHandlerBase
class KEP_AttackMonitorBp(KEP_ScriptBp):
    def __init__ (self,kep:KEP,elfi,handler:ScriptHandlerBase):
        self.handler=handler
        self._output_file=self.handler.OUTPUT_GDB()
        super().__init__(kep,elfi,handler)

    def id_str(self):
        pmc=self.handler.get_attack_CNT()
        id_str=self.kep.trigger_msg(pmc)
        return id_str
    def write_to_file(self,l):
        #Writing to file: a line l (automatic line skip)
        self.handler.write_to_outfile(l)
    def trigger_kep(self):
        id_str=self.id_str()
        clear_line="\033[K"
        print(clear_line+id_str,end="\n")
        self.write_to_file(id_str)
        for v in self._additional_ctx:
            try:
                value=gdb.parse_and_eval(v)
                self.write_to_file(f"\t-{v}={str(value)}")
            except:
                pass
    def info_stop(self):
        self.changeBin()
        value=str(gdb.parse_and_eval(self.name()))
        l=f"?:{self.name()}:{value}"
        print(l)
        self.write_to_file(l)
        return BP_CONTINUE
    def message_stop(self):
        self.changeBin()
        id_str=self.id_str()
        clear_line="\033[K"
        print(clear_line+id_str,end="\n")
        self.write_to_file(id_str)
        return  self.handler.check_counter_stop()  
    def delay_stop(self):
        pass
    def bp_stop(self):
        self.changeBin()
        tic=self.getTick()
        if hasattr(self,'last_tick'):
            diff=(tic-self.last_tick)
            if self.getLength()>0:
                if diff <self.getLength():
                    return BP_CONTINUE
        self.trigger_kep()
        #if self._label.isZone():
        #    self._label.triggerZone()
        self.last_tick=tic
        return self.handler.check_counter_stop()
        
    
   
   

