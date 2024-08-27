
#This file have to be imported inside gdb 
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
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
from victim_scan.vs_lib import *
from raw_elf import RawElfInfo
import os
import shutil
import re
import ast

import time
from attack_helper.res_extract import AttackResExtracter

class AM_AttackHandlerBase(AttackHandler):
    class IRQ_BP(gdb.Breakpoint):
        def __init__(self,handler,pos,thread):
            self.handler=handler
            self.global_handler=handler.global_handler
            super().__init__(pos)
            self.thread=thread
        def stop(self):
            pmc=self.handler.getCNT()
            id_str=f"#{pmc}:IRQ{self.thread}"
            print(id_str)
            self.global_handler.write_to_outfile(id_str)
            return self.global_handler.IRQ_DEBUG()
    def thread(self):
        return self._thread
    def __init__(self,global_handler,start_pos,end_pos,extracter_pos,output_gdb):
        self.global_handler=global_handler
        self.res_extracter=global_handler.GET_EXTRACTER()
        self.finished=False
        self.started=False
        self._thread=None
        self._counter_stop=[]
        elfi=self.global_handler.GET_ATTACK_ELFI()
        super().__init__(elfi,start_pos,end_pos)
        if extracter_pos:
            self.extracter=extracter_pos
        self.create_handler_bps()
    #COUNTER STOP FUNCTIONS
    #stop execution when counter (CNT) reach specific values
    def register_counter_stop(self,args):
        try:
            cnt=ast.literal_eval(args)
            if cnt>0:
                self._counter_stop.append(cnt)
        except:
            pass
    def check_counter_stop(self):
        pmc=self.getCNT()
        for cnt_stp in self._counter_stop:
            if pmc>=cnt_stp:
                print(f"USER COUNTER STOP TRIGGERED:{cnt_stp}")
                self._counter_stop.remove(cnt_stp)
                return BP_STOP
        #nothing found
        return BP_CONTINUE
    def _getCNT_CALL(self):
        return gdb.execute(self.global_handler.GET_CNT_CMD(),to_string=True)
    def start_stop(self):
        self.elfi.activate()
        #attack linux thread
        self._thread=gdb.selected_thread().num-1
        frame= gdb.selected_frame()
        print("attack thread:",self.thread())
        self.started=True
        self.start_bp.enabled=False
        self.global_handler.init_atk_irq_breakpoint()
        self.create_extracter()
        #self.dynextract=DynamicExtractBP("timings.log",self.elfi)
        goSlow()

        return BP_CONTINUE
    def end_stop(self):
        PRINT("ATTACK FINISHED")
        self.global_handler.disable_all_victim_bp()
        self.global_handler.disable_atk_irq_breakpoint()
        self.end_bp.enabled=False
        self.finished=True
        goFast()
        return BP_CONTINUE
    def getCNT(self):
        if self.thread()!=None:
            out=None
            pmc=None
            for i in range(3):
                try:
                    pmc=self._getCNT_CALL()
                    out=int(pmc)
                    return out
                except:
                    print("cnt error:",pmc)
                    traceback.print_exc(file=sys.stdout)
        return 0

    def deploy_extract_on_fly(self,args):
        pass
    def extracter_stop(self):
        self.elfi.activate()
        if self.finished:
            return self.res_extracter.extracter_from_output_message(
                self.extracter_bp,self.global_handler.M5_EXIT())
        else:
            return self.res_extracter.extract_on_fly()
        
        return BP_CONTINUE