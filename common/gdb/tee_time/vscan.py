#This file have to be imported inside gdb 
import gdb
from gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from tee_time.implem.vscan_base import VictimScanHandlerBase
import os
from tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from tee_time.tt_ini import TeeTimeIniFile
import my_commands

from tee_time.vs_lib import kep







class VictimScanBase(VictimScanHandlerBase):
    TRACKER_MODE="n_hit"
    L2_FLUSH=True
    L1_FLUSH=True
    TRACKER_ADD_ORIGIN=True
    DROP_UNSECURE=True
    ATTACK_THREAD=0
    VICTIM_THREAD=1
    #GENERAL CALLS for simulator 
    def RUN_OUT_DIR(self):
        return GET_M5OUT_DIR()
    def GET_CONNECT_TIME(self):
       return GET_CONNECT_TIME()
    def SCHEDULE_STEP_CALL(self,thread,inst_count,reason):
        return gdb.execute(f"monitor step:{thread},{inst_count},{reason}")
    def GET_GDB_REASON_CALL(self):
        out=""
        for i in range(3):
            out=gdb.execute("monitor getGdbReason",to_string=True)
            if out!="":
                return out
            return out
        return out
    def GET_SIMULATOR_TICK_CALL(self):
        gdb.execute("",to_string=True)
        for i in range(3):
            try:
                return int(gdb.execute("monitor tick",to_string=True))
            except:
                raise Exception("gem5 tick error")
        return 0
    def IS_SYSTEMCALL(self):
        return is_systemcall()
    def IS_FULLSYSTEM(self):
        return is_fullsystem()
    def M5_SET_ENV(self,k,var):
        return m5setenv(k,var)
    def LABEL_CSV(self):
        return self.INI["general"]["label"]
    def VS_REPORT_FILE(self):
        return "report.txt"
    def VS_LOG_FILE(self):
        return "victim_scan.log"
    def ASSOC(self):
        if not hasattr(self,"__assoc"):
            self.__asoc=int(gdb.execute(f"monitor exec:print(str({self.L2_SIMOBJECT()}.assoc))",to_string=True))
        return self.__asoc
    #General settings.
    def GO_FAST_ENABLED(self):
        return self.INI["general"]("FAST").flag(True)
    def GO_FAST(self):
        goFast()
    def GO_SLOW(self):
        goSlow()
        gdb.execute(f"anotateMMU {self.CLUSTER_TARGET()}:{self.THREAD_TO_CPU(self.ATTACK_THREAD)}:on")
        gdb.execute(f"anotateMMU {self.CLUSTER_TARGET()}:{self.THREAD_TO_CPU(self.VICTIM_THREAD)}:on")
    def GEM5_EXIT_ENABLED(self):
        return self.INI["general"]("M5_EXIT").flag(False)
    def GEM5_EXIT(self):
        gdb.execute("monitor exit:0")
    def ATTACK_OUTPUT(self):
        return "system.platform.uart2.terminal"
    def CLUSTER_TARGET(self):
        return "1"
    def CACHE_TARGET(self):
        return "l2"
    def THREAD_TO_CPU(self,thread):
        return thread-4
    def FLUSH_VICTIM(self):
        return self.INI["victim_scan"]("flush_victim").flag(False)
    #Cache FLUSH CMD
    def FLUSH_L2_CMDS(self):
        return [f"monitor exec:{self.L2_SIMOBJECT()}.memEvict()"]

    def FLUSH_L1_CMDS(self):
        if self.FLUSH_VICTIM():
            return [
            f"monitor exec:{self.L1_SIMOBJECT(self.THREAD_TO_CPU(self.ATTACK_THREAD),'dcache')}.memEvict()",
            f"monitor exec:{self.L1_SIMOBJECT(self.THREAD_TO_CPU(self.ATTACK_THREAD),'icache')}.memEvict()",
            f"monitor exec:{self.L1_SIMOBJECT(self.THREAD_TO_CPU(self.VICTIM_THREAD),'dcache')}.memEvict()",
            f"monitor exec:{self.L1_SIMOBJECT(self.THREAD_TO_CPU(self.VICTIM_THREAD),'icache')}.memEvict()",
            ]
        else:
            return [
            f"monitor exec:{self.L1_SIMOBJECT(self.THREAD_TO_CPU(self.ATTACK_THREAD),'dcache')}.memEvict()",
            f"monitor exec:{self.L1_SIMOBJECT(self.THREAD_TO_CPU(self.ATTACK_THREAD),'icache')}.memEvict()",
            ]
    #Command for VSCAN
    def DUMP_TARGET(self):
        return f"{self.CACHE_TARGET()},{self.DUMP_TARGET()}"
    def DUMP_CACHE_CMD(self):
        return f"monitor dumpCacheRaw:{self.CLUSTER_TARGET()},{self.CACHE_TARGET()}"
    def FIN_TRACK_CMD(self):
       return f"monitor exec:print(system.cpu_cluster[{self.CLUSTER_TARGET()}].{self.CACHE_TARGET()}.tags.finishTracking())"
    def TRACK_CMD(self):
        return f"monitor exec:system.cpu_cluster[{self.CLUSTER_TARGET()}].{self.CACHE_TARGET()}.tags.startTracking()"
    

    
    def _GET_VICTIM_ELFI(self):
        _elf_file=self.INI["general"]["VICTIM_ELF"]
        _elf_file_system_name=self.INI["general"]["VICTIM_FS_NAME"]
        _elf_type=self.INI["general"]["VICTIM_TYPE"]
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)
    def setup(self):
        kep_list=kep.gen_label_list(self.LABEL_CSV_FILE())
        super().setup_vs(kep_list)

    def __init__(self):

        
        gdb.execute("set pagination off")
        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.INI=TeeTimeIniFile("gdb.ini")
        self.INI.add_completing_prop("general","label","label.csv","path is relative to m5out subfolders",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_ELF",'',"victim binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_TYPE","ta","victim type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        #m5env (forcing props)
        self.INI.add_completing_prop("m5env","disable_attack",None,"disabling attack?[true/false]")

        self.INI.add_completing_prop("m5env","attack_args","","attack args")
        
        #victim_scan
        self.INI.add_completing_prop("victim_scan","NONE_RAND_MIN",'80000',"rand max [int]",
              check_lambda=lambda x: x.isnumeric(),translate_lambda=lambda x:x)                  
        self.INI.add_completing_prop("victim_scan","NONE_RAND_MAX",'800000',"rand min [int]",
               check_lambda=lambda x: x.isnumeric()and int(x)>=int(self.INI["victim_scan"]["NONE_RAND_MIN"]),translate_lambda=lambda x:x)    




        self.INI.complete("general","label")


        self.INI.complete("victim_scan","NONE_RAND_MIN")
        self.INI.complete("victim_scan","NONE_RAND_MAX")
        print("RandomBP:",self.INI["victim_scan"]["NONE_RAND_MIN"],self.INI["victim_scan"]["NONE_RAND_MAX"])

        #monitor("fast")

        #Configuring
        self.TRACKER_MODE=self.INI["victim_scan"]["TRACKER_MODE"]
        self.TRACKER_ADD_ORIGIN=(self.INI["victim_scan"]("TRACKER_ADD_ORIGIN").flag(True))
        self.L2_FLUSH=(self.INI["victim_scan"]("L2_FLUSH").flag())
        self.L1_FLUSH=(self.INI["victim_scan"]("L1_FLUSH").flag())
        self.INI["victim_scan"]("flush_victim").flag(False)
        self.DROP_UNSECURE=self.INI["victim_scan"]["DROP_UNSECURE"]

        #normal init
        m5env=self.INI["m5env"].__dict__()
        vs_m5env=self.INI["victim_scan.m5env"].__dict__()
        disable_on_fly_report=not(self.INI["victim_scan"]("on_fly_report").flag(True))
        super().__init__("schedule",m5env,disable_on_fly_report=disable_on_fly_report)
        self.setupBp.set_m5env(vs_m5env)
        
        #configuring scan
        self.SCAN().score_value["none"]=complex(self.INI["victim_scan"]["SCORE_NONE"])
        self.SCAN().score_value["kep"]=complex(self.INI["victim_scan"]["SCORE_KEP"])
        self.SCAN().score_value["conflict"]=complex(self.INI["victim_scan"]["SCORE_CONFLICT"])
        self.SCAN().report_count["noise"]=self.INI["victim_scan"]("REPORT_NOISE_SETS").int()

        self.INI.save("gdb.ini",True)
        
vbase=None
def main_f(reset_count):
    global vbase
    print("Running vscan:",reset_count)
    if (reset_count>0):
        vbase.clean()
        del vbase
    vbase=VictimScanBase()
if __name__ == "__main__":
    RESETABLE_GDB_GEM5(main_f)