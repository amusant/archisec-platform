#This file have to be imported inside gdb 
import os
import sys
import gdb
import re
sys.path.append("../../gdb")
from my_commands import *
from label import Label,gen_label_list
import random
import datetime
from tools import *
import shutil


first=None
NEXTI_ADDRESS=0
ATTACK_THREAD=0


ATTACK_BIN="../../bin/attack"
VICTIM_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
ATTACK_GENERATED_SRC="../../src/attack/generated/core.cpp"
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
    def __init__(self, label,pos,length,output_file,pmccntr_thread):
        self._label=label
        self._time_length=length
        self._output_file=output_file
        self._pmccntr_thread=pmccntr_thread
        self._additional_ctx=[]
        
        super(LabelBp, self).__init__(pos,VICTIM_BIN)
        self.enabled =True
        self.special=False
    @staticmethod
    def init_from_label(l:Label,output_file,pmccntr_thread):
        point=LabelBp(l.name,l.pos,l.length,output_file,pmccntr_thread)
        point.special=l.isSpecial()
        for i in l.info:
            point.register_additional_ctx(i)
            
        return point
    def register_additional_ctx(self,var):
        self._additional_ctx.append(var)
    def trigger_label(self):
        pmc=monitor("PMCCNTR:0,"+str(self._pmccntr_thread),to_string=True)
        id_str=f"#{self._label}@{pmc}" if self.special else f">{self._label}@{pmc}"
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
        self.last_tick=t
        return BP_CONTINUE
    
class InfoBp( BinIndpBP):
    def __init__(self,pos,info_var):
        self._info=info_var
        super(InfoBp,self).__init__(pos,VICTIM_BIN)
        self.enable=True
    def stop(self):
        self.changeBin()
        value=str(gdb.parse_and_eval(self._info))
        print(f"?:{self._info}:{value}")
    @staticmethod
    def init_from_label(l:Label):
        point=InfoBp(l.pos,l.name)
        return point

class NextIBP(gdb.Breakpoint):
    UNIQUE_ENTRY=None
    @classmethod
    def register(cls,this):
        NextIBP.UNIQUE_ENTRY=this
    @classmethod
    def enable(cls):
        NextIBP.UNIQUE_ENTRY.enabled=True
    @classmethod
    def init(cls,addr):
        NextIBP(addr)
    def __init__(self,addr):
        NextIBP.register(self)
        super(NextIBP,self).__init__("*"+self._addr)
        self.enabled=False
    def stop(self):
        frame= gdb.selected_frame()
        i=str(frame.read_register("x27"))
        print("i=>",i)
        self.enabled=False
        return BP_CONTINUE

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
      def __init__(self,csv_file,output_file,*args,**kwargs):
          self.point_list=gen_label_list(csv_file)
          self.output_file=output_file
          self.attack_point=[]
          self.info_point=[]
          for p in self.point_list:
             if p.isGlobalStart():
                super(FirstBreakpoint,self).__init__(
                    p.pos,VICTIM_BIN,*args,**kwargs)
                break
          else:
              exit(1)
      def main(self):
        global ATTACK_THREAD
        goSlow()
        with open(self.output_file, "w+") as f:
            f.write(f"{str(datetime.datetime.now())}\n")
        print("auto attack process")
        #NextIBP.init(NEXTI_ADDRESS)
        for l in self.point_list:
            if l.isLabel() or l.isSpecial():
                self.attack_point.append(LabelBp.init_from_label(l,self.output_file,ATTACK_THREAD))
            if l.isInfo():
                self.info_point.append(InfoBp.init_from_label(l))
                
        print("main addr:",self._addr)
        #self.dynamic_extract=DynamicExtractBP("dynamic.log")
        self.enabled=False
        return BP_CONTINUE
      def stop (self):
        self.changeBin()
        return self.main()
      def disable_all(self):
          self.enabled=False
          for b in self.attack_point:
              b.enabled=False
          for b in self.info_point:
              b.enabled=False
        

def print_pp_Result(value,j,file):
    file.write(f'[{j}]{int(value["victim_addr"]):x}:[{str(value["start"])},{str(value["end"])}]>m={str(value["max"])},av={str(value["average"])},sec={str(value["sec_max"])};\n')
def output_pp():
    gdb.execute("delete breakpoints")
    gdb.execute("set logging off")
    gdb.execute("symbol-file")
    gdb.execute("symbol-file "+ATTACK_BIN)
    last_i=gdb.parse_and_eval("last_i")
    last_i=int(str(last_i))
    print("extracting cache sample:",last_i)
    tab=gdb.parse_and_eval("array._M_elems")
    with open("cache_timing","w") as file:
        for i in range(0,last_i):
            print(i,"/",last_i,end='\033[K\r')
            v=gdb.parse_and_eval("*reinterpret_cast<PpSynResult_S*>(&array._M_elems["+str(i)+"].set_alloc[0])")
            #v=tab[i]["set_alloc"][0].address.reinterpret_cast()
            if v["victim_addr"]=="0":
                print("error @",i)
            file.write(f'[{i}]{int(v["victim_addr"]):x}:[{str(v["start"])},{str(v["end"])}]>m={str(v["max"])},av={str(v["average"])},sec={str(v["sec_max"])};\n')
    print("\n",end='')
    gdb.execute("monitor exit:0;")
class EndBreakpoint (BinIndpBP):
    def __init__(self,spec,firstBP:FirstBreakpoint,*args,**kwargs):
        self.firstBP=firstBP
        super(EndBreakpoint,self).__init__(spec,ATTACK_BIN,*args,**kwargs)
    def stop (self):
        self.changeBin()
        shutil.copy(ATTACK_GENERATED_SRC,"core.cpp")
        self.firstBP.disable_all()
        self.enabled=False
        goFast()
        #output_pp()
        return BP_CONTINUE


class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        with open(ATTACK_GENERATED_SRC,"r") as f:
            for l in f.readlines():
                m=re.search("victim on thread (.+)",l)
                if m:
                    self.victim_th=int(m.group(1),16)if m.group(1)[0:2]=="0x" else int(m.group(1))
                m=re.search("attack on thread (.+)",l)
                if m:
                    self.attack_th=int(m.group(1),16)if m.group(1)[0:2]=="0x" else int(m.group(1))
        super(SetupBreakpoint,self).__init__(spec,"")
        
    def stop(self):
        self.changeBin()
        
        self.enabled=False
        m5setenv("attack_th",self.attack_th)
        m5setenv("victim_th",self.victim_th)
        m5setenv("attack_args","")
        self.first=FirstBreakpoint("../../gdb/label.csv","attack_gdb.log") 
        self.attack_bp=FirsAttackBreakpoint("main_attack")
        self.end=EndBreakpoint("output_function(unsigned long)",self.first) 
        monitor("flush")
        #goFast()
        return BP_CONTINUE

        


#gdb.events.stop.connect(event_handler)

gdb.execute("set pagination off")
gdb.execute("set max-value-size unlimited")


gdb.execute("symbol-file")
gdb.execute("symbol-file "+OS_BIN)

setupBp=SetupBreakpoint("*0xffff80001000782c")

M5OUT_DIR=m5out()
os.chdir(M5OUT_DIR)
print("gem5:",M5OUT_DIR)
print("attack.py:",os.getcwd())


#first.main()
#disabling attack