#This file have to be imported inside gdb 

from tools import*
import gdb_mem 
from random_bp import StepBp
from binary_inv import *

from auto_elf import *
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
from victim_scan.vs_lib import *

from victim_scan.vs_lib.dump_helper.cache import CacheDumpHelper
from .base import ScriptHandlerBase
class KEP_ScriptBp(KEP_BaseBp):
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


        #************************************
        #Start
        #*************************************
        def global_start(self):
            self.changeBin()
            return self.handler.global_start(self.kep,self)
        
            
        #************************************
        #end
        #*************************************
        def global_end(self):
            self.changeBin()
            return self.handler.global_end(self.kep,self)