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
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR
from ini_param import IniFile
import os
import shutil
import re
from vscan import DynamicVScan
from kep import KEP
from victim_scan_lib import KEP_BaseBp



first=None
scan=DynamicVScan()
scan.set_addr_printer(gdb_mem.my_addr_printer)

gdb.execute("set pagination off")




def PRINT(message):
    stars=['*']*os.get_terminal_size().columns
    s=(len(stars)-len(message))//2
    e=s+len(message)
    print(''.join(stars))
    print(''.join(stars[0:s])+message.upper()+''.join(stars[e:]))
    print(''.join(stars))


    
class KEP_Bp(KEP_BaseBp):
    def __init__ (self,kep:KEP,elfi,*args,**kwargs):
        super(KEP_Bp,self).__init__(kep,elfi)
    
    def create(self):
        if self.kep.isClassic():
            self.bp=self.new_bp(self.kep.pos,self.bp_stop)
        elif self.kep.isInfo():
            self.bp=self.new_bp(self.kep.pos,self.bp_stop)
        elif self.kep.isRandom():
            print("not implemented")
    def delay_create(self):
        if self.isDelayed() and self.isRestricted():
            delay=self.getDelay()
            self.delay_bp=self.new_step_bp(delay,self.delay_stop)
    def dump(self):
        print("dumping cache :",self.name())
        blocks=gdb_mem.dump_cache()
        scan.add_cache_block_dump(self.name(),blocks)
        for z in KEP.zoneList():
            #zone don't conflict with other label
            scan.add_cache_block_dump(z,blocks,ignore_conflict=True)
    def stop_bp(self):
        tic=self.getTick()
        print(">>>point",self.name(), "@",tic)
     
class VsLabelBp(BinIndpBP):
    def __init__ (self,label:Label,*args,**kwargs):
        """Breakpoint to acquire a cache dump around a specific line

        Args:
            label (str): name for the point
            time_length (int, optional): prevent multiple trigger 
            of the breakpoint with a time frame specified by time_length. Defaults to 0.
        """
        self._label=label
        self._pos=label.pos
        self.time_length=label.length
        self.delay=self._label.getDelay()
        if self._label.isClassicLabel():
            scan.register_name(label.getName())
        print("Breakpoint for :",self._label.__repr__())
        super (VsLabelBp, self).__init__(self._pos,INI["general"]["VICTIM_BIN"],*args,**kwargs)
        self.enabled=True
    @staticmethod
    def init_from_label(l:Label,symbol_offset=0):
        return VsLabelBp(l,symbol_offset=symbol_offset)
    def name(self):
        return self._label.getName()
    def pre_dump(self):
        print("pre_dumping cache :",self.name())
        self._dump_blocks=gdb_mem.dump_cache()
    def dump_diff(self):
        diff_block=[]
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache()
            for b in blocks:
                if not b in self._dump_blocks:
                    diff_block.append(b)
            scan.add_cache_block_dump(self.name(),diff_block)
    def dump_accumulate(self):
        #avoid delay label influence
        if hasattr(self,"_dump_blocks"):
            blocks=gdb_mem.dump_cache()
            for b in self._dump_blocks:
                if not b in blocks:
                    blocks.append(b)
            scan.add_cache_block_dump(self.name(),blocks)
    def dump(self):
        print("dumping cache :",self.name())
        blocks=gdb_mem.dump_cache()
        scan.add_cache_block_dump(self.name(),blocks)
        for z in Label.zoneList():
            #zone don't conflict with other label
            scan.add_cache_block_dump(z,blocks,ignore_conflict=True)
    def pre_scope_label(self):
        self.pre_dump()
        self.lbfin=VsLabelBp.LabelFinishBreakpoint(self)
    def label_stop(self,tic):
        if self.time_length>0:
            if hasattr(self,'last_tick'):
                if (tic-self.last_tick) <self.time_length:
                    return False
        print(">>>point",self.name(), "@",tic)
        if self.name()=="None":#if None classical dump
            self.dump()
        if self._label.isScopeLabel():
            self.dump_diff()
            monitor("flush")
        elif not self.delay >0:
            self.dump()
            monitor("flush")
        elif self._label.isDelayedLabel():#if delayed
            self.dump_accumulate()
            monitor("flush")
        elif self._label.isRestrictedLabel():
            self.dump_diff()
            monitor("flush")
        else:
            self.dump()
            monitor("flush")
        scan.print_top_score(3)
        if self.time_length>0:
            self.last_tick=tic
        return False 
    class DelayedLabel(StepBp):
        def __init__(self,delay,Bp):
            self.Bp=Bp
            th=gdb.selected_thread().num-1
            super(VsLabelBp.DelayedLabel,self).__init__(delay,th,True)
        def stop(self):
            self.enabled=False
            return self.Bp.main()
    class LabelFinishBreakpoint (gdb.FinishBreakpoint):
        def __init__(self, label_bp):
            self.label_bp=label_bp
            self.label_frame=gdb.selected_frame()
            self.abnormal=False
            super(VsLabelBp.LabelFinishBreakpoint,self).__init__(self.label_frame)
        def stop (self):
            return self.label_bp.main()
        def out_of_scope (self):
            self.abnormal=True
            return self.label_bp.main()
    def zone_stop(self):
        self._label.triggerZone()
        return False
    def main(self):
        self.changeBin()
        currtick=tick()
        if self._label.isZone() and self.name()!="None":
            return self.zone_stop()
        return self.label_stop(currtick)
    def stop(self):
        if self._label.isScopeLabel():
            self.pre_scope_label()
        elif self.delay>0 and self.name()!="None":
            self.pre_dump()
            self.delayBP=VsLabelBp.DelayedLabel(self.delay,self)
            return BP_CONTINUE
        else:
            return self.main()
        
     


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
        blocks=gdb_mem.dump_cache()
        scan.add_cache_block_dump(self._label,blocks)
        scan.print_top_score()
        self.schedule_next()
        return False #Continue


