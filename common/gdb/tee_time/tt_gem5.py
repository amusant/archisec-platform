import gdb
from tee_time.tt_ini import TeeTimeIniFile
from gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5
from tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from attack_helper.res_extract import AttackResExtracter
from tee_time.implem.base.base import ScriptHandlerBase
import re
class TEETimeGem5Interface (ScriptHandlerBase):
    #allow specific scenario settings
    _vs_scenario_name="vctim_scan"
    _am_scenario_name="attack_monitor"
    def am_scenario_ini_group(self):
        return self.INI[self._am_scenario_name]
    def vs_scenario_ini_group(self):
        return self.INI[self._vs_scenario_name]
    #Integrate configuration acquisition from INI and gem5 access
    TRACKER_MODE="n_hit"
    L2_FLUSH=True
    L1_FLUSH=True
    TRACKER_ADD_ORIGIN=True
    DROP_UNSECURE=True
    ATTACK_THREAD=0
    VICTIM_THREAD=1
    def openINI(self):
        self.INI=TeeTimeIniFile("gdb.ini")
    def RUN_OUT_DIR(self):
        return GET_M5OUT_DIR()
    def GET_CONNECT_TIME(self):
       return GET_CONNECT_TIME()
    def SCHEDULE_STEP_CALL(self,thread,inst_count,reason):
        return gdb.execute(f"monitor step:{thread},{inst_count},{reason}")
    def GET_GDB_REASON_CALL(self):
        return gdb.execute("monitor getGdbReason",to_string=True)
    def GET_SIMULATOR_TICK_CALL(self):
        return int(gdb.execute("monitor tick",to_string=True))
    def THREAD_TO_CPU(self,thread):
        return thread-4
    def FLUSH_VICTIM(self):
        return self.vs_scenario_ini_group()("flush_victim").flag(False)
    #Cache FLUSH CMD
    def FLUSH_L2_CMDS(self):
        return [f"monitor exec:{self.L2_SIMOBJECT()}.memEvict()"]
    def CLUSTER_SIMOBJECT(self):
        return f'system.cpu_cluster[{self.CLUSTER_TARGET()}]'
    def L2_SIMOBJECT(self):
        return f"{self.CLUSTER_SIMOBJECT()}.l2"
    def L1_SIMOBJECT(self,cpu,cache):
        return f"{self.CLUSTER_SIMOBJECT()}.active_cpus()[{cpu}].{cache}"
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
    def LABEL_CSV_FILE(self):
        if hasattr(self,"_tmp_label_file"):
            return self._tmp_label_file
        return self.INI["general"]["label"]
    def GEM5_EXIT(self):
        return self.INI["general"]("M5_EXIT").flag(False)
    def VS_REPORT_FILE(self):
        return "report.txt"
    def VS_LOG_FILE(self):
        return "victim_scan.log"
    def ASSOC(self):
        if not hasattr(self,"__assoc"):
            self.__asoc=int(gdb.execute(f"monitor exec:print(str({self.L2_SIMOBJECT()}.assoc))",to_string=True))
        return self.__asoc
    def launching_from_attack_start(self):
        cpt=gdb.execute(f" monitor exec:print(root._cpt)",to_string=True)
        cpt=cpt.split("/")[-1]
        return "attack_start" in cpt
    def WAIT_AT_ATTACK_END(self):
        return self.am_scenario_ini_group()("WAIT_AT_ATTACK_END").flag(True)
    def WAIT_AT_ATTACK_START(self):
        return self.am_scenario_ini_group()("WAIT_AT_ATTACK_START").flag(False)
    def CPT_AT_ATTACK_START(self):
        return self.am_scenario_ini_group()("CPT_AT_ATTACK_START").flag(False)
    def HIGH_PRECISION_SIMU_BEFORE_ROI(self):
        return self.am_scenario_ini_group()("HIGH_PRECISION_SIMU_BEFORE_ROI").flag(True)
    def ATTACK_START(self):
        return self.am_scenario_ini_group()["attack_start"]
    def ATTACK_END(self):
        return self.am_scenario_ini_group()["attack_end"]
    def EXTRACTER_POS(self):
        return self.am_scenario_ini_group()["extract"]
    def ON_THE_FLY_POS(self):
        return self.am_scenario_ini_group()["attack_on_the_fly"]
    def ON_THE_FLY_ACTIONS(self):
        value=self.am_scenario_ini_group()["on_the_fly_actions"]
        if value=="":
            return []
        return value.split(",")
    def IRQ_POS_VICTIM(self):
        if not "," in self.am_scenario_ini_group()["IRQ_HANDLER_ADDRESSES"]:
            return []
        return ["*"+a for a in self.am_scenario_ini_group()["IRQ_HANDLER_ADDRESSES"].split(",")]
    def IRQ_POS_ATTACK(self):
        if not "," in self.am_scenario_ini_group()["IRQ_HANDLER_ADDRESSES"]:
            return []
        return ["*"+a for a in self.am_scenario_ini_group()["IRQ_HANDLER_ADDRESSES"].split(",")]
    def GET_CNT_CMD(self):
        return "monitor PMCCNTR:1,"+str(self.attack_thread()-4)
    def IRQ_DEBUG(self):
        return self.am_scenario_ini_group()("IRQ_DEBUG").flag(False)
    def ADD_WORRY_PRIME(self):
        return self.am_scenario_ini_group()("ADD_WORRY_PRIME").flag(True)
    def ADD_REVERSE(self):
        return  self.am_scenario_ini_group()("ADD_REVERSE").flag(True)
    def HAS_1KDS_NO_REVERSE(self):
        return self.am_scenario_ini_group()("1KDS_NO_REVERSE").flag(False)
    def IS_SYSTEMCALL(self):
        return is_systemcall()
    def IS_FULLSYSTEM(self):
        return is_fullsystem()
    def M5_SET_ENV(self,k,var):
        return m5setenv(k,var)
    def GO_FAST_ENABLED(self):
        return self.INI["general"]("FAST").flag(True)
    def take_checkpoint(self,name):
        gdb.execute(f"monitor checkpoint:{name}")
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
    def ATTACK_OUTPUT(self):
        return "system.platform.uart2.terminal"
    def CACHE_TARGET(self):
        return "l2"
    def CLUSTER_TARGET(self):
        return "1"
    def GET_EXTRACTER(self):
        return AttackResExtracter(self.EXTRACT_RES_OUT(),[conf.config_id for conf in self.kds_config.values()])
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
    def _GET_ATTACK_ELFI(self):
        _elf_file=self.INI["general"]["ATTACK_ELF"]
        _elf_file_system_name=self.INI["general"]["ATTACK_FS_NAME"]
        _elf_type=self.INI["general"]["ATTACK_TYPE"]
        _elf_offset=self.INI["general"]("ATTACK_ELF_OFFSET").hex()
        _elf_thread=self.INI["general"]("attack_thread").int()+1
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name,_elf_offset,_elf_thread)
    #tool to extract from an UART file __executable_start location
    def auto_executable_offset(self,uart_file,help_str="attack"):
        try:
            with open(uart_file,"r") as f:
                for l in f.readlines():
                    if help_str in l:
                        #print(l)
                        m=re.search(r"__executable_start=([a-fA-F\d]+)",l)
                        if m:
                            #print(m.group(1))
                            try:
                                off=int(m.group(1),16)
                                return off
                            except:
                                pass
        except:
            pass
        return 0xaaaaaaaaa000