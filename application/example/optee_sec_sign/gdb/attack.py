#This file have to be imported inside gdb 
import os
import sys
import gdb
import re
import traceback
sys.path.append("../../gdb")
sys.path.append("../../gdb/tools/")
sys.path.append("../../gdb/gdb_tools/")
from my_commands import *
from label import Label,gen_label_list
import random
import datetime
from binary_inv import *
from tools import *
import shutil


first=None
NEXTI_ADDRESS=0
ATTACK_THREAD=0


LABEL_CSV="../../gdb/label.csv"
ATTACK_BIN="../../bin/attack"
VICTIM_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
TEE_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
TA_BIN="../../bin/a734eed9-d6a1-4244-aa50-7c99719e7b7b.elf"

ATTACK_GENERATED_SRC="../../src/attack/generated/core.cpp"
REPORT_TXT="report.txt"
OS_BIN="../../../../lib/optee_tf-a/linux/vmlinux"

gdb.execute("set pagination off")

def gdb_continue():
    gdb.execute("continue")

def monitor(fun,to_string=False):
    return gdb.execute("monitor "+fun,to_string=to_string)


def goSlow():
    monitor("slow")
    
def goFast():
    monitor("fast")
    pass
    



class LabelBp(BinIndpBP):
    def __init__(self,label:Label,output_file,pmccntr_thread,victim_bin=VICTIM_BIN,sym_offset=0):
        self._label=label
        self._time_length=label.length
        self._output_file=output_file
        self._pmccntr_thread=pmccntr_thread
        self._additional_ctx=[]
        
        super(LabelBp, self).__init__(label.pos,victim_bin,symbol_offset=sym_offset)
        self.enabled =True
    @staticmethod
    def init_from_label(l:Label,output_file,pmccntr_thread,sym_offset):
        point=LabelBp(l,output_file,pmccntr_thread,sym_offset=sym_offset)
        for i in l.info:
            point.register_additional_ctx(i)
        return point
    def getName(self):
        if self._label.isZone():
            return self._label.getName()
        else:
            return Label.taintName(self._label.getName())
    def register_additional_ctx(self,var):
        self._additional_ctx.append(var)
    def id_str(self):
        pmc=monitor("PMCCNTR:0,"+str(self._pmccntr_thread),to_string=True)
        id_str=""
        if self._label.isSpecial():
            id_str+="#"
        elif self._label.isZone():
            id_str+="§"
        else:
            id_str+=">"
        id_str+=f"{self.getName()}@{pmc}"
        return id_str
    def trigger_label(self):
        id_str=self.id_str()
        print(id_str)
        with open(self._output_file,'a') as f:
            f.write(id_str+"\n")
            for v in self._additional_ctx:
                try:
                    value=gdb.parse_and_eval(v)
                    f.write(f"\t-{v}={str(value)}\n")
                except:
                    pass
    def stop(self):
        self.changeBin()
        t=tick()
        if hasattr(self, "last_tick"):
            if(t-self.last_tick<self._time_length):
                return BP_CONTINUE
        self.trigger_label()
        if self._label.isZone():
            self._label.triggerZone()
        self.last_tick=t
        return BP_CONTINUE
    
class InfoBp( BinIndpBP):
    def __init__(self,label:Label,victim_bin=VICTIM_BIN,sym_offset=0):
        self._label = label
        self._info=label.getName()
        super(InfoBp,self).__init__(label.pos,victim_bin,symbol_offset=sym_offset)
        self.enable=True
    def stop(self):
        self.changeBin()
        value=str(gdb.parse_and_eval(self._info))
        print(f"?:{self._info}:{value}")
    @staticmethod
    def init_from_label(l:Label,sym_offset):
        point=InfoBp(l.pos,l.name,sym_offset)
        return point