class FirstBreakpoint (BinIndpBP):
      def __init__(self,point_list,*args,**kwargs):
          self.point_list=point_list
          for p in point_list:
              if p.isGlobalStart():
                super(FirstBreakpoint,self).__init__(
                    p.pos,INI["general"]["VICTIM_BIN"],
                *args,**kwargs)
                break
          else:
              exit(1)
      def main(self):
        self.changeBin()
        self.victim_th=gdb.selected_thread().num-1
        PRINT("STARTING")
        gdb.execute("monitor slow")
        #v=gdb.execute("continue",to_string=True)
        #print(type(v),v)
        self.breakpoints=[]
        for p in self.point_list:
            if p.isClassicLabel() or p.isZone():
                self.breakpoints.append(VsLabelBp.init_from_label(p,self._symbol_offset))
        #None Breakpoint
        if  INI["victim_scan"]["NONE_RAND_MIN"]!=0 and INI["victim_scan"]["NONE_RAND_MAX"]!=0:
            self.none_bp=NoneBPStep(self.victim_th,
                int(INI["victim_scan"]["NONE_RAND_MIN"]),
                int(INI["victim_scan"]["NONE_RAND_MAX"]))
            self.none_bp.schedule_next()
        self.enabled=False
        with open("about","w+") as f:
            f.write(f"date:{datetime.datetime.now()}\n")
            f.write(f"cur_thread:{gdb.selected_thread().num}\n")
            threads=gdb.selected_inferior().threads()
            for t in threads:
                t.switch()
                fr=gdb.selected_frame()
                f.write(f"{t.num};{fr.function()},{fr.pc():x}\n")
        #register prime set: 
        tab=[]
        with open("system.realview.uart2.device") as f:
            for l in f.readlines():
                m=re.search("^prime@([a-f\w]+)=>phy=([a-f\w]+)",l)
                if m:
                    addr=m.group(1)
                    phy=m.group(2)
                    tab.append(phy)
        scan.register_attack_addr(tab)
            
        monitor("flush")
        return False
      def stop (self):
        return self.main()

