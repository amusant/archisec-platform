#This file have to be imported inside gdb 
import gdb
sys.path.append("../../gdb")
sys.path.append("../../gdb/tools/")
sys.path.append("../../gdb/gdb_tools/")
sys.path.append("../../scripts/leak/")
from generate_core import generate,VictimAddr,gen_file,nullified_gen_file
import my_commands
from tools import*
import sys
import random
import datetime
import os
import shutil
import re
from vscan import DynamicVScan
from label import Label,gen_label_list,get_GlobalStart

M5OUT_DIR=""

TEE_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
OS_BIN="../../../../lib/optee_tf-a/linux/vmlinux"
TA_BIN="../../bin/a734eed9-d6a1-4244-aa50-7c99719e7b7b.elf"

ATTACK_BIN="../../bin/attack"

VICTIM_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"




LABEL_CSV="../../gdb/label.csv"

ATTACK_GENERATED_SRC="../../src/attack/generated/core.cpp"
def my_addr_printer(addr):
    return addr + ":" + gdb.execute("info symbol "+addr,to_string=True).strip("\n")


first=None
scan=DynamicVScan()
scan.set_addr_printer(my_addr_printer)

gdb.execute("set pagination off")




def dump_cache():
    """dump cache

    Args:
        cache entry example:
            Addr: 0x80f80080, Block: state: 6 (E) writable: 1 readable: 1 dirty: 0 prefetched: 0 | tag: 0x80f8 secure: 0 valid: 1 | set: 0x2 way: 0x1
    """
    out=gdb.execute("monitor dumpCacheRaw:0,l2",to_string=True)
    time=gdb.execute("monitor tick",to_string=True)
    
    blocks=[]
    for l in out.split("\n"):
            m=re.search("^\tAddr: (0x[a-f|\d]*).+ set: (0x[a-f|\d]*) way: (0x[a-f|\d]*)",l)
            if m:
                blocks.append((m.group(1),m.group(2),m.group(3)))
    return blocks
    

        
class VsLabelBp(BinIndpBP):
    def __init__ (self,label:Label,*args,time_length=0,**kwargs):
        """Breakpoint to acquire a cache dump around a specific line

        Args:
            label (str): name for the point
            time_length (int, optional): prevent multiple trigger 
            of the breakpoint with a time frame specified by time_length. Defaults to 0.
        """
        self._label=label
        self._pos=label.pos
        self.time_length=label.length
        if self._label.isLabel():
            scan.register_name(label.getName())
        super (VsLabelBp, self).__init__(self._pos,VICTIM_BIN,*args,**kwargs)
        self.enabled=True
    @staticmethod
    def init_from_label(l:Label,symbol_offset=0):
        return VsLabelBp(l,symbol_offset=symbol_offset)
    def name(self):
        return self._label.getName()
    def dump(self):
        print("duming cache :",self.name())
        blocks=dump_cache()
        scan.add_cache_block_dump(self.name(),blocks)
        for z in Label.zoneList():
            #zone don't conflict with other label
            scan.add_cache_block_dump(z,blocks,ignore_conflict=True)
        
    def label_stop(self,tic):
        if self.time_length>0:
            if hasattr(self,'last_tick'):
                if (tic-self.last_tick) <self.time_length:
                    return False
        print(">>>point",self._label.getName(), "@",tic)  
        self.dump()
        monitor("flush")
        scan.print_top_score(1)
        if self.time_length>0:
            self.last_tick=tic
        return False 
    
    def zone_stop(self):
        self._label.triggerZone()
        return False
    def stop(self):
        self.changeBin()
        currtick=tick()
        if self._label.isZone():
            return self.zone_stop()
        return self.label_stop(currtick)
     

   
class NoneBPStep:
    def __init__(self,rand_min,rand_max):
        scan.register_name("None")
        self._label="None"
        self.rand_min=rand_min
        self.rand_max=rand_max
        self.register_handler()
    def schedule_next(self):
        i=random.randint(self.rand_min,self.rand_max)
        th=gdb.selected_thread().num-1
        monitor(f"step:{th},{i}")
    def hup_handler(self):
        blocks=dump_cache()
        scan.add_cache_block_dump(self._label,blocks)
        scan.print_top_score()
        #monitor("flush")
        self.schedule_next()
    def register_handler(self):
        def stop_handler(event):
            try:
                if hasattr(event,"stop_signal"):
                    print(type(event),event,event.stop_signal)
                    if event.stop_signal == "SIGHUP": #HUP
                        self.hup_handler()
                        gdb.post_event(Executor("c"))
                else:
                    print(type(event),event)
            except Exception as e:
                print(e)

        gdb.events.stop.connect(stop_handler)



