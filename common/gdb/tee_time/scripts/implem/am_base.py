#This file have to be imported inside gdb 
import gdb
from common.binary_inv import *
import datetime
from tee_time.vs_lib import *
from common.raw_elf import RawElfInfo

from .base.base import ScriptHandlerBase,SimpleCommand
from .am_attack import AM_AttackHandlerBase
from .am_setupbp import AM_SetupBreakpointBase
from .am_kep import KEP_AttackMonitorBp
from .am_extract import AM_AttackResExtracter
class AM_HandlerBase(ScriptHandlerBase):
    class AM_SetupBreakpoint(AM_SetupBreakpointBase):
        pass
    class AM_AttackHandler(AM_AttackHandlerBase):
        pass
    class AM_KEP_Bp(KEP_AttackMonitorBp):
        pass
    def ADD_WORRY_PRIME(self):
        return False
    def ADD_REVERSE(self):
        return False
    def HAS_1KDS_NO_REVERSE(self):
        return False
    def WAIT_AT_ATTACK_END(self):
        return self.EXTRACTER_POS()==None
    def WAIT_AT_ATTACK_START(self):
        return False
    def ATTACK_START(self):
        return "main"
    def launching_from_attack_start(self):
        return False
    def ATTACK_END(self):
        return "output"
    def EXTRACTER_POS(self):
        return None
    def ON_THE_FLY_POS(self):
        return None
    def ON_THE_FLY_ACTIONS(self):
        return []
    def IRQ_POS_VICTIM(self):
        return "*0xfffffbfffdbf9c84","*0x30002104"
    def IRQ_POS_ATTACK(self):
        return "*0xfffffbfffdbf9c84","*0x30002104"
    def GET_CNT_CMD(self):
        return "monitor PMCCNTR:1,"+str(self.attack_thread()-4),
    def IRQ_DEBUG(self):
        #BP_CONTINUE=False
        return False
    def OUTPUT_GDB(self):
        return "output.gdb"
    def EXTRACT_RES_OUT(self):
        return "extract.res"
    def IS_TERMINATE_WITH_VICTIM(self):
        return False
    def GET_EXTRACTER(self)->AM_AttackResExtracter:
        return None
    def HIGH_PRECISION_SIMU_BEFORE_ROI(self):
        return True
    def write_to_outfile(self,l):
        if(self.OUTPUT_GDB()==None):
            print("Output for GDB not speificied")
            return
        #Writing to file: a line l (automatic line skip)
        with open(self.OUTPUT_GDB(),'a') as f:
            f.write(l+"\n")
    
    def setup(self):
        """
        m5env is applied when leaving
        """
        self.setup_am([])
        
    def remove_all_victim_bp(self):
        for p in self.kep_bp_list:
            p.remove()
    def check_counter_stop(self):
        return self.attack_handler.check_counter_stop()
    def log_victim_backtrace(self):
        if(not hasattr(self,"_bt_log_filename")):
            self._bt_log_filename="victim_bt.log"
            f=open(self._bt_log_filename,'w')
            f.close()
        thread=self.victim_thread()
        if thread is None:
            return
        self.victim_elfi.activate()
        pmc=self.attack_handler.getCNT()
        def log_bt():
            bt_ouptut=gdb.execute("bt 20",to_string=True)
            with open(self._bt_log_filename,'a') as f:
                f.write(f">>{pmc}:\n{bt_ouptut}\n")
        run_function_on_thread(thread,log_bt)
            
    def setup_am(self,kep_list):
        self.clock_start()
        self.attack_elfi=self.GET_ATTACK_ELFI()
        self.victim_elfi=self.GET_VICTIM_ELFI()
        self.point_list=kep_list
        self.attack_handler=self.AM_AttackHandler(
            self,
            self.ATTACK_START(),
            self.ATTACK_END(),
            self.EXTRACTER_POS(),
            self.ON_THE_FLY_POS())
        self.kep_bp_list=self.AM_KEP_Bp.init_KEP_list(self.point_list,self.victim_elfi,self)
        self.firstBP=self.AM_KEP_Bp.isolateStartBp(self.kep_bp_list)
        self.endBP=self.AM_KEP_Bp.isolateEndBp(self.kep_bp_list)
        self.firstBP.create()
        self.endBP.create()
        with open(self.OUTPUT_GDB(), "w+") as f:
            f.write(f"setup:{str(datetime.datetime.now())}\n")
        SimpleCommand("deployExtractOnFly",lambda arg: self.attack_handler.deploy_extract_on_fly(arg)) 
        SimpleCommand("AttackCounterStop",lambda arg: self.attack_handler.register_counter_stop(arg)) 
    def __init__(self,setup_spec,_m5env):
        super().__init__()
        #self.m5env()["disable_attack"]="false"
        self.setupBp=self.AM_SetupBreakpoint(setup_spec,self,_m5env)
        self.kep_bp_list=[]
        self.vic_irq_breakpoint=[]
        self.atk_irq_breakpoint=[]
            
    def clean(self):
        super().clean()
        if hasattr(self,"attack_handler"):
            self.attack_handler.remove_handler_bps()
        self.remove_all_victim_bp()
        self.disable_vic_irq_breakpoint()
    def configure_attack_victims(self):
        #Loading victims
        self.setupBp.m5env()["attack_victims"]=self.attack_victims
    def extract_info_from_report(self,filepath):
        """
        fills : attack_victims and KD_states
        
        Args:
            filepath (str): report filepath
        """
        self.kds_config=DynamicVScan.extract_kds_from_report(filepath)
        self.KD_states=[]
        self.attack_addr=[]
        self.victim_codes=[]
        if len(self.kds_config)==0:
            PRINT("NO KDS CONFIG FOUND FOR ATTACK")
        for id in self.kds_config:
            config=self.kds_config[id]
            kdses=config.kds#list of kds
            self.KD_states+=kdses
            self.attack_addr.append(config.addr)
            code=config.addr
            if self.HAS_1KDS_NO_REVERSE():
                if ","in kdses:
                    code+="p"
            if self.ADD_REVERSE():
                code+="r"
            if self.ADD_WORRY_PRIME():
                if not "p" in code:
                    code+="p"
            self.victim_codes.append(code)
        self.attack_victims=" ".join(self.victim_codes)
    def extract_label_from_report(self,filepath):
        label_found=False
        with open(filepath,"r") as f:
            for l in f.readlines():
                if label_found:
                    label_file.write(l)
                m=re.match(r"^\*+LABEL CSV\*+",l)
                if m:
                    self._tmp_label_file=self.LABEL_CSV_FILE()+".tmp"
                    label_file=open(str(self.LABEL_CSV_FILE()),"w+")
                    label_file.write("#AUTO RESTORED FILE\n")
                    label_found=True
    #IRQ_breakpoint
    def init_vic_irq_breakpoint(self):
        irq_bps=[]
        for pos in self.IRQ_POS_VICTIM():
            bp=self.AM_AttackHandler.IRQ_BP(
                self.attack_handler,pos,self.victim_thread()+1)
            irq_bps.append(bp)
        self.vic_irq_breakpoint=irq_bps
    def init_atk_irq_breakpoint(self):
        irq_bps=[]
        for pos in self.IRQ_POS_ATTACK():
            bp=self.AM_AttackHandler.IRQ_BP(
                self.attack_handler,pos,self.attack_thread()+1)
            irq_bps.append(bp)
        self.atk_irq_breakpoint=irq_bps
    def disable_vic_irq_breakpoint(self):
        for bp in self.vic_irq_breakpoint:
            bp.enabled=False
    def disable_atk_irq_breakpoint(self):
        for bp in self.atk_irq_breakpoint:
            bp.enabled=False
    #Threads
    def attack_thread(self):
        #return Linux thread number
        return self.attack_handler.thread()
    def victim_thread(self):
        #return Linux thread number
        if not hasattr(self,"victim_th"):
            return None
        return self.victim_th
    def get_attack_CNT(self):
        return self.attack_handler.getCNT()
    #************************************
    #Start
    #*************************************
    def global_start(self,kep,bp):
        if not self.HIGH_PRECISION_SIMU_BEFORE_ROI():
            self.GO_SLOW()
        #Linux thread
        self.victim_th=gdb.selected_thread().num-1
        self.init_vic_irq_breakpoint()
        PRINT("STARTING")
        with open(self.OUTPUT_GDB(), "a+") as f:
            f.write(f"{str(datetime.datetime.now())}\n")
        bp.trigger_kep()
        print("auto attack process")
        #creating all other BP
        for p in self.kep_bp_list:
            print(p.kep)
            p.create()
        if(not self.attack_handler.started):
            print("Attack has not started")
            self.SCENARIO_END()
            return BP_STOP
        return BP_CONTINUE
    #************************************
    #end
    #*************************************
    def global_end(self,kep,bp):
        self.clock_end()
        self.disable_vic_irq_breakpoint()
        bp.trigger_kep()
        self.remove_all_victim_bp()
        if self.IS_TERMINATE_WITH_VICTIM():
            self.SCENARIO_END()
            return BP_STOP
        else:
            #self.setupBp.attack_handler.goToFinish()
            return BP_CONTINUE
