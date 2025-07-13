import gdb
from tee_time.tt_ini import TeeTimeIniFile
from gdb_tools.gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5,RESTART_GEM5, GDB_GEM5_CONTINUE,GDB_GEM5_INTERRUPT
from gdb_tools.tools import is_systemcall,is_fullsystem,m5setenv,goFast,goSlow
from attack_helper.res_extract import AttackResExtracter
from tee_time.scripts.implem.base.base import ScriptHandlerBase
import re
class TEETimeGem5Interface():
    def set_ini(self,tt_ini:TeeTimeIniFile):
        self.tt_ini=tt_ini
    #basic gem5 functions
    def get_5out_dir(self):
        return GET_M5OUT_DIR()
    def take_checkpoint(self,name):
        gdb.execute(f"monitor checkpoint:{name}")
    def restart_gem5(self,msg,delayed=False,from_cpt=None):
        RESTART_GEM5(msg,delayed,from_cpt)
    def gdb_gem5_continue(self):
        GDB_GEM5_CONTINUE()
    def gdb_gem5_interrupt(self):
        GDB_GEM5_INTERRUPT()
    def get_simulator_cpt(self):
        cpt=gdb.execute(f" monitor exec:print(root._cpt)",to_string=True)
        return cpt
    def is_systemcall(self):
        return is_systemcall()
    def is_fullsystem(self):
        return is_fullsystem()
    def m5_setenv(self,k,var):
        return m5setenv(k,var)
    def go_fast(self):
        goFast()
        th_count=len(gdb.selected_inferior().threads())
        for thread in range(th_count):
            cluster_i,cpu_i=self.thread_to_cluster_cpu(thread)
            gdb.execute(f"anotateMMU {cluster_i}:{cpu_i}:off")
    def go_slow(self):
        goSlow()
        th_count=len(gdb.selected_inferior().threads())
        for thread in range(th_count):
            cluster_i,cpu_i=self.thread_to_cluster_cpu(thread)
            gdb.execute(f"anotateMMU {cluster_i}:{cpu_i}:on")
    #GDB breakpoint and tick
    def schedule_step(self,thread,inst_count,reason):
        return gdb.execute(f"monitor step:{thread},{inst_count},{reason}")
    def get_gdb_reason(self):
        return gdb.execute("monitor getGdbReason",to_string=True)
    def get_simulator_tick(self):
        return int(gdb.execute("monitor tick",to_string=True))
    def thread_to_cluster_cpu(self,thread):
        if thread <4:
            return 0,thread
        else:
            return 1,thread-4
    #Cache FLUSH CMD
    def CLUSTER_SIMOBJECT(self,cluster_i):
        return f'system.cpu_cluster[{cluster_i}]'
    def L2_SIMOBJECT(self,thread):
        cluster_i,cpu_i=self.thread_to_cluster_cpu(thread)
        return f"{self.CLUSTER_SIMOBJECT(cluster_i)}.l2"
    def L1_SIMOBJECT(self,thread,cache):
        cluster_i,cpu_i=self.thread_to_cluster_cpu(thread)
        cluster_simobject=self.CLUSTER_SIMOBJECT(cluster_i)
        return f"{cluster_simobject}.active_cpus()[{cpu_i}].{cache}"
    def CACHE_SIMOBJECT(self,thread,cache):
        if cache=="l2":
            return self.L2_SIMOBJECT(thread)
        elif cache in ["dcache","icache"]:
            return self.L1_SIMOBJECT(thread,cache)
        else:
            raise BaseException(f"unknown cache type:{cache}")
    def dump_cache_cmd(self,thread,cache="l2"):
        cluster_i,cpu_i=self.thread_to_cluster_cpu(thread)
        if cache=="l2":
            return f"monitor dumpCacheRaw:{cluster_i},{cache}"
        elif cache in ["dcache","icache"]:
            return f"monitor dumpCacheRaw:{cluster_i},{cpu_i},{cache}"
        else:
            raise BaseException(f"unknown cache type:{cache}")
    def end_track_cmd(self,thread,cache):
        """
        possibility for cache: "dcache, l2 , icache
        """
        return f"monitor exec:print({self.CACHE_SIMOBJECT(thread,cache)}.tags.finishTracking())"
    def start_track_cmd(self,thread,cache="l2"):
        """
        possibility for cache: "dcache, l2 , icache
        """
        return f"monitor exec:{self.CACHE_SIMOBJECT(thread,cache)}.tags.startTracking()"
    def flush_l2_cmds(self,thread):
        return [f"monitor exec:{self.L2_SIMOBJECT(thread)}.memEvict()"]

    def flush_l1_cmds(self,thread,cache="dcache"):
        """return flush_l1_cmds
        Args:
            cpu (int): thread number 
            cache (str, optional): icache or dcache. Defaults to "dcache".
        """
        return [f"monitor exec:{self.L1_SIMOBJECT(thread,'dcache')}.memEvict()"]
    def get_cache_assoc(self,cpu,cache="l2"):
        return int(gdb.execute(f"monitor exec:print(str({self.CACHE_SIMOBJECT(thread,cache)}.assoc))",to_string=True))
