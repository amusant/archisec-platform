#This file have to be imported inside gdb 
import os
import sys
import gdb
sys.path.append("../../gdb")
from my_commands import *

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
    def register_additional_ctx(self,var):
        self._additional_ctx.append(var)
    def trigger_label(self):
        pmc=monitor("PMCCNTR:0,"+str(self._pmccntr_thread),to_string=True)
        print(f">{self._label}@{pmc}")
        with open(self._output_file,'a') as f:
            f.write(f">>>{self._label}:{pmc}\n")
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
class InfoBp(gdb.Breakpoint)
    def __init__(self,pos,info_var):
        self._pos=pos
        self._info=info_var
        super(InfoBp,self).__init__(pos)
        self.enable=True
    def stop(self):
        value=str(gdb.parse_and_eval(self._info))
        print("?:{self._info}:{value}")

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

   

def set_log():
    gdb.execute("set logging off")
    gdb.execute("shell rm attack_gdb.log")
    gdb.execute("set logging file attack_gdb.log")
    gdb.execute("set logging on")
    gdb.execute("show logging")
    gdb.execute("shell date")


class Montmul(BignumBP):
    def stop(self):
        print("\rmontmul => ",end='')
        print_PMC()
        print("")
        return BP_CONTINUE

class NBlimbs(BignumBP):
    def stop(self):
        print("nblimbs update =>",end='')
        self.print_sym("nblimbs")
        print_PMC(True)
        return BP_CONTINUE

class WndEntry(BignumBP):
    def register_exit(self,exit):
        self.wnd_exit=exit
        self.enabled=True
    def stop(self):
        print("start window=> ",end='')
        self.print_sym("nblimbs")
        print_PMC(True)
        self.enabled=False
        self.wnd_exit.enabled=True
        return BP_CONTINUE
class WndExit(BignumBP):
    def register_entry(self,entry):
        self.wnd_entry=entry
        self.enabled=False
    def stop(self):
        print("end window=> ",end='')
        self.print_sym("nblimbs")
        self.print_sym("wbits")
        print_PMC(True)
        self.wnd_entry.enabled=True
        self.enabled=False
        return BP_CONTINUE

class firstBreakpoint (gdb.Breakpoint):
      def __init__(self,*args,**kwargs):
          super(firstBreakpoint,self).__init__(*args,**kwargs)
      def main(self):
        global ATTACK_THREAD
        monitor("slow")
        set_log()
        print("auto attack process")
        NextIBP.init(NEXTI_ADDRESS)
        self.attack_montmul=Montmul("2033")
        self.attack_nblimbs=NBlimbs("2226")
        self.attack_WndEntry=WndEntry("2253",False)
        self.attack_WndExit=WndExit("2271",False)
        
        self.attack_WndEntry.register_exit(self.attack_WndExit)
        self.attack_WndExit.register_entry(self.attack_WndEntry)
        self.info_startLoop=BignumBP("2213",True,"start loop")
        self.info_endLoop=BignumBP("2224",True,"end loop")
        self.info_startExp=BignumBP("2093",True,"start mbedtls_mpi_exp_mod :")
        self.info_endExp=BignumBP("2224",True,"end exp_mod :")
        print("\nattack thread:",ATTACK_THREAD)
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


        


    

def event_handler(event):
    pass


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
first=firstBreakpoint("rsa_exptmod.c:101") 
end=EndBreakpoint("*"+END_ADDRESS) 


M5OUT_DIR=m5out()
os.chdir(M5OUT_DIR)
print("gem5:",M5OUT_DIR)
print("attack.py:",os.getcwd())

monitor("flush")
monitor("fast")

#first.main()
#disabling attack