class FirsAttackBreakpoint(BinIndpBP):
    def __init__(self,spec):
          super(FirsAttackBreakpoint,self).__init__(spec,ATTACK_BIN)
          
          self.enabled = True
    def stop(self):
        self.changeBin()
        global ATTACK_THREAD
        self.enabled=False
        ATTACK_THREAD=gdb.selected_thread().num-1
        frame= gdb.selected_frame()
        print("attack thread:",ATTACK_THREAD)
        #self.dynamic_extract=DynamicExtractBP("dynamic.log")
        goSlow()
        return BP_CONTINUE


class DynamicExtractBP(BinIndpBP):
    def __init__(self,file):
        self.file=file
        self._pos="_Z19PpTask_probe_victimP8PpTask_SP10PpVictim_S"
        super(DynamicExtractBP,self).__init__(
            self._pos,ATTACK_BIN,pc_offset=4)
    def generate_out_str(self):
        gdb.selected_frame().older().select()
        ty=gdb.lookup_type ("PpSynResult_S").pointer()
        array=gdb.parse_and_eval("array._M_elems");
        i=int(gdb.parse_and_eval("$x27")-30)
        out=""
        if i>=0:
            v=array[i]["set_alloc"].address.reinterpret_cast(ty).dereference()
            v.fetch_lazy()
            if v["victim_addr"]==0:
                print("error")
            out=f'[{i}]{int(v["victim_addr"]):x}:[{str(v["start"])},{str(v["end"])}]>m={str(v["max"])},av={str(v["average"])},sec={str(v["sec_max"])};'
        gdb.selected_frame().newer().select()
        return out;
    def stop(self):
        self.changeBin()
        out=self.generate_out_str()
        print(out,end='\n')
        with open(self.file,"a") as f:
            f.write(out+"\n")
        return BP_CONTINUE
        return BP_STOP
class FirstBreakpoint (BinIndpBP):
      def __init__(self,csv_file,output_file,*args,victim_bin=VICTIM_BIN,sym_offset=0,**kwargs):
          self.point_list=gen_label_list(csv_file)
          self.output_file=output_file
          self.attack_point=[]
          self.info_point=[]
          self.symbol_offset=sym_offset
          self.victim_bin=victim_bin
          for p in self.point_list:
             if p.isGlobalStart():
                super(FirstBreakpoint,self).__init__(
                    p.pos,victim_bin,symbol_offset=sym_offset,*args,**kwargs)
                break
          else:
              exit(1)
      def main(self):
        global ATTACK_THREAD
        goSlow()
        with open(self.output_file, "w+") as f:
            f.write(f"{str(datetime.datetime.now())}\n")
        print("auto attack process")
        for l in self.point_list:
            if l.isClassicLabel() or l.isSpecial() or l.isZone():
                if l.getName()!="None":
                    self.attack_point.append(LabelBp(l,self.output_file,ATTACK_THREAD,self.victim_bin,self.symbol_offset))
            if l.isInfo():
                self.info_point.append(InfoBp(l,self.victim_bin,self.symbol_offset))
                
        print("main addr:",self._addr)
        #self.dynamic_extract=DynamicExtractBP("dynamic.log")
        self.enabled=False
        return BP_CONTINUE
      def stop (self):
        self.changeBin()
        try:
            return self.main()
        except BaseException as e:
            print(e)
            traceback.print_exc(file=sys.stdout)
            return BP_STOP
      def disable_all(self):
          self.enabled=False
          for b in self.attack_point:
              b.enabled=False
          for b in self.info_point:
              b.enabled=False
        