class TTGem5_ScriptHandler():
    """Integrate the Tee-time ini with gem5
    allowing the selection of different SimObject for monitoring

    Returns:
        _type_: _description_
    """
    #allow specific scenario settings
    _vs_scenario_name="victim_scan"
    _am_scenario_name="attack_monitor"
    def am_scenario_ini_group(self):
        return self.INI[self._am_scenario_name]
    def vs_scenario_ini_group(self):
        return self.INI[self._vs_scenario_name]
    #Integrate configuration acquisition from INI and gem5 access
    TRACKER_MODE="n_hit"
    _tmp_label_file=None
    L2_FLUSH=True
    L1_FLUSH=True
    TRACKER_ADD_ORIGIN=True
    DROP_UNSECURE=True
    ATTACK_THREAD=0
    VICTIM_THREAD=1
    def CACHE_TARGET(self):
        return "l2"
    def setup_tt_interface(self,itf:TEETimeGem5Interface):
        self.INI=TeeTimeIniFile("gdb.ini")
        self.gem5_itf=itf
        self.gem5_itf.set_ini(self.INI)
    def GEM5(self)->TEETimeGem5Interface:
        return self.gem5_itf
    def RUN_OUT_DIR(self):
        return self.GEM5().get_5out_dir()
    def GET_CONNECT_TIME(self):
       return GET_CONNECT_TIME()
    def SCHEDULE_STEP_CALL(self,thread,inst_count,reason):
        return self.GEM5().schedule_step(thread,inst_count,reason)
    def GET_GDB_REASON_CALL(self):
        return self.GEM5().get_gdb_reason()
    def GET_SIMULATOR_TICK_CALL(self):
        return self.GEM5().get_simulator_tick()
    def THREAD_TO_CPU(self,thread):
        return thread-4
    def FLUSH_VICTIM(self):
        return self.vs_scenario_ini_group()("flush_victim").flag(False)
    #Cache FLUSH CMD
    def FLUSH_L2_CMDS(self):
        return self.GEM5().flush_l2_cmds(self.ATTACK_THREAD)
    def FLUSH_L1_CMDS(self):
        if self.FLUSH_VICTIM():
            return (self.GEM5().flush_l1_cmds(self.ATTACK_THREAD,"dcache")+
            self.GEM5().flush_l1_cmds(self.ATTACK_THREAD,"icache")+
            self.GEM5().flush_l1_cmds(self.VICTIM_THREAD,"dcache")+
            self.GEM5().flush_l1_cmds(self.VICTIM_THREAD,"icache"))
        else:
            return (self.GEM5().flush_l1_cmds(self.ATTACK_THREAD,"dcache")+
            self.GEM5().flush_l1_cmds(self.ATTACK_THREAD,"icache"))
    def LABEL_CSV_FILE(self):
        if hasattr(self,"_tmp_label_file"):
            if self._tmp_label_file is not None:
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
            self.__asoc=self.GEM5().get_cache_assoc(self.ATTACK_THREAD,"l2")
        return self.__asoc
    def launching_from_attack_start(self):
        cpt=self.GEM5().get_simulator_cpt()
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
        return self.GEM5().is_systemcall()
    def IS_FULLSYSTEM(self):
        return self.GEM5().is_fullsystem()
    def M5_SET_ENV(self,k,var):
        return self.GEM5().m5_setenv(k,var)
    def GO_FAST_ENABLED(self):
        return self.INI["general"]("FAST").flag(True)
    def take_checkpoint(self,name):
        self.GEM5().take_checkpoint(name)
    def GO_FAST(self):
        self.GEM5().go_fast()
    def GO_SLOW(self):
        self.GEM5().go_slow()
    def OUTPUT_GDB(self):
        return "output.gdb"
    def EXTRACT_RES_OUT(self):
        return "extract.res"
    def ATTACK_OUTPUT(self):
        return "system.platform.uart2.terminal"
    def GET_EXTRACTER(self):
        return AttackResExtracter(self.EXTRACT_RES_OUT(),[conf.config_id for conf in self.kds_config.values()])
     #Command for VSCAN
    def DUMP_CACHE_CMD(self):
        return self.GEM5().dump_cache_cmd(self.VICTIM_THREAD,self.CACHE_TARGET())
    def FIN_TRACK_CMD(self):
       return self.GEM5().end_track_cmd(self.VICTIM_THREAD,self.CACHE_TARGET())
    def TRACK_CMD(self):
        return self.GEM5().start_track_cmd(self.VICTIM_THREAD,self.CACHE_TARGET())
    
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