class FirstBreakpoint (BinIndpBP):
      def __init__(self,point_list,*args,**kwargs):
          self.point_list=point_list
          for p in point_list:
              if p.isGlobalStart():
                super(FirstBreakpoint,self).__init__(p.pos,VICTIM_BIN,*args,**kwargs)
                break
          else:
              exit(1)
      def main(self):
        self.changeBin()
        print("***********************************************************************")
        print("********************************STARTING*******************************")
        print("***********************************************************************")
        gdb.execute("monitor slow")
        #v=gdb.execute("continue",to_string=True)
        #print(type(v),v)
        self.breakpoints=[]
        for p in self.point_list:
            if p.isLabel() or p.isZone():
                self.breakpoints.append(VsLabelBp.init_from_label(p,self._symbol_offset))
        #None Breakpoint
        self.none_bp=NoneBPStep(80000,800000)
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

def generateAttack():
    about=open("about","r")
    uart3=open("system.realview.uart3.device","r")
    victims=scan.export_top_victims()
    header=scan.export_info(3,3)
    victims=[VictimAddr(v) for v in victims]
    
    about_txt=about.read()
    terminal_txt=uart3.read()
    header=header+"\n"+about_txt+"\n"+terminal_txt
    gen_file(ATTACK_GENERATED_SRC,victims,header)
def generateReport():
    report_file="report.txt"
    about=open("about","r")
    uart3=open("system.realview.uart3.device","r")
    about_txt=about.read()
    terminal_txt=uart3.read()
    addons="\n"+about_txt+"\n"+terminal_txt
    i=1
    while(os.path.exists(report_file)):
        report_file=f"report{i}.txt"
        i+=1
    scan.save_report(report_file,addons,"label.csv")
    print("save report:",report_file)
class EndBreakpoint (BinIndpBP):
    def __init__(self,point_list,*args,**kwargs):
          self.point_list = point_list
          for p in point_list:
              if p.isGlobalEnd():
                super(EndBreakpoint,self).__init__(p.pos,VICTIM_BIN,*args,**kwargs)
                break
          else:
              exit(1)
    def stop (self):
        print("***********************************************************************")
        print("********************************FINISHED*******************************")
        print("***********************************************************************")
        header=scan.print_top_score()
        with  open("system.realview.uart3.device","r") as uart3:
            print(uart3.read())
        generateReport()
        print("m5out:",M5OUT_DIR)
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
          super(TAEntryBreakpoint,self).__init__("thread_enter_user_mode",TEE_BIN)
          self.enabled = True
    def main(self):
        try:
            thread=gdb.selected_thread().num-1
            frame= gdb.selected_frame()
            print("current thread:",thread)
            print(frame.older().function().name)
            if(frame.older().function().name != "user_ta_enter"):
                return BP_CONTINUE
            frame.older().select()
            print("entry_func:",gdb.parse_and_eval("utc->uctx.entry_func"))
            self.enabled=False
        except:
            self.enabled=True
            return BP_CONTINUE
        self.compute_ta_offset()
        #instancing firt and last break point
        self.firstBP=FirstBreakpoint(self._point_list,symbol_offset=self._ta_offset)
        self.endBP=EndBreakpoint(self._point_list,symbol_offset=self._ta_offset)
        return BP_CONTINUE
    def compute_ta_offset(self):
        entry_func=int(gdb.parse_and_eval("utc->uctx.entry_func"))
        entry_ta=0
        with open(TA_BIN.replace(".elf",".map")) as f:
            for l in f.readlines():
                m=re.match(".+ (0x[a-f\d]+) +__ta_entry",l)
                if m:
                    entry_ta=int(m.group(1),16)
        self._ta_offset=entry_func-entry_ta         
        
    def stop(self):
        self.changeBin()
        return self.main()
