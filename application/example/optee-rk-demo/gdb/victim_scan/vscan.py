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


first=None
scan=DynamicVScan()
scan.set_addr_printer(gdb_mem.my_addr_printer)

gdb.execute("set pagination off")

ATTACK_OUTPUT="system.platform.uart2.terminal"

DUMP_TARGET="1,l2"
FLUSH_CMDS=["monitor exec:system.cpu_cluster[1].l2.memWriteback()",
"monitor exec:system.cpu_cluster[1].l2.memInvalidate()"]

TRACK_CMD="monitor exec:system.cpu_cluster[1].l2.tags.startTracking()"
FIN_TRACK_CMD="monitor exec:print(system.cpu_cluster[1].l2.tags.finishTracking())"
AUTOLOCK_MODE=True
if AUTOLOCK_MODE:
    FLUSH_CMDS=["monitor exec:system.cpu_cluster[1].l2.memEvict()",        
    ]
VICTIM_THREAD=None

def PRINT(message):
    stars=['*']*os.get_terminal_size().columns
    s=(len(stars)-len(message))//2
    e=s+len(message)
    print(''.join(stars))
    print(''.join(stars[0:s])+message.upper()+''.join(stars[e:]))
    print(''.join(stars))

def scan_add_dump(name,dump):
    #scan.add_dump_info(dump)
    state_list=None
    if AUTOLOCK_MODE:
        state_list=n_hit_per_set(dump)
    else:
        state_list=one_hit_per_set(dump)
    scan.add_kep_state_list(name,state_list)
def scan_add_track(name,dump):
    state_list=None
    if AUTOLOCK_MODE:
        state_list=tag_tracker_dump(dump,"n_hit")
    else:
        state_list=tag_tracker_dump(dump,"1_hit")
    scan.add_kep_state_list(name,state_list)
    