class EndBreakpoint (BinIndpBP):
    def __init__(self,point_list,*args,**kwargs):
          self.point_list = point_list
          for p in point_list:
              if p.isGlobalEnd():
                super(EndBreakpoint,self).__init__(p.pos,INI["general"]["VICTIM_BIN"],*args,**kwargs)
                break
          else:
              exit(1)
    def stop (self):
        PRINT("FINISHED")
        self.m5end=LeaveGem5WhenExit()
        header=scan.print_top_score()
        with  open("system.realview.uart3.device","r") as uart3:
            print(uart3.read())
        generateReport()
        print("m5out:",M5OUT_DIR())
        print("python generateAttack() to generate the attack")
        #t=""
        #while t not in ["y","n"]:
        #    input("generate attack?[y/n]?")
        #if t=="y":
        #   generateAttack()
        ##monitor("exit:0")
        return True #stopping
    
    
class TAEntryBreakpoint(BinIndpBP):
    def __init__(self,point_list):
          self._point_list=point_list
          super(TAEntryBreakpoint,self).__init__("thread_enter_user_mode",TEE_ELF)
          self.enabled = True
    def main(self):
        try:
            thread=gdb.selected_thread().num-1
            frame= gdb.selected_frame()
            print("TA_init_fun:",frame.older().function().name,"th=",thread)
            if(frame.older().function().name != "user_ta_enter"):
                return BP_CONTINUE
            frame.older().select()
            print("entry_func:",hex(gdb.parse_and_eval("utc->uctx.entry_func")))
            self.enabled=False
        except:
            self.enabled=True
            return BP_CONTINUE
        self.compute_ta_offset()
        #instancing firt and last break point
        setup_BP(self,self._point_list,self._ta_offset)
        return BP_CONTINUE
    def compute_ta_offset(self):
        entry_func=int(gdb.parse_and_eval("utc->uctx.entry_func"))
        entry_ta=0
        with open(HOST_TA_ELF.replace(".elf",".map")) as f:
            for l in f.readlines():
                m=re.match(".+ (0x[a-f\d]+) +__ta_entry",l)
                if m:
                    entry_ta=int(m.group(1),16)
        self._ta_offset=entry_func-entry_ta         
        
    def stop(self):
        self.changeBin()
        return self.main()
    



class SetupBreakpoint (gdb.Breakpoint):  
    def __init__(self,spec,ini:IniFile):
        self._addr=str(gdb.decode_line(spec)[1][0].pc)
        self.ini=ini
        self._m5env=ini["m5env"]
        super(SetupBreakpoint,self).__init__("*"+self._addr)
    def apply_env(self):
        for k in self._m5env.keys():
          m5setenv(k,str(self._m5env[k]))
    def _victim_is_ta(self):
        elf=self.ini["general"]["VICTIM_BIN"]
        ta=elf.replace(".elf",".ta")
        return os.path.exists(ta)
    def stop(self):
        self.apply_env()
        self.label_csv=self.ini["general"]["label"]
        print(f"using local [{self.label_csv}]")
        while(not os.path.exists(self.label_csv)):
            input(f"<{self.label_csv}> missing. press enter")
            
        self.point_list=gen_label_list(self.label_csv)
        if self._victim_is_ta():
            self.bootstrapBP=TAEntryBreakpoint(self.point_list)
        else:
            setup_BP(self,self.point_list)
        self.enabled=False
        monitor("flush")
        #goFast()
        return False #continue

#function that setup tyhe first and the last BP (BP around the victim function)
def setup_BP(self,point_list,offset=0):
    self.firstBP=FirstBreakpoint(point_list,symbol_offset=offset)
    self.endBP=EndBreakpoint(point_list,symbol_offset=offset)

    

