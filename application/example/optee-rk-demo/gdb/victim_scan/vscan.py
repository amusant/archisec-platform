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
FLUSH_L2_CMDS=["monitor exec:system.cpu_cluster[1].l2.memWriteback()",
"monitor exec:system.cpu_cluster[1].l2.memInvalidate()"]

TRACK_CMD="monitor exec:system.cpu_cluster[1].l2.tags.startTracking()"
FIN_TRACK_CMD="monitor exec:print(system.cpu_cluster[1].l2.tags.finishTracking())"
AUTOLOCK_MODE=True
if AUTOLOCK_MODE:
    FLUSH_L2_CMDS=["monitor exec:system.cpu_cluster[1].l2.memEvict()",        
    ]
FLUSH_L1_CMDS=[] 
VICTIM_THREAD=None

DROP_UNSECURE=True
TRACKER_MODE="n_hit"
L2_FLUSH=True
L1_FLUSH=True
TRACKER_ADD_ORIGIN=True
def PRINT(message):
    stars=['*']*os.get_terminal_size().columns
    s=(len(stars)-len(message))//2
    e=s+len(message)
    print(''.join(stars))
    print(''.join(stars[0:s])+message.upper()+''.join(stars[e:]))
    print(''.join(stars))

    
class KEP_VictimScanBp(KEP_BaseBp):
    _SegmentControl={}
    _tracker_original_state={}
    def __init__ (self,kep:KEP,elfi,*args,**kwargs):
        super(KEP_VictimScanBp,self).__init__(kep,elfi)

        self.TRACKER_MODE=TRACKER_MODE
        #for z in KEP.zoneList():
        #    #zone don't conflict with other label
        #    scan.add_kep_state_list(self.name(),state_list,ignore_conflict=True)
    #
    
    #SCAN DATA
    def scan_add_dump(self,name,dump):
        #scan.add_dump_info(dump)
        state_list=None
        if AUTOLOCK_MODE:
            state_list=n_hit_per_set(dump,DROP_UNSECURE)
        else:
            state_list=one_hit_per_set(dump,DROP_UNSECURE)
        if(name=="None"):
            scan.add_kep_state_list(name,state_list[0]+state_list[1])
        else:
            scan.add_kep_state_list(name,state_list[0])
            if len(state_list[1])>0:
                scan.add_kep_state_list("None",state_list[1])
    def scan_add_track(self,name,dump,orig_state):
        state_list=None
        print(self.TRACKER_MODE)
        state_list=tag_tracker_dump(dump,TRACKER_MODE,orig_state,DROP_UNSECURE,TRACKER_ADD_ORIGIN)
        for detectable_st,noisy_st in state_list:
            #None count as 2 seprate point
                scan.add_kep_state_list(name,detectable_st)
                if len(noisy_st)>0:
                    scan.add_kep_state_list("None",noisy_st)
    #Tracking
    def isTracking(self):
        for k in self._tracker_original_state:
            if self._tracker_original_state[k]!=None:
                return True
        return False 
    def startTracking(self,unknown=False):
        
        #Finishing all the tracker
        self.finishTrackingCurr(fill_unknown=False)
        
        name =self.name()
        if unknown:
            name=""#using an empty name
        self._tracker_original_state[name]=dump_cache(DUMP_TARGET)
        gdb.execute(TRACK_CMD)
    def finishTrackingName(self,name,cancel=False,fill_unknown=True):
        
        if name in self._tracker_original_state:
            dump=gdb.execute(FIN_TRACK_CMD, to_string=True)
            if not cancel:
                #if name="" it is a special name that mean that the exit name 
                # will determine to which class it belongs
                kep_name=self.name() if name=="" else name
                if name=="" and not fill_unknown:
                    #in this cases we are not autorized to fill unknown name
                    print("Automatically canceling pending unkownTracker")
                elif kep_name!="":
                    print("adding tracker with name",kep_name)
                    self.scan_add_track(kep_name,dump,self._tracker_original_state[name])
                else:
                    print("ILLEGAL UNKNOWTRACKER is finishing another unkownTracker")
            self._tracker_original_state[name]=None
    def finishTrackingCurr(self,cancel=False,fill_unknown=True):
        for k in self._tracker_original_state:
            if self._tracker_original_state[k]!=None:
                self.finishTrackingName(k,cancel,fill_unknown)
    def finishTracking(self):
        self.finishTrackingName(self.name())
    def trackerRename(self,name):
        if name in self._tracker_original_state:
            if self._tracker_original_state[name]!=None:
                #Prevent orriding an existing scan with the same name
                return
        #we can thus rename 
        l=list(self._tracker_original_state.keys())
        for k in l:
            if self._tracker_original_state[k]!=None:
                if k!=name:
                    print("renaming",k ,"to",name)
                    self._tracker_original_state[name]=self._tracker_original_state[k]
                    self._tracker_original_state[k]=None
                
    #DUMP
    def dump(self):
        print("dumping cache :",self.name())
        dump=dump_cache(DUMP_TARGET)
        self.scan_add_dump(self.name(),dump)
    def dump_diff(self):
        diff_block=[]
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(DUMP_TARGET)
            for b in blocks:
                if not b in self._dump_blocks:
                    diff_block.append(b)
            #Not processing differential dump
            self.scan_add_dump(self.name(),diff_block)
    def dump_accumulate(self):
        #avoid delay label influence
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache(DUMP_TARGET)
            for b in self._dump_blocks:
                if not b in blocks:
                    blocks.append(b)
            self.scan_add_dump(self.name(),blocks)
    def pre_dump(self):
        print("pre_dumping cache :",self.name())
        self._dump_blocks=gdb_mem.dump_cache(DUMP_TARGET)
    def dump_none(self):
        print("dumping cache :","None")
        blocks=dump_cache(DUMP_TARGET)
        self.scan_add_dump("None",blocks)
    def caches_flush(self):
        """
        When  to  flush:
            -When the next BP is ponctual
            -When dumping (for None it generally not needed)
        AUTOLOCK flush is special 
            (it only simulate an attacker eviction power)
        """
        if L1_FLUSH:
            self.l1_flush()
        if L2_FLUSH:
            self.l2_flush()
    def l1_flush(self):
        print("L1 FLUSH")
        for c in FLUSH_L1_CMDS:
            gdb.execute(c)
    def l2_flush(self):
        print("L2 FLUSH")
        for c in FLUSH_L2_CMDS:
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
        self.report_state()
        if self.getLength()>0:
            self.last_tick=tic
        self.resume_message()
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
            FLUSH_L1_CMDS.append(Cd)
            FLUSH_L1_CMDS.append(Ci)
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
            
        self.caches_flush()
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
        self.scan_add_dump(self._label,blocks)
        scan.print_top_score()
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
        for c in FLUSH_L2_CMDS:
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
        addons+=f"VICTIM_ELF={INI['general']['VICTIM_ELF']}\n"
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
INI.add_completing_prop("general","VICTIM_ELF",HOST_ELF,"victim binary file",
                        check_lambda=lambda x:os.path.exists(x))
