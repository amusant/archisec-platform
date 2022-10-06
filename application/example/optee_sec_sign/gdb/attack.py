#This file have to be imported inside gdb 
import gdb
import sys
import random

BP_CONTINUE=False
BP_STOP=True

first=None
NEXTI_ADDRESS=0

gdb.execute("set pagination off")

def gdb_continue():
    gdb.execute("continue")

def monitor(fun):
    gdb.execute("monitor "+fun)
     

    

    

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
        print("montmul => ")
        NextIBP.enable()
        return BP_CONTINUE

class NBlimbs(BignumBP):
    def stop(self):
        self.print_sym("nblimbs")
        return BP_CONTINUE

class WndEntry(BignumBP):
    def register_exit(self,exit):
        self.wnd_exit=exit
        self.enabled=True
    def stop(self):
        print("start window=> ")
        NextIBP.enable()
        self.enabled=False
        self.wnd_exit.enabled=True
        return BP_CONTINUE
class WndExit(BignumBP):
    def register_entry(self,entry):
        self.wnd_entry=entry
        self.enabled=False
    def stop(self):
        print("end window=> ")
        self.print_sym("nblimbs")
        self.print_sym("wbits")
        NextIBP.enable()
        self.wnd_entry.enabled=True
        self.enabled=False
        return BP_CONTINUE

class firstBreakpoint (gdb.Breakpoint):
      def __init__(self,*args,**kwargs):
          super(firstBreakpoint,self).__init__(*args,**kwargs)
      def main(self):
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
        
        self.enabled=False
        return BP_CONTINUE
      def stop (self):
        return self.main()

class EndBreakpoint (gdb.Breakpoint):
    def __init__(self,*args,**kwargs):
          super(EndBreakpoint,self).__init__(*args,**kwargs)
    def stop (self):
        monitor("exit:0")
        return False
    
    

def event_handler(event):
    pass


#gdb.events.stop.connect(event_handler)

gdb.execute("set pagination off")
gdb.execute("symbol-file ../../bin/attack")
symbol=gdb.lookup_symbol("_Z19PpTask_probe_victimP8PpTask_SP10PpVictim_S")
NEXTI_ADDRESS=str(symbol[0].value().address.cast(gdb.lookup_type ("size_t")))
print("probe address:",hex(int(NEXTI_ADDRESS)))
gdb.execute("symbol-file")
gdb.execute("symbol-file /home/users/forcioli/HomeUsers/dev_gem5/gem5_lirmm_dev/archisec-platform/application/lib/optee_tf-a/optee_os/out/arm/core/tee.elf")


first=firstBreakpoint("rsa_exptmod.c:101") 
#first.main()
#disabling attack