class KEP_VictimScanBp(KEP_BaseBp):
    _SegmentControl={}
    def __init__ (self,kep:KEP,elfi,*args,**kwargs):
        super(KEP_VictimScanBp,self).__init__(kep,elfi)


        #for z in KEP.zoneList():
        #    #zone don't conflict with other label
        #    scan.add_kep_state_list(self.name(),state_list,ignore_conflict=True)
    def dump(self):
        print("dumping cache :",self.name())
        dump=gdb_mem.dump_cache(DUMP_TARGET)
        scan_add_dump(self.name(),dump)
    def startTracking(self):
        gdb.execute(TRACK_CMD)
    def finishTracking(self):
        dump=gdb.execute(FIN_TRACK_CMD, to_string=True)
        scan_add_track(self.name(),dump)
    def dump_diff(self):
        diff_block=[]
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(DUMP_TARGET)
            for b in blocks:
                if not b in self._dump_blocks:
                    diff_block.append(b)
            #Not processing differential dump
            scan_add_dump(self.name(),diff_block)
    def dump_accumulate(self):
        #avoid delay label influence
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(DUMP_TARGET)
            for b in self._dump_blocks:
                if not b in blocks:
                    blocks.append(b)
            scan_add_dump(self.name(),blocks)
    def pre_dump(self):
        print("pre_dumping cache :",self.name())
        self._dump_blocks=gdb_mem.dump_cache(DUMP_TARGET)
    def dump_none(self):
        print("dumping cache :","None")
        blocks=gdb_mem.dump_cache(DUMP_TARGET)
        scan_add_dump("None",blocks)
    def l2_flush(self):
        """
        When  to  flush:
            -When the next BP is ponctual
            -When dumping (for None it generally not needed)
        AUTOLOCK flush is special 
            (it only simulate an attacker eviction power)
        """
        print("L2 FLUSH")
        for c in FLUSH_CMDS:
            gdb.execute(c)
    def delay_stop(self):
        self.changeBin()
        if self.kep.isRestricted():
            self.dump_diff()
            self.l2_flush()
        elif self.kep.isDelayed():
            self.dump()
            self.l2_flush()
        elif self.kep.isScoped() or self.kep.isScopedTracker():
            #self.dump()
            #self.l2_flush()
            print("scope created")
            self.scope_create()
        return BP_CONTINUE
        pass
    def scope_stop(self):
        self.changeBin()
        if self.kep.isScoped():
            self.dump()
            self.l2_flush()
            return BP_CONTINUE
        elif self.kep.isScopedTracker():
            self.finishTracking()
            self.l2_flush()
            return BP_CONTINUE
        else:
            return BP_STOP
    def bp_stop(self):
        self.changeBin()
        tic=self.getTick()
        if self.getLength()>0:
            if hasattr(self,'last_tick'):
                if (tic-self.last_tick) <self.getLength():
                    return BP_CONTINUE
        print(">>>point",self.name(), "@",tic)
        if self.kep.isPonctualFlush() or self.kep.isPonctual():
            if self.name()=="None":
                #if None classical dump
                self.dump()
                if self.kep.isPonctualFlush():
                    self.l2_flush()
            else:
                self.l2_flush()
        elif self.kep.isRestricted():
            self.pre_dump()
            self.delay_create()
        elif self.kep.isDelayed():
            self.delay_create()
        elif self.kep.isScoped():
            #self.dump_none()
            #self.l2_flush()
            self.delay_create()
        elif self.kep.isScopedTracker():
            self.startTracking()
            self.delay_create()
        self.report_state()
        if self.getLength()>0:
            self.last_tick=tic
        return BP_CONTINUE
    def report_state(self):
        scan.print_top_score(5)
        #self.async_state_report()
    
    def async_state_report(self):
        with open("report.curr.ignore","w") as f:
            f.write(scan.export_info(0,0,0))


    #************************************
    #Start
    #*************************************
    def global_start(self):
        self.setupBp.clock_start()
        self.changeBin()
        self.victim_th=gdb.selected_thread().num-1
        VICTIM_THREAD=self.victim_th
        ATTACK_THREAD=5 if self.victim_th==4 else 4
        THREAD_NUM=len(gdb.selected_inferior().threads())

        if AUTOLOCK_MODE:
            Cd=f"monitor exec:system.cpu_cluster[1].active_cpus()[{ATTACK_THREAD-4}].dcache.memEvict()"
            Ci=f"monitor exec:system.cpu_cluster[1].active_cpus()[{ATTACK_THREAD-4}].icache.memEvict()"
            FLUSH_CMDS.append(Cd)
            FLUSH_CMDS.append(Ci)
            FLUSH_CMDS.reverse()
        PRINT("STARTING")
        goSlow()
        #v=gdb.execute("continue",to_string=True)
        #print(type(v),v)
        for p in self.kep_bp_list:
            print(p.kep)
            p.create()
        #None Breakpoint
        if INI["victim_scan"]["NONE_RAND_MIN"]!=0 and INI["victim_scan"]["NONE_RAND_MAX"]!=0:
            self.none_bp=NoneBPStep(self.victim_th,
                int(INI["victim_scan"]["NONE_RAND_MIN"]),
                int(INI["victim_scan"]["NONE_RAND_MAX"]))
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
        with open(ATTACK_OUTPUT) as f:
            for l in f.readlines():
                m=re.search("^prime@([a-f\w]+)=>phy=([a-f\w]+)",l)
                if m:
                    addr=m.group(1)
                    phy=m.group(2)
                    tab.append(phy)
        scan.register_attack_addr(tab)
            
        self.l2_flush()
        #threads[self.victim_th].switch()
        return BP_CONTINUE
    #************************************
    #end
    #*************************************
    def global_end(self):
        self.setupBp.clock_end()
        self.changeBin()
        PRINT("FINISHED")
        self.m5end=LeaveGem5WhenExit()
        header=scan.print_top_score()
        self.setupBp.generateReport()
        print("m5out:",M5OUT_DIR())
        print("python generateAttack() to generate the attack")
        return BP_STOP
     


class NoneBPStep(StepBp):
    def __init__(self,thread,rand_min,rand_max):
        super(NoneBPStep,self).__init__()
        self.thread = thread
        scan.register_name("None")
        self._label="None"
        self.rand_min=rand_min
        self.rand_max=rand_max
        self.enabled=False
    def gen_step(self):
        self.step = random.randint(self.rand_min,self.rand_max)
    def schedule_next(self):
        self.gen_step()
        self.enabled=True
    def stop(self):
        self.enabled=False#disabling
        blocks=gdb_mem.dump_cache(DUMP_TARGET)
        scan_add_dump(self._label,blocks)
        scan.print_top_score()
        self.schedule_next()
        return False #Continue


    



