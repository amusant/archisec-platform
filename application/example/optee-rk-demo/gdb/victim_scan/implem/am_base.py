#This file have to be imported inside gdb 
import gdb
from tools import *
from binary_inv import *
import my_commands
import datetime
from victim_scan.vs_lib import *
from raw_elf import RawElfInfo

from .base.base import ScriptHandlerBase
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
    def ATTACK_START(self):
        return "main"
    def ATTACK_END(self):
        return "output"
    def EXTRACTER_POS(self):
        return None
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

    def GET_EXTRACTER(self)->AM_AttackResExtracter:
        return None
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
        
    def disable_all_victim_bp(self):
        for p in self.kep_bp_list:
            p.remove()
    def check_counter_stop(self):
        return self.attack_handler.check_counter_stop()  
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
            self.OUTPUT_GDB())
        self.kep_bp_list=self.AM_KEP_Bp.init_KEP_list(self.point_list,self.victim_elfi,self)
        self.firstBP=self.AM_KEP_Bp.isolateStartBp(self.kep_bp_list)
        self.endBP=self.AM_KEP_Bp.isolateEndBp(self.kep_bp_list)
        self.firstBP.create()
        self.endBP.create()
        my_commands.SimpleCommand("deployExtractOnFly",lambda arg: self.attack_handler.deploy_extract_on_fly(arg)) 
        my_commands.SimpleCommand("AttackCounterStop",lambda arg: self.attack_handler.register_counter_stop(arg)) 
    def __init__(self,setup_spec,m5env):
        super().__init__(m5env)
        self.m5env()["disable_attack"]="false"
        self.setupBp=self.AM_SetupBreakpoint(setup_spec,self,self.m5env())
    def process_dectable_states(self,st):
        #removing [ and ]
        st=st[1:-1]
        #split while account for parentesis (not removed)
        s=re.split(r',\s*(?=[^)]*(?:\(|$))', st) 
        self.KD_states=s
    def configure_attack_victims(self):
        #Loading victims
        self.m5env()["attack_victims"]=self.attack_victims
    def extract_info_from_report(self,filepath):
        """
        fills : attack_victims and KD_states
        
        Args:
            filepath (str): report filepath
        """
        with open(filepath,"r") as f:
            for l in f.readlines():
                m=re.search("top_victims=(.+)",l)
                if m:
                    self.top_victims=re.sub("\'|\[|\]| ","",str(m.group(1))).split(',')
                    self.attack_victims=" ".join(self.top_victims)
                m=re.search("detectable_states=(.+)",l)
                if m:
                    self.process_dectable_states(str(m.group(1)))

    def extract_label_from_report(self,filepath):
        label_found=False
        with open(filepath,"r") as f:
            for l in f.readlines():
                if label_found:
                    label_file.write(l)
                m=re.match(r"^\*+LABEL CSV\*+",l)
                if m:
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
        return self.victim_th
    def get_attack_CNT(self):
        return self.attack_handler.getCNT()
    #************************************
    #Start
    #*************************************
    def global_start(self,kep,bp):
        #Linux thread
        self.victim_th=gdb.selected_thread().num-1
        self.init_vic_irq_breakpoint()
        PRINT("STARTING")
        gdb.execute("anotateMMU 1:0:on")
        gdb.execute("anotateMMU 1:1:on")
        with open(self.OUTPUT_GDB(), "w+") as f:
            f.write(f"{str(datetime.datetime.now())}\n")
        bp.trigger_kep()
        print("auto attack process")
        #creating all other BP
        for p in self.kep_bp_list:
            print(p.kep)
            p.create()
        if(not self.attack_handler.started):
            print("Attack has not started")
            return BP_STOP
        return BP_CONTINUE
    #************************************
    #end
    #*************************************
    def global_end(self,kep,bp):
        self.clock_end()
        self.disable_vic_irq_breakpoint()
        bp.trigger_kep()
        self.disable_all_victim_bp()
        #self.setupBp.attack_handler.goToFinish()
        return BP_CONTINUE
