#This file have to be imported inside gdb 
import os
import sys
import gdb
sys.path.append("../../gdb")
from my_commands import *
from label import Label,gen_label_list
import random


BP_CONTINUE=False
BP_STOP=True

first=None
NEXTI_ADDRESS=0
ATTACK_THREAD=0

gdb.execute("set pagination off")

def gdb_continue():
    gdb.execute("continue")

def monitor(fun,to_string=False):
    return gdb.execute("monitor "+fun,to_string=to_string)
def m5out():
    return gdb.execute("monitor m5out",to_string=True)

    
def print_PMC(fmted=False):
    global ATTACK_THREAD
    if fmted:
        print("PMC:",end='')
        monitor("PMCCNTR:0,"+str(ATTACK_THREAD))
        print("")
    else:
        monitor("PMCCNTR:0,"+str(ATTACK_THREAD))
        



class LabelBp(gdb.Breakpoint):
    def __init__(self, label,pos,length,output_file,pmccntr_thread):
        self._label=label
        self._pos=pos
        self._time_length=length
        self._output_file=output_file
        self._pmccntr_thread=pmccntr_thread
        self._additional_ctx=[]
        super(LabelBp, self).__init__(pos)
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
        t=tick()
        if hasattr(self, "last_tick"):
            if(t-self.last_tick<self._time_length):
                return BP_CONTINUE
        self.trigger_label()
        self.last_tick=t
        return BP_CONTINUE
    
class InfoBp(gdb.Breakpoint):
    def __init__(self,pos,info_var):
        self._pos=pos
        self._info=info_var
        super(InfoBp,self).__init__(pos)
        self.enable=True
    def stop(self):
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
        super(NextIBP,self).__init__("*"+addr)
        self.enabled=False
    def stop(self):
        frame= gdb.selected_frame()
        i=str(frame.read_register("x27"))
        print("i=>",i)
        self.enabled=False
        return BP_CONTINUE

class FirsAttackBreakpoint(gdb.Breakpoint):
    def __init__(self,arg):
          super(FirsAttackBreakpoint,self).__init__(arg)
          self.enabled = True
    def stop(self):
        global ATTACK_THREAD
        ATTACK_THREAD=gdb.selected_thread().num-1
        frame= gdb.selected_frame()
        print("attack thread:",ATTACK_THREAD)
        self.enabled=False
        return BP_CONTINUE

class BignumBP(gdb.Breakpoint):
      def print_sym(self,name):
        sym=gdb.parse_and_eval(name)
        print(name,"=> ",str(sym))
      def __init__(self,line,enabled=True,message=""):
          self.message = message
          super(BignumBP,self).__init__("bignum.c:"+str(line))
          self.enabled = enabled
      def stop (self):
        print(self.message)
        print_PMC(True)
        NextIBP.enable()#print next I
        return BP_CONTINUE

class NBlimbs(BignumBP):
    def stop(self):
        print("nblimbs update =>",end='')
        self.print_sym("nblimbs")
        print_PMC(True)
        return BP_CONTINUE


class firstBreakpoint (gdb.Breakpoint):
      def __init__(self,csv_file,output_file,*args,**kwargs):
          self.point_list=gen_label_list(csv_file)
          self.output_file=output_file
          for p in self.point_list:
             if p.isGlobalStart():
                super(firstBreakpoint,self).__init__(p.pos,*args,**kwargs)
                break
          else:
              exit(1)
      def main(self):
        global ATTACK_THREAD
        monitor("slow")
        print("auto attack process")
        NextIBP.init(NEXTI_ADDRESS)
        self.attack_point=[]
        self.info_point=[]
        for l in self.point_list:
            if l.isLabel() or l.isSpecial():
                self.attack_point.append(LabelBp.init_from_label(l,self.output_file,ATTACK_THREAD))
            if l.isInfo():
                self.info_point.append(InfoBp.init_from_label(l))
                
        print("main addr:",MAIN_ADDRESS)
       
        self.enabled=False
        return BP_CONTINUE
      def stop (self):
        return self.main()

def print_pp_Result(value,j,file):
    file.write(f'[{j}]{int(value["victim_addr"]):x}:[{str(value["start"])},{str(value["end"])}]>m={str(value["max"])},av={str(value["average"])},sec={str(value["sec_max"])};\n')
def output_pp():
    gdb.execute("delete breakpoints")
    gdb.execute("set logging off")
    gdb.execute("symbol-file")
    gdb.execute("symbol-file ../../bin/attack")
    last_i=gdb.parse_and_eval("last_i")
    last_i=int(str(last_i))
    print("extracting cache sample:",last_i)
    tab=gdb.parse_and_eval("array._M_elems")
    with open("cache_timing","w") as file:
        for i in range(0,last_i):
            print(i,"/",last_i,end='\033[K\r')
            #v=gdb.parse_and_eval("*reinterpret_cast<PpSynResult_S*>(&array._M_elems["+str(i)+"].set_alloc[0])")
            v=tab[i]["set_var"]
            if v["victim_addr"]=="0":
                print("error @",i)
            file.write(f'[{i}]{int(v["victim_addr"]):x}:[{str(v["start"])},{str(v["end"])}]>m={str(v["max"])},av={str(v["average"])},sec={str(v["sec_max"])};\n')
    print("\n",end='')
    gdb.execute("monitor exit:0;")
class EndBreakpoint (gdb.Breakpoint):
    def __init__(self,*args,**kwargs):
          super(EndBreakpoint,self).__init__(*args,**kwargs)
    def stop (self):
        #monitor("fast")
        output_pp()
        return BP_STOP


        


    



#gdb.events.stop.connect(event_handler)

gdb.execute("set pagination off")
gdb.execute("set max-value-size unlimited")
gdb.execute("symbol-file ../../bin/attack")
symbol=gdb.lookup_symbol("_Z19PpTask_probe_victimP8PpTask_SP10PpVictim_S")
end_symbol=gdb.lookup_symbol("output_function(unsigned long)")
NEXTI_ADDRESS=str(symbol[0].value().address.cast(gdb.lookup_type ("size_t")))
END_ADDRESS=str(end_symbol[0].value().address.cast(gdb.lookup_type ("size_t")))
MAIN_ADDRESS=str(gdb.lookup_symbol("main_attack")[0].value().address.cast(gdb.lookup_type ("size_t")))
print("probe address:",hex(int(NEXTI_ADDRESS)))
print("end address:",hex(int(END_ADDRESS)))
gdb.execute("symbol-file")
gdb.execute("symbol-file /home/users/forcioli/HomeUsers/dev_gem5/gem5_lirmm_dev/archisec-platform/application/lib/optee_tf-a/optee_os/out/arm/core/tee.elf")

attack_bp=FirsAttackBreakpoint("*"+MAIN_ADDRESS)
first=firstBreakpoint("../../gdb/label.csv","attack_gdb.log") 
end=EndBreakpoint("*"+END_ADDRESS) 




M5OUT_DIR=m5out()
os.chdir(M5OUT_DIR)
print("gem5:",M5OUT_DIR)
print("attack.py:",os.getcwd())

monitor("flush")
monitor("fast")

#first.main()
#disabling attack