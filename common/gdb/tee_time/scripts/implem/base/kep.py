#This file have to be imported inside gdb 

import common.gdb_mem  as gdb_mem
from common.random_bp import StepBp
from common.binary_inv import *

from gdb_tools.auto_elf import *
from tee_time.vs_lib import *

from .base import ScriptHandlerBase

class KEP_ScriptBp(KEP_BaseBp):
        def SCHEDULE_STEP_CALL(self,thread,inst_count,reason):
            return self.handler.SCHEDULE_STEP_CALL(thread,inst_count,reason)
        def GET_GDB_REASON_CALL(self):
            return self.handler.GET_GDB_REASON_CALL()
        def GET_SIMULATOR_TICK_CALL(self):
            return self.handler.GET_SIMULATOR_TICK_CALL()
        _SegmentControl={}
        kep_bp_list=[]
        def __init__ (self,kep:KEP,elfi,handler:ScriptHandlerBase,*args,**kwargs):
            self.handler=handler
            super().__init__(kep,elfi)


            #for z in KEP.zoneList():
            #    #zone don't conflict with other label
            #    scan.add_kep_state_list(self.name(),state_list,ignore_conflict=True)
        #


        def delay_stop(self):
            self.changeBin()
            return BP_CONTINUE
            pass
        def scope_stop(self):
            self.changeBin()
            return BP_CONTINUE
        def bp_stop(self):
            self.changeBin()
            return BP_CONTINUE
        def step_stop(self):
            self.changeBin()
            return BP_CONTINUE

        #************************************
        #Start
        #*************************************
        def global_start(self):
            self.changeBin()
            if not  self.handler._global_started:
                self.handler._global_started=True
                return self.handler.global_start(self.kep,self)
        
            
        #************************************
        #end
        #*************************************
        def global_end(self):
            self.changeBin()
            if self.handler._global_started:
                self._global_started=False
                return self.handler.global_end(self.kep,self)
            else:
                return BP_CONTINUE