INI.add_completing_prop("general","VICTIM_TYPE","ta","victim type",
                        check_lambda=lambda x: x in ["ta","elf","linux"])
#m5env
INI.add_completing_prop("m5env","disable_attack",None,"disabling attack?[true/false]")

INI.add_completing_prop("m5env","attack_args","","attack args")
#victim_scan
INI.add_completing_prop("victim_scan","NONE_RAND_MIN",'80000',"rand max [int]",
      check_lambda=lambda x: x.isnumeric(),translate_lambda=lambda x:x)                  
INI.add_completing_prop("victim_scan","NONE_RAND_MAX",'800000',"rand min [int]",
       check_lambda=lambda x: x.isnumeric()and int(x)>=int(INI["victim_scan"]["NONE_RAND_MIN"]),translate_lambda=lambda x:x)    




INI.complete("general","label")


INI.complete("victim_scan","NONE_RAND_MIN")
INI.complete("victim_scan","NONE_RAND_MAX")
print("RandomBP:",INI["victim_scan"]["NONE_RAND_MIN"],INI["victim_scan"]["NONE_RAND_MAX"])
if INI["general"]("DEMO_MODE").flag():
    INI["general"]("VICTIM_ELF")<<HOST_TA_ELF
    INI["general"]("VICTIM_TYPE")<<"ta"

#monitor("fast")


TRACKER_MODE=INI["victim_scan"]["TRACKER_MODE"]
TRACKER_ADD_ORIGIN=(INI["victim_scan"]("TRACKER_ADD_ORIGIN").flag(True))
L2_FLUSH=(INI["victim_scan"]("L2_FLUSH").flag())
L1_FLUSH=(INI["victim_scan"]("L1_FLUSH").flag())

scan.score_value["none"]=float(INI["victim_scan"]["SCORE_NONE"])
scan.score_value["kep"]=float(INI["victim_scan"]["SCORE_KEP"])
scan.score_value["conflict"]=float(INI["victim_scan"]["SCORE_CONFLICT"])
scan.report_count["noise"]=INI["victim_scan"]("REPORT_NOISE_SETS").int()

INI.save("gdb.ini",True)
setupBp=SetupBreakpoint("cpu_do_idle",INI)
saveReportCmd(setupBp.generateReport)
my_commands.SimpleCommand("vscanReport",setupBp.generateReport)
StepBp._init_master_handler()