class SetupBreakpoint (gdb.Breakpoint):  
    def __init__(self,spec,attack_th=1,victim_th=2,victims=[]):
        self._addr=str(gdb.decode_line(spec)[1][0].pc)
        self.attack_th=attack_th
        self.victim_th=victim_th
        self.victims=victims
        self._victim_is_ta=False
        self._m5env={"attack_args":"", "victim_args":'1024 "test-message"'}
        super(SetupBreakpoint,self).__init__("*"+self._addr)
    def apply_env(self):
        for k in self._m5env.keys():
          m5setenv(k,str(self._m5env[k]))
    def stop(self):
        self._m5env["attack_th"]=self.attack_th
        self._m5env["victim_th"]=self.victim_th
        if type(self.victims)==str:
            self._m5env["attack_args"]="-null "+self.victims
        elif len(self.victims)>0:
            self._m5env["attack_args"]=" ".join(self.victims)
            
        self.apply_env()
        print(f"using local {LABEL_CSV}")
        while(not os.path.exists(LABEL_CSV)):
            input(f"{LABEL_CSV} missing. press enter")
            
        self.point_list=gen_label_list(LABEL_CSV)
        if self._victim_is_ta:
            self.bootstrapBP=TAEntryBreakpoint(self.point_list)
        else:
            self.first=FirstBreakpoint(self.point_list)
            self.end=EndBreakpoint(self.point_list)
        self.enabled=False
        monitor("flush")
        #goFast()
        return False #continue



    
#gdb.events.stop.connect(stop_handler)



#none_bp=NoneBPStep(10,20)
#none_bp.schedule_next()
#first.main()
gdb.execute("set pagination off")
gdb.execute("set max-value-size unlimited")

gdb.execute("symbol-file")
gdb.execute("symbol-file "+OS_BIN)

M5OUT_DIR=m5out()
os.chdir(M5OUT_DIR)
print("victim_scan.py:",os.getcwd())
print("gem5:",M5OUT_DIR)
my_commands.TelnetHandler.open("system.terminal")
print("Auto configure")
th_count=len(gdb.selected_inferior().threads())
victims=[]
t=""
attack_th=1
victim_th=2
disable_attack=False
demo=False
try:
    while t not in ["l","x"]:
        t=input("label.csv local or extern?[l/x]")
    if t == "x":
        print("copying label.csv locally...")
        shutil.copy(LABEL_CSV,"label.csv")
        LABEL_CSV="label.csv"   
except KeyboardInterrupt:
    print("entering demo mode")
    demo=True
    VICTIM_BIN=TA_BIN
    LABEL_CSV="label.csv"#enforcing local

#thread and disable attack
while t not in ["y","n"]:
    t=input("disabling attack?[y/n]:")
if t=="y":
    disable_attack=True
t=""
while t=="" or (attack_th==victim_th and not disable_attack):
    if t!="":
        print("attack_th can't not be the same as victim_th")
    t=""
    if not disable_attack:
        t=""
        while not t.isnumeric():
            t=input(f"attack thread?[0-{th_count-1}]")
            if t=="":
                t=str(attack_th)
            if t.isnumeric(): 
                if int(t)<0 or int(t)>=th_count:
                    t=""
        attack_th=int(t)

    t=""
    while not t.isnumeric():
        t=input(f"victim thread?[0-{th_count-1}]")
        if t=="":
            t=str(victim_th)
        if t.isnumeric(): 
                if int(t)<0 or int(t)>=th_count:
                    t=""
    victim_th=int(t)

while(attack_th==victim_th):
    attack_th+=1
    if(attack_th>=th_count):
        attack_th=0
setupBp=SetupBreakpoint("*0xffff800010001c04",attack_th,victim_th,victims)
if disable_attack:
    
    setupBp._m5env["disable_attack"]="true"
if demo:
    setupBp._m5env["victim_args"]="-demo message-test"
    setupBp._victim_is_ta=True
"""
t=""
while t not in ["y","n"]:
    t=input("fake none attack?[y/n]:")
if t=="y":
    pass
    #we only trying a random point in attack (the result should be not correlated with anything)
    #this result can be automatically add to an attack (no modification in the usable code)
"""



#disabling attack