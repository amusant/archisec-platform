#This file have to be imported inside gdb 
import gdb
from gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from tee_time.implem.am_base import AM_HandlerBase
import os
from tee_time.tt_ini import TeeTimeIniFile

from tee_time.vs_lib import kep


from tee_time.vs_lib.ini_param import IniFile
from attack_helper.res_extract import AttackResExtracter




class AttackMonitorBase(AM_HandlerBase):
    #GENERAL CALLS
    def SCHEDULE_STEP_CALL(self,thread,inst_count,reason):
        return gdb.execute(f"monitor step:{thread},{inst_count},{reason}")
    def GET_GDB_REASON_CALL(self):
        return gdb.execute("monitor getGdbReason",to_string=True)
    def GET_SIMULATOR_TICK_CALL(self):
        return int(gdb.execute("monitor tick",to_string=True))
    def THREAD_TO_CPU(self,thread):
        return thread-4
    def LABEL_CSV_FILE(self):
        if hasattr(self,"_tmp_label_file"):
            return self._tmp_label_file
        return self.INI["general"]["label"]
    def GEM5_EXIT(self):
        return self.INI["general"]("M5_EXIT").flag(False)
    def VS_REPORT_FILE(self):
        return "report.txt"
    def WAIT_AT_ATTACK_END(self):
        return self.INI["attack_monitor"]("WAIT_AT_ATTACK_END").flag(True)
    def WAIT_AT_ATTACK_START(self):
        return self.INI["attack_monitor"]("WAIT_AT_ATTACK_START").flag(False)
    def HIGH_PRECISION_SIMU_BEFORE_ROI(self):
        return self.INI["attack_monitor"]("HIGH_PRECISION_SIMU_BEFORE_ROI").flag(True)
    def ATTACK_START(self):
        return self.INI["attack_monitor"]["attack_start"]
    def ATTACK_END(self):
        return self.INI["attack_monitor"]["attack_end"]
    def EXTRACTER_POS(self):
        return self.INI["attack_monitor"]["extract"]
    def ON_THE_FLY_POS(self):
        return self.INI["attack_monitor"]["attack_on_the_fly"]
    def ON_THE_FLY_ACTIONS(self):
        value=self.INI["attack_monitor"]["attack_on_the_fly"]
        if value=="":
            return []
        return value.split(",")
    def IRQ_POS_VICTIM(self):
        if not "," in self.INI["attack_monitor"]["IRQ_HANDLER_ADDRESSES"]:
            return []
        return ["*"+a for a in self.INI["attack_monitor"]["IRQ_HANDLER_ADDRESSES"].split(",")]
    def IRQ_POS_ATTACK(self):
        if not "," in self.INI["attack_monitor"]["IRQ_HANDLER_ADDRESSES"]:
            return []
        return ["*"+a for a in self.INI["attack_monitor"]["IRQ_HANDLER_ADDRESSES"].split(",")]
    def GET_CNT_CMD(self):
        return "monitor PMCCNTR:1,"+str(self.attack_thread()-4)
    def IRQ_DEBUG(self):
        return self.INI["attack_monitor"]("IRQ_DEBUG").flag(False)
    def ADD_WORRY_PRIME(self):
        return self.INI["attack_monitor"]("ADD_WORRY_PRIME").flag(True)
    def ADD_REVERSE(self):
        return  self.INI["attack_monitor"]("ADD_REVERSE").flag(True)
    def HAS_1KDS_NO_REVERSE(self):
        return self.INI["attack_monitor"]("1KDS_NO_REVERSE").flag(False)
    def IS_SYSTEMCALL(self):
        return is_systemcall()
    def IS_FULLSYSTEM(self):
        return is_fullsystem()
    def M5_SET_ENV(self,k,var):
        return m5setenv(k,var)
    def GO_FAST_ENABLED(self):
        return self.INI["general"]("FAST").flag(True)
    def GO_FAST(self):
        goFast()
    def GO_SLOW(self):
        goSlow()
        gdb.execute(f"anotateMMU {self.CLUSTER_TARGET()}:{1}:on")
        gdb.execute(f"anotateMMU {self.CLUSTER_TARGET()}:{0}:on")
    def OUTPUT_GDB(self):
        return "output.gdb"
    def EXTRACT_RES_OUT(self):
        return "extract.res"
    def CLUSTER_TARGET(self):
        return "1"
    def GET_EXTRACTER(self):
        return AttackResExtracter(self.EXTRACT_RES_OUT(),[conf.config_id for conf in self.kds_config.values()])
    def _GET_VICTIM_ELFI(self):
        _elf_file=self.INI["general"]["VICTIM_ELF"]
        _elf_file_system_name=self.INI["general"]["VICTIM_FS_NAME"]
        _elf_type=self.INI["general"]["VICTIM_TYPE"]
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)
    def _GET_ATTACK_ELFI(self):
        _elf_file=self.INI["general"]["ATTACK_ELF"]
        _elf_file_system_name=self.INI["general"]["ATTACK_FS_NAME"]
        _elf_type=self.INI["general"]["ATTACK_TYPE"]
        _elf_offset=self.INI["general"]("ATTACK_ELF_OFFSET").hex()
        _elf_thread=self.INI["general"]("attack_thread").int()+1
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name,_elf_offset,_elf_thread)
    def setup(self):
        kep_list=kep.gen_label_list(self.LABEL_CSV_FILE())
        super().setup_am(kep_list)
        return #M5env applied here

    def __init__(self):
        gdb.execute("set pagination off")
        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.INI=TeeTimeIniFile("gdb.ini")
        #fix INI
        #if self.INI["attack_monitor"]!=None and self.INI["attack"]!=None:
        #    for p in self.INI["attack"].keys():
        #         self.INI["attack_monitor"][p]=self.INI["attack"][p]
        #    self.INI.remove_group("attack")
            
        
        self.INI.add_completing_prop("attack_monitor","label","label.csv","path is relative to m5out subfolders",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("attack_monitor","VICTIM_ELF",'',"victim binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("attack_monitor","VICTIM_TYPE","ta","victim type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        self.INI.add_completing_prop("attack_monitor","ATTACK_ELF",'',"attacl binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("attack_monitor","ATTACK_TYPE","ta","attack elf type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        self.INI.add_completing_prop("attack_monitor","ATTACK_ELF_OFFSET","ta","attack elf offset",
                                )
        self.INI.add_completing_prop("attack_monitor","thread","ta","attack current thread",
                                )

        #normal init
        m5env=self.INI["m5env"].__dict__()
        attack_monitor_m5env=self.INI["attack_monitor.m5env"].__dict__()
        super().__init__("schedule",m5env)
        self.setupBp.set_m5env(attack_monitor_m5env)
        #configuring scan
        if self.INI["attack_monitor"]("AUTO_LABELS").flag():
            self.extract_label_from_report(self.VS_REPORT_FILE())
        if self.INI["attack_monitor"]("AUTO_VICTIMS").flag():
            self.extract_info_from_report(self.VS_REPORT_FILE())
            self.configure_attack_victims()
        else:
            #m5env attack_victims value is alreadt good
            #we just need to import detectable states
            #from INI
            self.KD_states=self.INI["attack_monitor"]["DETECTABLE_STATES"].split(" ")
        self.INI.save("gdb.ini",True)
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