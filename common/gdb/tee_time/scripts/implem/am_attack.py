
#This file have to be imported inside gdb 
import gdb
import common.gdb_mem  as gdb_mem
from common.random_bp import StepBp
from common.binary_inv import *
import sys
from tee_time.vs_lib import *
import re
from common.raw_elf import RawElfInfo
import ast
from .base.base import ScriptHandlerBase,SimpleCommand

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
    def __init__(self,global_handler:ScriptHandlerBase,start_pos,end_pos,extracter_pos=None,on_the_fly_pos=None):
        self.global_handler=global_handler
        self.res_extracter=global_handler.GET_EXTRACTER()
        self.finished=False
        self.started=False
        self._thread=None
        self._counter_stop=[]
        elfi=self.global_handler.GET_ATTACK_ELFI()
        super().__init__(elfi,start_pos,end_pos)
        if extracter_pos is not None:
            self.extracter=extracter_pos
        if on_the_fly_pos is not None:
            self.on_the_fly=on_the_fly_pos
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
    def check_counter_stop(self,pmc=None):
        if pmc is None:
            pmc=self.getCNT()
        for cnt_stp in self._counter_stop:
            if pmc>=cnt_stp:
                print(f"USER COUNTER STOP TRIGGERED:{cnt_stp}")
                self._counter_stop.remove(cnt_stp)
                self.global_handler.SCENARIO_END()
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
        if self.global_handler.HIGH_PRECISION_SIMU_BEFORE_ROI():
            self.global_handler.GO_SLOW()
        SimpleCommand("getAttackCNT",lambda arg: self.getCNT()) 
        if not self.global_handler.launching_from_attack_start():
            if self.global_handler.CPT_AT_ATTACK_START():
                self.global_handler.take_checkpoint("attack_start")
        if self.global_handler.WAIT_AT_ATTACK_START():
            return BP_STOP
        else:
            return BP_CONTINUE
    def end_stop(self):
        PRINT("ATTACK FINISHED")
        self.global_handler.remove_all_victim_bp()
        self.global_handler.disable_atk_irq_breakpoint()
        self.end_bp.enabled=False
        self.finished=True
        if self.global_handler.GO_FAST_ENABLED():
            self.global_handler.GO_FAST()
        if self.global_handler.WAIT_AT_ATTACK_END():
            self.global_handler.SCENARIO_END()
            return BP_STOP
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
    def deploy_extract_all_now(self,args):
        pass
   
    def on_the_fly_stop(self):
        bp_stop=False
        curr_e=self.res_extracter.curr_entry()
        curr_i=curr_e["i"]
        cnt=None
        #print("curre:",list(curr_e.keys()))
        if "start" in curr_e:
            cnt=curr_e["start"]
        else:
            cnt=self.getCNT()
        print("extracter on flight:",cnt,f"i:{curr_i}")
        actions=self.global_handler.ON_THE_FLY_ACTIONS()
        #regex actions:
        for a in actions:
            m=re.match(r"^exit_at_(\d+)",a)
            if m:
                if curr_i>=int(m.group(1)):
                   return self.on_fly_exit(curr_i)
                continue
            if a=="log_bt":
                self.global_handler.log_victim_backtrace()
                continue
            if a=="extract":
                self.res_extracter.extract_on_fly()
                continue
            print("UNKOWN on the fly action:",a)
        bp_stop|=self.check_counter_stop(cnt)
        return  bp_stop #true => stop
    def on_fly_exit(self,curr_i):
        self.res_extracter.extracter_from_on_fly_stop()
        if self.global_handler.GEM5_EXIT_ENABLED():
            self.global_handler.GEM5_EXIT()
        else:
            self.global_handler.SCENARIO_END()
        return BP_STOP
    def extracter_stop(self):
        self.elfi.activate()
        if self.finished:
            output=self.res_extracter.extracter_from_output_message(
                self.extracter_bp)
            if self.global_handler.GEM5_EXIT_ENABLED():
                self.global_handler.GEM5_EXIT()
                return BP_STOP
            else:
                return output
        else:
            return self.res_extracter.extract_on_fly()