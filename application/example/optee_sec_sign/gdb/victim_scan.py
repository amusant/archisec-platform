#This file have to be imported inside gdb 
import gdb
sys.path.append("../../gdb")
import my_commands
import sys
import random
import datetime
import os
import re
from vscan import DynamicVScan
class Executor:
    def __init__(self, cmd):
        self.__cmd = cmd

    def __call__(self):
        gdb.execute(self.__cmd)

first=None
scan=DynamicVScan()

gdb.execute("set pagination off")

def gdb_continue():
    gdb.execute("continue")

def monitor(fun,protect=False):
    if protect:
        gdb.execute("monitor none")
    gdb.execute("monitor "+fun)
    if protect:
        gdb.execute("monitor none")

def m5out():
    return gdb.execute("monitor m5out",to_string=True)
   
def dump_cache(filename,entry):
    """dump cache

    Args:
        filename (_type_): _description_
        entry (_type_): _description_
        entry example:
            Addr: 0x80f80080, Block: state: 6 (E) writable: 1 readable: 1 dirty: 0 prefetched: 0 | tag: 0x80f8 secure: 0 valid: 1 | set: 0x2 way: 0x1
    """
    out=gdb.execute("monitor dumpCacheRaw:0,l2",to_string=True)
    time=gdb.execute("monitor tick",to_string=True)
    blocks=[]
    print("dumping cache to :",filename)
    with open(filename,'a') as f:
        f.write(">>"+entry+":"+time+"\n")
        for l in out.split("\n"):
            m=re.search("^\tAddr: (0x[a-f|\d]*).+ set: (0x[a-f|\d]*)",l)
            if m:
                f.write(f"{m.group(1)};{m.group(2)}\n")
                blocks.append((m.group(1),m.group(2)))
    scan.add_cache_block_dump(entry,blocks)
    scan.print_top_score(1)

def gdb_si(f,*args, **kwargs):
    global after_si_f,after_si_args,after_si_kwargs
    after_si_f=f
    after_si_args=args
    after_si_kwargs=kwargs
    return gdb.execute("si")
    
class DisableAttack (gdb.Command):
    """ disable Attack """
    def __init__ (self):
        super (DisableAttack, self).__init__ ("disableAttack",gdb.COMMAND_USER)

    def invoke (self, arg, from_tty):
        monitor("disableAttack")

DisableAttack()


class MyBreakpoint (gdb.Breakpoint):
    def __init__ (self,label,*args,**kwargs):
        self._label=label
        scan.register_name(label)
        super (MyBreakpoint, self).__init__(*args,**kwargs)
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
    def stop_ex (self):
        self.set_log()
        print(">>",self._label,":",end="")
        monitor("tick")
        print("")
        #monitor call are reversed on purpose
        #first.none_bp.trigger_rand()
        monitor("dumpCacheRaw:0,l2")
        monitor("flush")
        #gdb.execute("si")
        #gdb.execute("continue")
        return False
    def stop(self):
        dump_cache(self.filename,self._label)
        monitor("flush")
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
        scan.register_name("None")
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
        dump_cache(self.filename,self._label)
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
            except Exception as e:
                print(e)

        gdb.events.stop.connect(stop_handler)



class firstBreakpoint (gdb.Breakpoint):
      def __init__(self,*args,**kwargs):
          super(firstBreakpoint,self).__init__(*args,**kwargs)
      def main(self):
        #v=gdb.execute("continue",to_string=True)
        #print(type(v),v)
        self.montmul=MyBreakpoint ("montmul","bignum.c:2042")#bignum.c:2033
        self.montmul.init_file("montmul")
        self.wnd_entry=MyBreakpoint ("window start","bignum.c:2253")
        self.wnd_entry.init_file("wnd_entry")
        self.wnd_exit=MyBreakpoint ("window exit","bignum.c:2273")
        self.wnd_exit.init_file("wnd_exit")
        #gdb.execute("quiet")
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
        gdb.post_event(Executor("monitor slow"))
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
print("gem5:",m5out())
print("type 'python disableAttack()' to disable the attack")
monitor("fast")

#disabling attack