class SetupBreakpoint (gdb.Breakpoint):  
    def __init__(self,spec,ini:IniFile):
        self._addr=str(gdb.decode_line(spec)[1][0].pc)
        self.ini=ini
        self._m5env=ini["m5env"]
        super(SetupBreakpoint,self).__init__("*"+self._addr)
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
        for c in FLUSH_CMDS:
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
        
            self.kep_bp_list=KEP_VictimScanBp.init_KEP_list(self.point_list,self.victim_elfi)
            self.firstBP=KEP_VictimScanBp.isolateStartBp(self.kep_bp_list)
            self.endBP=KEP_VictimScanBp.isolateEndBp(self.kep_bp_list)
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
        report_file="report.txt"
        about=open("about","r")
        #uart3=open("system.realview.uart3.device","r")
        about_txt=about.read()
        #terminal_txt=uart3.read()
        addons=""
        addons+="\n"+about_txt+"\n"
        addons+=f"\n Time in s: \n ROI_time={self.end_time-self.start_time}\n Run_time={self.end_time-GET_CONNECT_TIME()}\n"
        #addons+=terminal_txt+"\n"
        addons+=f"VICTIM_ELF={INI['general']['VICTIM_ELF']}\n"
        for g in globals().items():
            if type(g[1])!=type(gdb):
                if len(str(g[1]))>0 and str(g[1])[0]=="<":
                    break
                addons+=f"{g[0]} : {g[1]}\n"
        i=1
        while(os.path.exists(report_file)):
            report_file=f"report.txt.{i}.ignore"
            i+=1
        #renaming the last report file
        if os.path.exists("report.txt"):
            shutil.move("report.txt",report_file)

        scan.save_report("report.txt",addons,"label.csv")
        print("save report:","report.txt")
#function that setup tyhe first and the last BP (BP around the victim function)

    


    


INIT_GDB_GEM5()
CHANGE_CURRENT_ELF(OS_ELF)

#my_commands.TelnetHandler.open("system.terminal")


#*****************auto configure script***********************
print("Auto configure")
THREAD_COUNT=len(gdb.selected_inferior().threads())
INI=IniFile("gdb.ini")
INI.add_completing_prop("general","label","label.csv","path is relative to m5out subfolders",
                        check_lambda=lambda x:os.path.exists(x))
INI.add_completing_prop("general","DEMO_MODE","False","demo mode [y/n]",
                        check_lambda=lambda x: x in ["y", "n"],translate_lambda=lambda x:"true" if x=="y" else "false")
INI.add_completing_prop("general","VICTIM_ELF",HOST_ELF,"victim binary file",
                        check_lambda=lambda x:os.path.exists(x))
INI.add_completing_prop("general","VICTIM_TYPE","ta","victim type",
                        check_lambda=lambda x: x in ["ta","elf","linux"])
#m5env
INI.add_completing_prop("m5env","disable_attack",None,"disabling attack?[y/n]",
            check_lambda=lambda x: x in ["y", "n"],translate_lambda=lambda x:"true" if x=="y" else "false")

INI.add_completing_prop("m5env","attack_args","","attack args")
#victim_scan
INI.add_completing_prop("victim_scan","NONE_RAND_MIN",'80000',"rand max [int]",
      check_lambda=lambda x: x.isnumeric(),translate_lambda=lambda x:x)                  
INI.add_completing_prop("victim_scan","NONE_RAND_MAX",'800000',"rand min [int]",
       check_lambda=lambda x: x.isnumeric()and int(x)>=int(INI["victim_scan"]["NONE_RAND_MIN"]),translate_lambda=lambda x:x)    




INI.complete("general","DEMO_MODE")
INI.complete("m5env","disable_attack")
INI.complete("general","label")


INI.complete("victim_scan","NONE_RAND_MIN")
INI.complete("victim_scan","NONE_RAND_MAX")
print("RandomBP:",INI["victim_scan"]["NONE_RAND_MIN"],INI["victim_scan"]["NONE_RAND_MAX"])
if INI["general"]["DEMO_MODE"]=="true":
    INI["general"]("VICTIM_ELF")<<HOST_TA_ELF
    INI["general"]("VICTIM_TYPE")<<"ta"
INI.save("gdb.ini",True)
#monitor("fast")

setupBp=SetupBreakpoint("cpu_do_idle",INI)
StepBp._init_master_handler()
