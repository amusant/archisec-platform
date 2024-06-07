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
import os
import shutil
import re
from victim_scan.vs_lib import *
import time
import asyncio




gdb.execute("set pagination off")

def PRINT(message):
    stars=['*']*os.get_terminal_size().columns
    s=(len(stars)-len(message))//2
    e=s+len(message)
    print(''.join(stars))
    print(''.join(stars[0:s])+message.upper()+''.join(stars[e:]))
    print(''.join(stars))

class VictimScanBase:
    TRACKER_MODE="n_hit"
    L2_FLUSH=True
    L1_FLUSH=True
    TRACKER_ADD_ORIGIN=True
    DROP_UNSECURE=True
    ATTACK_THREAD=0
    VICTIM_THREAD=1
    #You can redefine everything here to change Victim Scan configuration
    def ATTACK_OUTPUT(self):
        return "system.platform.uart2.terminal"
    def CLUSTER(self):
        return "1"
    def CLUSTER_SIMOBJECT(self):
        return f'system.cpu_cluster[{self.CLUSTER()}]'
    def DUMP_TARGET(self):
        return f"{self.CLUSTER()},l2"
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
    def FLUSH_L1_CMDS(self):
        if self.INI["victim_scan"]("flush_victim").flag(False):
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
    
    class KEP_VictimScanBp(KEP_BaseBp,CacheTracker):
        _SegmentControl={}
        kep_bp_list=[]
        setupBp=None
        def __init__ (self,kep:KEP,elfi,vs_handler,*args,**kwargs):
            self.vs_handler=vs_handler
            super(VictimScanBase.KEP_VictimScanBp,self).__init__(kep,elfi)


            #for z in KEP.zoneList():
            #    #zone don't conflict with other label
            #    scan.add_kep_state_list(self.name(),state_list,ignore_conflict=True)
        #
        def TRACKER_MODE(self):
            return self.vs_handler.TRACKER_MODE
        def DROP_UNSECURE(self):
            return self.vs_handler.DROP_UNSECURE
        def TRACKER_ADD_ORIGIN(self):
            return self.vs_handler.TRACKER_ADD_ORIGIN
        def SCAN(self):
            return self.vs_handler.scan

        def caches_flush(self):
            """
            When  to  flush:
                -When the next BP is ponctual
                -When dumping (for None it generally not needed)
            AUTOLOCK flush is special 
                (it only simulate an attacker eviction power)
            """
            if self.vs_handler.L1_FLUSH:
                self.l1_flush()
            if self.vs_handler.L2_FLUSH:
                self.l2_flush()
        def l1_flush(self):
            print("L1 FLUSH")
            for c in self.vs_handler.FLUSH_L1_CMDS():
                gdb.execute(c)
        def l2_flush(self):
            print("L2 FLUSH")
            for c in self.vs_handler.FLUSH_L2_CMDS():
                gdb.execute(c)
        def stop_message(self):
            print(self.kep.getTypeName(),"Stoping Execution")
        def resume_message(self):
            print(">>>>",self.kep.getTypeName(),self.name(),"Resuming Execution @",self.currExecPos())

        def delay_stop(self):
            self.changeBin()
            if self.kep.isRestricted():
                self.dump_diff()
                self.caches_flush()
            elif self.kep.isDelayed():
                self.dump()
                self.caches_flush()
            elif self.kep.isScoped() or self.kep.isScopedTracker():
                #self.dump()
                #self.caches_flush()
                print("scope created")
                if not self.isTracking():
                    self.startTracking()
                self.scope_create()
            self.resume_message()
            return BP_CONTINUE
            pass
        def scope_stop(self):
            self.changeBin()
            if self.kep.isScoped():
                self.dump()
                self.caches_flush()
                self.resume_message()
                return BP_CONTINUE
            elif self.kep.isScopedTracker():
                self.finishTracking()
                #self.dump_none()
                self.caches_flush()
                self.resume_message()
                return BP_CONTINUE
            else:
                return BP_STOP
        def bp_stop(self):
            self.changeBin()
            tic=self.getTick()
            if self.getLength()>0:
                if hasattr(self,'last_tick'):
                    if (tic-self.last_tick) <self.getLength():
                        print("double trigger")
                        return BP_STOP
            curr_pos=f"{self.currExecPos()} [{tic}]"
            print(">>>KEP:",self.kep.getTypeName(),self.name(), "@",curr_pos)
            if self.kep.isPonctualFlush() or self.kep.isPonctual():
                if self.name()=="None":
                    #if None classical dump
                    self.dump()
                    if self.kep.isPonctualFlush():
                        self.caches_flush()
                else:
                    self.dump()
                    if self.kep.isPonctualFlush():
                        self.caches_flush()
            elif self.kep.isFlush():
                self.caches_flush()
            elif self.kep.isRestricted():
                self.pre_dump()
                self.delay_create()
            elif self.kep.isDelayed():
                self.delay_create()
            elif self.kep.isScoped():
                #self.dump_none()
                #self.caches_flush()
                self.delay_create()
            elif self.kep.isScopedTracker():
                #self.dump_none()
                #Don't delete (this is needed to have cache content updated)
                self.caches_flush()#needed
                if not self.isTracking():
                    self.startTracking()
                self.delay_create()
            elif self.kep.isTrackerEntry():
                #if not self.isTracking():
                #    self.dump_none()
                #Don't delete (this is needed to have cache content updated)
                self.caches_flush()#needed
                self.startTracking()
            elif self.kep.isTrackerExit():
                self.finishTrackingCurr()
                #self.dump_none()
                self.caches_flush()
            elif self.kep.isTrackerRotate():
                self.finishTrackingCurr()
                self.caches_flush()#needed
                self.startTracking(True)
            elif self.kep.isTrackerCancel():
                self.finishTrackingCurr(True)
                #self.dump_none()
                self.caches_flush()
            elif self.kep.isTrackerUnknown():
                self.caches_flush()#needed
                self.startTracking(True)
            elif self.kep.isTrackerRelabel():
                self.trackerRename(self.name())
            gdb_mem.add_current_frame()
            self.report_state()
            if self.getLength()>0:
                self.last_tick=tic
            self.resume_message()
            return BP_CONTINUE
        def report_state(self):
            self.SCAN().print_top_score(5)
            #self.async_state_report()

        def async_state_report(self):
            with open("report.curr.ignore","w") as f:
                f.write(self.SCAN().export_info(0,0,0))


        #************************************
        #Start
        #*************************************
        def global_start(self):
            self.setupBp.clock_start()
            self.changeBin()
            self.victim_th=gdb.selected_thread().num-1
            self.init_cache_tracker()
            self.vs_handler.VICTIM_THREAD=self.victim_th
            self.vs_handler.ATTACK_THREAD=5 if self.victim_th==4 else 4
            self.vs_handler.THREAD_NUM=len(gdb.selected_inferior().threads())
            PRINT("STARTING")
            goSlow()
            gdb.execute("anotateMMU 1:1:on")
            gdb.execute("anotateMMU 1:0:on")
            #v=gdb.execute("continue",to_string=True)
            #print(type(v),v)
            for p in self.kep_bp_list:
                print(p.kep)
                p.create()
            #None Breakpoint
            if self.vs_handler.INI["victim_scan"]["NONE_RAND_MIN"]!=0 and self.vs_handler.INI["victim_scan"]["NONE_RAND_MAX"]!=0:
                self.none_bp=VictimScanBase.NoneBPStep(self.victim_th,
                    int(self.vs_handler.INI["victim_scan"]["NONE_RAND_MIN"]),
                    int(self.vs_handler.INI["victim_scan"]["NONE_RAND_MAX"]),self.vs_handler)
                self.none_bp.schedule_next()
            self.enabled=False
            with open("about","w+") as f:
                f.write(f"date:{datetime.datetime.now()}\n")
                f.write(f"cur_thread:{gdb.selected_thread().num}\n")
                for p in self.kep_bp_list:
                    f.write(f"KEP:{p.__repr__()}\n")
            #    threads=gdb.selected_inferior().threads()
            #    for t in threads:
            #        t.switch()
            #        fr=gdb.selected_frame()
            #        f.write(f"{t.num};{fr.function()},{fr.pc():x}\n")
            #register prime set: 
            tab=[]
            with open(self.vs_handler.ATTACK_OUTPUT()) as f:
                for l in f.readlines():
                    m=re.search("^prime@([a-f\w]+)=>phy=([a-f\w]+)",l)
                    if m:
                        addr=m.group(1)
                        phy=m.group(2)
                        tab.append(phy)
            self.SCAN().register_attack_addr(tab)

            self.caches_flush()
            #threads[self.victim_th].switch()
            return BP_CONTINUE
        #************************************
        #end
        #*************************************
        def global_end(self):
            self.setupBp.clock_end()
            self.changeBin()
            self.finishTrackingCurr(True)
            PRINT("FINISHED")
            self.m5end=LeaveGem5WhenExit()
            header=self.SCAN().print_top_score()
            self.setupBp.generateReport()
            print("m5out:",M5OUT_DIR())
            if self.vs_handler.INI["general"]("M5_EXIT").flag(False):
                monitor("exit:0")
            return BP_STOP



    class NoneBPStep(StepBp,CacheTracker):
        def __init__(self,thread,rand_min,rand_max,vs_handler):
            super(VictimScanBase.NoneBPStep,self).__init__()
            self.thread = thread
            self.scan=vs_handler.scan
            self.scan.register_name("None")
            self._label="None"
            self.rand_min=rand_min
            self.rand_max=rand_max
            self.enabled=False
        def SCAN(self):
            return self.scan
        def gen_step(self):
            self.step = random.randint(self.rand_min,self.rand_max)
        def schedule_next(self):
            self.gen_step()
            self.enabled=True
        def stop(self):
            self.enabled=False#disabling
            self.dump()
            self.scan.print_top_score()
            self.schedule_next()
            return False #Continue

    class saveReportCmd(gdb.Command):
        def __init__ (self,save_report_fun):
            self.save_report_fun=save_report_fun
            super ().__init__ (
                "saveReport",gdb.COMMAND_USER
                )
        def invoke (self, arg, from_tty):
            try:
                self.save_report_fun()
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)

    



    class VS_SetupBreakpoint (gdb.Breakpoint):  
        def __init__(self,spec,vs_handler):
            self._addr=str(gdb.decode_line(spec)[1][0].pc)
            self.ini=vs_handler.INI
            self.vs_handler=vs_handler
            self._m5env=self.ini["m5env"]
            super(VictimScanBase.VS_SetupBreakpoint,self).__init__("*"+self._addr)
            if is_systemcall():
                self.stop()
        def clock_start(self):
            self.start_time=time.time()
        def clock_end(self):
            self.end_time=time.time()
        def apply_env(self):
            for k in self._m5env.keys():
              m5setenv(k,str(self._m5env[k]))
        def l2_flush(self):
            for c in self.vs_handler.FLUSH_L2_CMDS():
                gdb.execute(c)
        def stop(self):
            self.apply_env()
            self.label_csv=self.ini["general"]["label"]
            print(f"using local [{self.label_csv}]")
            while(not os.path.exists(self.label_csv)):
                input(f"<{self.label_csv}> missing. press enter")

            self.point_list=gen_label_list(self.label_csv)
            try:
                if is_fullsystem():
                    vtype=self.ini["general"]["VICTIM_TYPE"]
                    if vtype=="elf":
                        self.victim_elfi=ElfInfo(self.ini["general"]["VICTIM_ELF"])
                    elif vtype=="ta":
                        self.victim_elfi=TAElfInfo(self.ini["general"]["VICTIM_ELF"])
                    elif vtype=="linux":
                        self.victim_elfi=LinuxElfInfo(self.ini["general"]["VICTIM_ELF"],self.ini["m5env"]["victim_fs_name"])
                    else:
                        print("error")
                else:
                    print("System Call mode")
                    self.victim_elfi=ElfInfo(self.ini["general"]["VICTIM_ELF"])

                self.kep_bp_list=VictimScanBase.KEP_VictimScanBp.init_KEP_list(self.point_list,self.victim_elfi,self.vs_handler)
                self.firstBP=VictimScanBase.KEP_VictimScanBp.isolateStartBp(self.kep_bp_list)
                self.endBP=VictimScanBase.KEP_VictimScanBp.isolateEndBp(self.kep_bp_list)
                self.firstBP.create()
                self.endBP.create()
                self.firstBP.setupBp=self
                self.endBP.setupBp=self
                self.firstBP.kep_bp_list=self.kep_bp_list
                self.endBP.kep_bp_list=self.kep_bp_list
                self.ini.save("gdb.ini")
                self.enabled=False
                my_commands.SimpleCommand("generateReport",self.generateReport)
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
            self.l2_flush()
            if is_fullsystem():
                goFast()
            return False #continue
        def generateReport(self):
            end_time=time.time()
            if hasattr(self,"end_time"):
                end_time=self.end_time
            report_file="report.txt"
            about=open("about","r")
            #uart3=open("system.realview.uart3.device","r")
            about_txt=about.read()
            #terminal_txt=uart3.read()
            addons=""
            addons+="\n"+about_txt+"\n"
            addons+=f"\n Time in s: \n ROI_time={end_time-self.start_time}\n"
            addons+=f"Run_time={end_time-GET_CONNECT_TIME()}\n"
            #addons+=terminal_txt+"\n"
            addons+=f"VICTIM_ELF={self.ini['general']['VICTIM_ELF']}\n"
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
            while(os.path.exists(report_file)):
                report_file=f"report.txt.{i}.ignore"
                i+=1
            #renaming the last report file
            if os.path.exists("report.txt"):
                shutil.move("report.txt",report_file)

            self.vs_handler.scan.save_report("report.txt",addons,"label.csv")
            print("save report:","report.txt")
    #function that setup tyhe first and the last BP (BP around the victim function)





    def __init__(self):

        INIT_GDB_GEM5()
        CHANGE_CURRENT_ELF(OS_ELF)

        #my_commands.TelnetHandler.open("system.terminal")


        #*****************auto configure script***********************
        print("Auto configure")
        THREAD_COUNT=len(gdb.selected_inferior().threads())
        self.INI=IniFile("gdb.ini")
        self.INI.add_completing_prop("general","label","label.csv","path is relative to m5out subfolders",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_ELF",HOST_ELF,"victim binary file",
                                check_lambda=lambda x:os.path.exists(x))
        self.INI.add_completing_prop("general","VICTIM_TYPE","ta","victim type",
                                check_lambda=lambda x: x in ["ta","elf","linux"])
        #m5env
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
        if self.INI["general"]("DEMO_MODE").flag():
            self.INI["general"]("VICTIM_ELF")<<HOST_TA_ELF
            self.INI["general"]("VICTIM_TYPE")<<"ta"

        #monitor("fast")


        self.TRACKER_MODE=self.INI["victim_scan"]["TRACKER_MODE"]
        self.TRACKER_ADD_ORIGIN=(self.INI["victim_scan"]("TRACKER_ADD_ORIGIN").flag(True))
        self.L2_FLUSH=(self.INI["victim_scan"]("L2_FLUSH").flag())
        self.L1_FLUSH=(self.INI["victim_scan"]("L1_FLUSH").flag())
        self.INI["victim_scan"]("flush_victim").flag(False)

        self.scan=DynamicVScan()
        self.scan.set_addr_printer(gdb_mem.my_addr_printer)
        self.scan.score_value["none"]=complex(self.INI["victim_scan"]["SCORE_NONE"])
        self.scan.score_value["kep"]=complex(self.INI["victim_scan"]["SCORE_KEP"])
        self.scan.score_value["conflict"]=complex(self.INI["victim_scan"]["SCORE_CONFLICT"])
        self.scan.report_count["noise"]=self.INI["victim_scan"]("REPORT_NOISE_SETS").int()

        self.INI.save("gdb.ini",True)
        self.setupBp=VictimScanBase.VS_SetupBreakpoint("schedule",self)
        VictimScanBase.saveReportCmd(self.setupBp.generateReport)
        my_commands.SimpleCommand("vscanReport",self.setupBp.generateReport)
        StepBp._init_master_handler()
vbase=None
if __name__ == "__main__":
    vbase=VictimScanBase()