class TAEntryBreakpoint(BinIndpBP):
    def __init__(self,args):
          super(TAEntryBreakpoint,self).__init__("thread_enter_user_mode",TEE_BIN)
          self.enabled = True
          self.args=args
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
        try:
            thread=gdb.selected_thread().num-1
            frame= gdb.selected_frame()
            print("TA_init_fun:",frame.older().function().name,"th=",thread)
            if(frame.older().function().name != "user_ta_enter"):
                return BP_CONTINUE
            frame.older().select()
            print("entry_func:",gdb.parse_and_eval("utc->uctx.entry_func"))
            self.enabled=False
        except:
            self.enabled=True
            return BP_CONTINUE
        self.compute_ta_offset()
        return self.main(self.args)
    #*************************************************
    #MAIN
    def main(self,args):
            #instancing firt and last break point
        setup_vicBP(self,self.args,self._ta_offset)
        return BP_CONTINUE

class EndBreakpoint (BinIndpBP):
    def __init__(self,spec,firstBP:FirstBreakpoint,*args,**kwargs):
        self.firstBP=firstBP
        super(EndBreakpoint,self).__init__(spec,ATTACK_BIN,*args,**kwargs)
    def stop (self):
        self.changeBin()
        self.firstBP.disable_all()
        self.enabled=False
        goFast()
        #output_pp()
        return BP_CONTINUE


class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.victim_bin=VICTIM_BIN
        with open(REPORT_TXT,"r") as f:
            for l in f.readlines():
                m=re.search("victim on thread (.+)",l)
                if m:
                    self.victim_th=int(m.group(1),16)if m.group(1)[0:2]=="0x" else int(m.group(1))
                m=re.search("attack on thread (.+)",l)
                if m:
                    self.attack_th=int(m.group(1),16)if m.group(1)[0:2]=="0x" else int(m.group(1))
                m=re.search("top_victims=(.+)",l)
                if m:
                    self.attack_arg=" ".join(re.sub("\'|\[|\]| ","",str(m.group(1))).split(','))
                m=re.search("^victim_args='(.+)'$",l)
                if m:
                    self.victim_arg=m.group(1)
                m=re.search("^VICTIM_BIN=(.+)$",l)
                if m:
                    self.victim_bin=m.group(1)
                
        super(SetupBreakpoint,self).__init__(spec,"")
        
    def stop(self):
        self.changeBin()
        
        self.enabled=False
        m5setenv("attack_th",self.attack_th)
        m5setenv("victim_th",self.victim_th)
        m5setenv("attack_args",self.attack_arg)
        m5setenv("victim_args",self.victim_arg)
        #shutil.copy(ATTACK_GENERATED_SRC,"core.cpp")
        self.attack_bp=FirsAttackBreakpoint("attack_loop")
        if self.victim_bin==TA_BIN:
            self.bootstrapBP=TAEntryBreakpoint(self.victim_bin)
        else:
            setup_vicBP(self,self.victim_bin,0)
        monitor("flush")
        #goFast()
        return BP_CONTINUE

def setup_vicBP(self,victim_bin,offset=0):
    self.first=FirstBreakpoint(LABEL_CSV,"attack_gdb.log",victim_bin=victim_bin,sym_offset=offset) 
    #EndBreakpoint is in attack
    self.end=EndBreakpoint("output_function",self.first)


#gdb.events.stop.connect(event_handler)

gdb.execute("set pagination off")
gdb.execute("set max-value-size unlimited")


gdb.execute("symbol-file")
gdb.execute("symbol-file "+OS_BIN)



M5OUT_DIR=m5out()
os.chdir(M5OUT_DIR)
print("gem5:",M5OUT_DIR)
print("attack.py:",os.getcwd())
t=""
try:
    while( not os.path.exists("../"+t+"/report.txt")):
        t=input("import victim_scan result:")
    vscan_path="../"+t+"/"
    shutil.copy(vscan_path+"report.txt","report.txt")
    shutil.copy(vscan_path+"label.csv","label.csv")
except:
    print("using report.txt and label.csv from",os.getcwd())

if os.path.exists("label.csv"):
    LABEL_CSV="label.csv"
TelnetHandler.open("system.terminal")
setupBp=SetupBreakpoint("*0xffff800010001c04")
#first.main()
#disabling attack