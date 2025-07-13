#This file have to be imported inside gdb 
import gdb
import common.gdb_mem as gdb_mem
from common.random_bp import StepBp
from common.binary_inv import *
import sys
import random
import datetime
import time
from common.raw_elf import RawElfInfo
import os
import shutil
import re
from tee_time.vs_lib import *
from .vscan_kep import KEP_VictimScanBp 
from tee_time.vs_lib.dump_helper.cache import CacheDumpHelper
from .vscan_setupbp import VictimScan_SetupBreakpoint
from .base.base import ScriptHandlerBase,PRINT


class VictimScanHandlerBase(ScriptHandlerBase,CacheTracker):
    ##Configurations
    TRACKER_MODE="nhit"

    L2_FLUSH=True
    L1_FLUSH=True
    TRACKER_ADD_ORIGIN=False
    DROP_UNSECURE=True
    ATTACK_THREAD=0
    VICTIM_THREAD=1
    #You can redefine everything here to change Victim Scan configuration
    def CREATE_DUMP_HELPER(self):
        return CacheDumpHelper(self.ASSOC())
    def ASSOC(self):
        #return current assoc
        return self.__asoc
    def ATTACK_OUTPUT(self):
        return "system.platform.uart2.terminal"
    def CLUSTER_TARGET(self):
        return "1"
    def VS_LOG_FILE(self):
        return "victim_scan.log"
    def CLUSTER_SIMOBJECT(self):
        return f'system.cpu_cluster[{self.CLUSTER_TARGET()}]'
    def L2_SIMOBJECT(self):
        return f"{self.CLUSTER_SIMOBJECT()}.l2"
    def L1_SIMOBJECT(self,cpu,cache):
        return f"{self.CLUSTER_SIMOBJECT()}.active_cpus()[{cpu}].{cache}"
    def THREAD_TO_CPU(self,thread):
        return thread-4
    def FLUSH_L2_CMDS(self):
        return [f"monitor exec:{self.L2_SIMOBJECT()}.memEvict()"]
        #return ["monitor exec:system.cpu_cluster[1].l2.memWriteback()",
        #"monitor exec:system.cpu_cluster[1].l2.memInvalidate()"]

    def FLUSH_VICTIM(self):
        return False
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
    def _GET_VICTIM_ELFI(self):
        _elf_file="example.elf"
        _elf_file_system_name=""
        _elf_type="ta"
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)
    def SCAN(self)->DynamicVScan:
        return self.scan
    def VS_POLICY(self):
        return self.vs_policy

    def INIT_POLICY(self):
        ##inti vs policy and dump_heler
        self.dump_helper=self.CREATE_DUMP_HELPER()
        self.vs_policy=VictimScanPolicyBase.match_policy(
        self.TRACKER_MODE,
        dump_helper=self.dump_helper,
        reject_unsecure=self.DROP_UNSECURE,
        add_orig_state=self.TRACKER_ADD_ORIGIN)

    #more technical a function (harder to override)
    def caches_flush(self):
        """
        When  to  flush:
            -When the next BP is ponctual
            -When dumping (for None it generally not needed)
            for AUTOLOCK, flush has to be limited
            (it only simulate an attacker eviction power)
        """
        if self.L1_FLUSH:
            self.l1_flush()
        if self.L2_FLUSH:
            self.l2_flush()
    def _call_cache_flush(self):
        self.caches_flush()
    def l1_flush(self):
        print("L1 FLUSH")
        for c in self.FLUSH_L1_CMDS():
            gdb.execute(c)
    def l2_flush(self):
        print("L2 FLUSH")
        for c in self.FLUSH_L2_CMDS():
            gdb.execute(c)
    def generateReport(self,report_file=None):
        end_time=time.time()
        if hasattr(self,"end_time"):
            end_time=self.end_time
        if report_file==None:
            report_file=self.VS_REPORT_FILE()
        about=open("about","r")
        #uart3=open("system.realview.uart3.device","r")
        about_txt=about.read()
        #terminal_txt=uart3.read()
        addons=""
        addons+="\n"+about_txt+"\n"
        addons+=f"\n Time in s: \n ROI_time={end_time-self.start_time}\n"
        addons+=f"Run_time={end_time-self.GET_CONNECT_TIME()}\n"
        #addons+=terminal_txt+"\n"
        addons+=f"VICTIM_ELF={self.GET_VICTIM_ELFI().file()}\n"
        for g in globals().items():
            if type(g[1])!=type(gdb):
                if len(str(g[1]))>0 and str(g[1])[0]=="<":
                    break
                addons+=f"{g[0]} : {g[1]}\n"
        i=1
        addons+="************INI FILE********\n"
        with open("gdb.ini") as fi:
            for l in fi.readlines():
                addons+=l
        addons+="\n"
        _orig_report_file=report_file
        while(os.path.exists(report_file)):
            report_file=f"{_orig_report_file}.{i}.ignore"
            i+=1
        #renaming the last report file
        if os.path.exists(_orig_report_file):
            print("renaming:",_orig_report_file,"->",report_file)
            shutil.move(_orig_report_file,report_file)

        self.scan.save_report(_orig_report_file,addons,self.LABEL_CSV_FILE())
        print("save report:",_orig_report_file)
    def setup(self,):
        self.point_list=[]
        self.setup_vs([])
    def setup_vs(self,kep_list):
        self.clock_start()
        self.point_list=kep_list
        self.victim_elfi=self.GET_VICTIM_ELFI()
        self.kep_bp_list=self.KEP_VS_Bp.init_KEP_list(self.point_list,self.victim_elfi,self)
        self.firstBP=self.KEP_VS_Bp.isolateStartBp(self.kep_bp_list)
        self.endBP=self.KEP_VS_Bp.isolateEndBp(self.kep_bp_list)
        self.firstBP.create()
        self.endBP.create()
    def vs_print(self,msg):
        print(msg)
        if not hasattr(self,"_log_file"):
            self._log_file=open(self.VS_LOG_FILE(),"w+")

        self._log_file.write(msg+"\n")
    def global_start(self,kep:KEP,bp:KEP_VictimScanBp):
        self._global_started=True
        self.victim_th=gdb.selected_thread().num-1
        self.init_cache_tracker()
        self.VICTIM_THREAD=self.victim_th
        self.ATTACK_THREAD=5 if self.victim_th==4 else 4
        self.THREAD_NUM=len(gdb.selected_inferior().threads())
        PRINT("STARTING")
        self.GO_SLOW()

        for p in self.kep_bp_list:
            print(p.kep)
            print("\tnames:",p.kep.getNames())
            p.create()
        #None Breakpoint
        #are not supported and should be rewritten
        bp.enabled=False
        with open("about","w+") as f:
            f.write(f"date:{datetime.datetime.now()}\n")
            f.write(f"cur_thread:{gdb.selected_thread().num}\n")
            for p in self.kep_bp_list:
                f.write(f"KEP:{p.__repr__()}\n")
        tab=[]
        with open(self.ATTACK_OUTPUT()) as f:
            for l in f.readlines():
                m=re.search("^prime@([a-f\w]+)=>phy=([a-f\w]+)",l)
                if m:
                    addr=m.group(1)
                    phy=m.group(2)
                    tab.append(phy)
        self.SCAN().register_attack_addr(tab)
        self.caches_flush()
        bp.stop_message(bp.getTick())
        #threads[self.victim_th].switch()
        return BP_CONTINUE
    def global_end(self,kep:KEP,bp:KEP_VictimScanBp):
        self._global_started=False#leaving ROI
        self.clock_end()
        bp.enabled=False
        self.finishTracking(kep,True)
        PRINT("FINISHED")
        header=self.SCAN().print_top_score()
        self.generateReport()
        print("m5out:",self.RUN_OUT_DIR())
        if self.GEM5_EXIT_ENABLED():
            self.GEM5_EXIT()
        bp.stop_message(bp.getTick())
        self._log_file.close()
        self._log_file=open(self.VS_LOG_FILE(),"a")
        self.SCENARIO_END()
        return BP_STOP
     

           
    class saveReportCmd(gdb.Command):
        def __init__ (self,save_report_fun):
            self.save_report_fun=save_report_fun
            super ().__init__ (
                "saveReport",gdb.COMMAND_USER
                )
        def invoke (self, arg, from_tty):
            try:
                file=None
                if arg!="":
                    file=arg
                self.save_report_fun(report_file=file)
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)

    class KEP_VS_Bp(KEP_VictimScanBp):
        pass
    

    class VS_SetupBreakpoint (VictimScan_SetupBreakpoint):  
        pass
        
    #cleaning function
    def clean(self):
        #save Report if possible
        if self.has_global_started():
            self.generateReport()
        super().clean()
        #Remove all victim KEP breakpoint
        for p in self.kep_bp_list:
            p.remove()
    #function that setup the first and the last BP (BP around the victim function)         
    def __init__(self,setup_spec,_m5env,disable_on_fly_report=False):
        super().__init__()
        self.kep_bp_list=[]
        self.disable_on_fly_report=disable_on_fly_report
        StepBp._init_master_handler()
        self.scan=DynamicVScan()
        self.INIT_POLICY()
        self.SCAN().set_addr_printer(gdb_mem.my_addr_printer)
        self.setupBp=self.VS_SetupBreakpoint(setup_spec,self,_m5env)
        self.saveReportCmd(self.generateReport)
        if self.vs_policy is None:
            print("No policy matched for", self.TRACKER_MODE)
        


    