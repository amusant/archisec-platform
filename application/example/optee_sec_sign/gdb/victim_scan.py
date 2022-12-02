#This file have to be imported inside gdb 
import gdb
sys.path.append("../../gdb")
sys.path.append("../../scripts/leak/")
from generate_core import generate,VictimAddr,gen_file
import my_commands
import sys
import random
import datetime
import os
import re
from vscan import DynamicVScan
from label import Label,gen_label_list,get_GlobalStart

ATTACK_GENERATED_SRC="../../src/attack/generated/core.cpp"
class Executor:
    def __init__(self, cmd):
        self.__cmd = cmd

    def __call__(self):
        gdb.execute(self.__cmd)
def my_addr_printer(addr):
    return addr + ":" + gdb.execute("info symbol "+addr,to_string=True).strip("\n")

first=None
scan=DynamicVScan()
scan.set_addr_printer(my_addr_printer)

gdb.execute("set pagination off")

def gdb_continue():
    gdb.execute("continue")

def monitor(fun,protect=False):
    if protect:
        gdb.execute("monitor none")
    gdb.execute("monitor "+fun)
    if protect:
        gdb.execute("monitor none")
def tick():
    return int(gdb.execute("monitor tick",to_string=True))

def m5out():
    return gdb.execute("monitor m5out",to_string=True)
   
def dump_cache(entry):
    """dump cache

    Args:
        filename (_type_): _description_
        entry (_type_): _description_
        entry example:
            Addr: 0x80f80080, Block: state: 6 (E) writable: 1 readable: 1 dirty: 0 prefetched: 0 | tag: 0x80f8 secure: 0 valid: 1 | set: 0x2 way: 0x1
    """
    out=gdb.execute("monitor dumpCacheRaw:0,l2",to_string=True)
    time=gdb.execute("monitor tick",to_string=True)
    print("duming cache :",entry)
    blocks=[]
    for l in out.split("\n"):
            m=re.search("^\tAddr: (0x[a-f|\d]*).+ set: (0x[a-f|\d]*) way: (0x[a-f|\d]*)",l)
            if m:
                blocks.append((m.group(1),m.group(2),m.group(3)))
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


class VsLabelBp(gdb.Breakpoint):
    def __init__ (self,label, spec,*args,time_length=0,**kwargs):
        """Breakpoint to acquire a cache dump around a specific line

        Args:
            label (str): name for the point
            time_length (int, optional): prevent multiple trigger 
            of the breakpoint with a time frame specified by time_length. Defaults to 0.
        """
        self._label=label
        self.time_length=time_length
        scan.register_name(label)
        super (VsLabelBp, self).__init__(spec,*args,**kwargs)
        self.enabled=True
    @staticmethod
    def init_from_label(l:Label):
        return VsLabelBp(l.name,l.pos,time_length=l.length)
    def stop(self):
        currtick=tick()
        if self.time_length>0:
            if hasattr(self,'last_tick'):
                if (currtick-self.last_tick) <self.time_length:
                    return False
        print(">>>point",self._label, "@",currtick)  
        dump_cache(self._label)
        monitor("flush")
        if self.time_length>0:
            self.last_tick=currtick
        return False

   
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
        dump_cache(self._label)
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



class firstBreakpoint (gdb.Breakpoint):
      def __init__(self,point_list,*args,**kwargs):
          self.point_list=point_list
          for p in point_list:
              if p.isGlobalStart():
                super(firstBreakpoint,self).__init__(spec=p.pos,*args,**kwargs)
                break
          else:
              exit(1)
      def main(self):
        gdb.execute("monitor slow")
        #v=gdb.execute("continue",to_string=True)
        #print(type(v),v)
        self.breakpoints=[]
        for p in self.point_list:
            if p.isLabel():
                self.breakpoints.append(VsLabelBp.init_from_label(p))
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

class EndBreakpoint (gdb.Breakpoint):
    def __init__(self,point_list,*args,**kwargs):
          self.point_list = point_list
          for p in point_list:
              if p.isGlobalEnd():
                super(EndBreakpoint,self).__init__(spec=p.pos,*args,**kwargs)
                break
          else:
              exit(1)
    def stop (self):
        print("******FINISHED******")
        header=scan.print_top_score()
        
        #t=""
        #while t not in ["y","n"]:
        #    input("generate attack?[y/n]?")
        #if t=="y":
        #   generateAttack()
        ##monitor("exit:0")
        return True #stopping
    




    

def after_si_test():
    print('after_si test')
    return True
global after_si_f
after_si_f=after_si_test
#gdb.events.stop.connect(stop_handler)

gdb.execute("symbol-file")
gdb.execute("symbol-file /home/users/forcioli/HomeUsers/dev_gem5/gem5_lirmm_dev/archisec-platform/application/lib/optee_tf-a/optee_os/out/arm/core/tee.elf")

point_list=gen_label_list("../../gdb/label.csv")
first=firstBreakpoint(point_list)
#none_bp=NoneBPStep(10,20)
#none_bp.schedule_next()
#first.main()
end=EndBreakpoint(point_list)
m5out_dir=m5out()
os.chdir(m5out_dir)
print("victim_scan.py:",os.getcwd())
print("gem5:",m5out_dir)


t=""
while t not in ["y","n"]:
    t=input("disabling attack?[y/n]:")
if t=="y":
    monitor("disableAttack")

"""
t=""
while t not in ["y","n"]:
    t=input("fake none attack?[y/n]:")
if t=="y":
    pass
    #we only trying a random point in attack (the result should be not correlated with anything)
    #this result can be automatically add to an attack (no modification in the usable code)
"""

monitor("flush")
monitor("fast")

#disabling attack