def generateReport():
    report_file="report.txt"
    about=open("about","r")
    uart3=open("system.realview.uart3.device","r")
    about_txt=about.read()
    terminal_txt=uart3.read()
    addons=""
    addons+="\n"+about_txt+"\n"
    addons+=terminal_txt+"\n"
    addons+=f"VICTIM_BIN={INI['general']['VICTIM_BIN']}\n"
    for g in globals().items():
        if type(g[1])!=type(gdb):
            if len(str(g[1]))>0 and str(g[1])[0]=="<":
                break
            addons+=f"{g[0]} : {g[1]}\n"
    i=1
    while(os.path.exists(report_file)):
        report_file=f"report{i}.txt"
        i+=1
    #renaming the last report file
    if os.path.exists("report.txt"):
        shutil.move("report.txt",report_file)
    
    scan.save_report("report.txt",addons,"label.csv")
    print("save report:","report.txt")
    


INIT_GDB_GEM5()
CHANGE_CURRENT_ELF(OS_ELF)

my_commands.TelnetHandler.open("system.terminal")


#*****************auto configure script***********************
print("Auto configure")
THREAD_COUNT=len(gdb.selected_inferior().threads())
INI=IniFile("gdb.ini")
INI.add_completing_prop("general","label","label.csv","path is relative to m5out subfolders",
                        check_lambda=lambda x:os.path.exists(x))
INI.add_completing_prop("general","DEMO_MODE","False","demo mode [y/n]",
                        check_lambda=lambda x: x in ["y", "n"],translate_lambda=lambda x:"true" if x=="y" else "false")
INI.add_completing_prop("general","VICTIM_BIN",TEE_ELF,"victim binary file",
                        check_lambda=lambda x:os.path.exists(x))

#m5env
INI.add_completing_prop("m5env","disable_attack",None,"disabling attack?[y/n]",
            check_lambda=lambda x: x in ["y", "n"],translate_lambda=lambda x:"true" if x=="y" else "false")
INI.add_completing_prop("m5env","victim_th",None,"victim thread [int:0-n]",
    check_lambda=lambda x: x in [str(a) for a in range(THREAD_COUNT)],translate_lambda=lambda x:x)
INI.add_completing_prop("m5env","attack_th",None,"attack thread?[int:0-n]",
    check_lambda=lambda x: x in [str(a) for a in range(THREAD_COUNT) if a!=INI["m5env"]["victim_thread"]],translate_lambda=lambda x:x)

INI.add_completing_prop("m5env","attack_args","","attack args")
INI.add_completing_prop("m5env","victim_args",'1024 "test-message"',"victim args")
#victim_scan
INI.add_completing_prop("victim_scan","NONE_RAND_MIN",'80000',"rand max [int]",
      check_lambda=lambda x: x.isnumeric(),translate_lambda=lambda x:x)                  
INI.add_completing_prop("victim_scan","NONE_RAND_MAX",'800000',"rand min [int]",
       check_lambda=lambda x: x.isnumeric()and int(x)>=int(INI["victim_scan"]["NONE_RAND_MIN"]),translate_lambda=lambda x:x)    
INI.add_completing_prop("victim_scan","scan_conflict","-50","score conflict",
       check_lambda=lambda x: x.isnumeric(),translate_lambda=lambda x:x)                     


INI.complete("general","DEMO_MODE")
INI.complete("m5env","disable_attack")
INI.complete("m5env","victim_th")
INI.complete("m5env","attack_th")
INI.complete("general","label")
if INI["m5env"]["disable_attack"]=="false":
    INI.complete("m5env","attack_thread")
else:
    INI["m5env"]["attack_thread"]="0" if INI["m5env"]["victim_thread"]=="1" else "1"
    INI["m5env"]["attack_args"]=""

INI.complete("victim_scan","NONE_RAND_MIN")
INI.complete("victim_scan","NONE_RAND_MAX")
print("RandomBP:",INI["victim_scan"]["NONE_RAND_MIN"],INI["victim_scan"]["NONE_RAND_MAX"])
if INI["general"]["DEMO_MODE"]:
    INI["general"]("VICTIM_BIN")<<HOST_TA_ELF
    INI["m5env"]["victim_args"]="-demo message-test"
INI.save("gdb.ini")
#monitor("fast")

setupBp=SetupBreakpoint("*0xffff800010001c04",INI)

