#This file have to be imported inside gdb 
import gdb
import sys
import random
import datetime
import os
class Executor:
    def __init__(self, cmd):
        self.__cmd = cmd

    def __call__(self):
        gdb.execute(self.__cmd)

first=None

gdb.execute("set pagination off")

def gdb_continue():
    gdb.execute("continue")

def monitor(fun):
    gdb.execute("monitor "+fun)
     

def gdb_si(f,*args, **kwargs):
    global after_si_f,after_si_args,after_si_kwargs
    after_si_f=f
    after_si_args=args
    after_si_kwargs=kwargs
    return gdb.execute("si")
    


def disableAttack():
    monitor("disableAttack")
    

    
class NoneBreakpoint(gdb.Breakpoint):
    COUNT=0
    @staticmethod
    def reset_count():
        NoneBreakpoint.COUNT=0
    @staticmethod
    def increment_count():
        NoneBreakpoint.COUNT+=1
    @staticmethod
    def randomTrigger():
        r=random.randint(-1000,3)
        return NoneBreakpoint.COUNT<r
    def init_file(self,filename):
          self.filename=filename
          self.file=open(self.filename,"w+")
          self.file.close()
    def __init__(self,dbg_file,line_bef,line_aft):
        self._label="None"
        self.dbg_file=dbg_file
        self.line_bef=line_bef
        self.line_aft=line_aft
        self.line=random.randint(self.line_bef,self.line_aft)
        self.bp_location=self.dbg_file+":"+str(self.line)
        self.init_file("none")
        super(NoneBreakpoint,self).__init__(self.bp_location)
   
    def close_file(self):
        self.file.close()
    def set_log(self):
          gdb.execute("set logging off")
          gdb.execute("set logging file "+self.filename)
          gdb.execute("set logging on")
    def stop(self):
        if(NoneBreakpoint.randomTrigger()):
            self.set_log()
            print(">>",self._label)
            monitor("dumpCacheRaw:0,l2")
            monitor("flush")
            NoneBreakpoint.increment_count()
        return False


class MyBreakpoint (gdb.Breakpoint):
      def init_file(self,filename):
          self.filename=filename
          self.file=open(self.filename,"w+")
          self.file.close()
          #self.file_std=self.file.fileno()
      def close_file(self):
        self.file.close()
      def set_log(self):
          gdb.execute("set logging off")
          gdb.execute("set logging file "+self.filename)
          gdb.execute("set logging on")
      def stop (self):
        self.set_log()
        print(">>",self._label,":",end="")
        monitor("tick")
        print("")
        #monitor call are reversed on purpose
        #first.none_bp.trigger_rand()
        monitor("dumpCacheRaw:0,l2")
        monitor("flush")
        NoneBreakpoint.reset_count()
        #gdb.execute("si")
        #gdb.execute("continue")
        return False

   
def stop2():
    monitor("flush")
    gdb.execute("continue")
    
def stop(bp):
    monitor("dumpCache:0,l2")
    c=gdb_si(stop2)
    print(c)
class NoneBPStep:
    def init_file(self,filename):
        self.filename=filename
        self.file=open(self.filename,"w+")
        self.file.close()
    def __init__(self,rand_min,rand_max):
        self._label="None"
        self.rand_min=rand_min
        self.rand_max=rand_max
        self.register_handler()
        self.init_file("none")
    def schedule_next(self):
        i=random.randint(self.rand_min,self.rand_max)
        th=gdb.selected_thread().num-1
        monitor(f"step:{th},{i}")
    def set_log(self):
          gdb.execute("set logging off")
          gdb.execute("set logging file "+self.filename)
          gdb.execute("set logging on")
    def hup_handler(self):
        self.set_log()
        print(">>",self._label,":",end="")
        monitor("tick")
        print("")
        monitor("dumpCacheRaw:0,l2")
        monitor("flush")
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
            except:
                print("error")

        gdb.events.stop.connect(stop_handler)



class firstBreakpoint (gdb.Breakpoint):
      def __init__(self,*args,**kwargs):
          super(firstBreakpoint,self).__init__(*args,**kwargs)
      def main(self):
        #v=gdb.execute("continue",to_string=True)
        #print(type(v),v)
        self.montmul=MyBreakpoint ("bignum.c:2042")#bignum.c:2033
        self.montmul._label="montmul"
        self.montmul.init_file("montmul")
        self.wnd_entry=MyBreakpoint ("bignum.c:2260")
        self.wnd_entry._label="window start"
        self.wnd_entry.init_file("wnd_entry")
        self.wnd_exit=MyBreakpoint ("bignum.c:2273")
        self.wnd_exit._label="window exit"
        self.wnd_exit.init_file("wnd_exit")
        
        #self.none_bp1=NoneBreakpoint("bignum.c",1565,1621)
        #self.none_bp2=NoneBreakpoint("bignum.c",1565,1621)
        #self.none_bp3=NoneBreakpoint("bignum.c",1565,1621)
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

            
            

        #monitor call are reversed on purpose
        monitor("dumpCache:0,l2")
        monitor("flush")
        return False
    
      def stop (self):
        return self.main()

class EndBreakpoint (gdb.Breakpoint):
    def __init__(self,*args,**kwargs):
          super(EndBreakpoint,self).__init__(*args,**kwargs)
    def stop (self):
        monitor("exit:0")
        return False
    





    

def after_si_test():
    print('after_si test')
    return True
global after_si_f
after_si_f=after_si_test
#gdb.events.stop.connect(stop_handler)

gdb.execute("symbol-file")
gdb.execute("symbol-file /home/users/forcioli/HomeUsers/dev_gem5/gem5_lirmm_dev/archisec-platform/application/lib/optee_tf-a/optee_os/out/arm/core/tee.elf")

first=firstBreakpoint("rsa_exptmod.c:101") 
#none_bp=NoneBPStep(10,20)
#none_bp.schedule_next()
#first.main()
end=EndBreakpoint("rsa_exptmod.c:131")
print("victim_scan.py:",os.getcwd())
print("type 'python disableAttack()' to disable the attack")
#disabling attack