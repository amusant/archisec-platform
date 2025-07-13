import gdb
import sys,traceback
import random
import datetime
import os
from gdb_tools.workload_sym import*
from common.telnet_gdb import *
import common.random_bp as random_bp
import signal
from gdb_tools.tools import *
from IPython import embed




class SimpleCommand(gdb.Command):
    def __init__ (self,command:str,func):
        self._command = command
        self._func = func
        super (SimpleCommand, self).__init__ (command,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        self._func(arg)

class TickCommand (gdb.Command):
    """ debug flag on"""
    def __init__ (self,name):
        super ().__init__ (
            name,gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        print(monitor("tick",to_string=True))
TickCommand("curTick")
TickCommand("tick")
class DebugFlagComplete():
    def acquire_list(self):
        if not hasattr(self,"_flag_list"):
            str_a=monitor("debug_flag:list",True)
            self._flag_list=str_a.split(",")
        return self._flag_list
    def complete(self,text,word):
        #searching the last comma
        curr_w=text.split(",")[-1]
        if " " in curr_w:
            curr_w=curr_w.split(" ")[-1]
        l=self.acquire_list()
        out=[]
        for f in l:
            if curr_w==f[:len(curr_w)]:
                #match
                out.append(f)
        return out

class DebugFlagOn (gdb.Command,DebugFlagComplete):
    """ debug flag on"""
    def __init__ (self):
        super (DebugFlagOn, self).__init__ (
            "debugFlagOn",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        for a in arg.replace(","," ").split(" "):
            if(len(a)>0):
                monitor("debug_flag:"+a+":on")
DebugFlagOn()

class DebugFlagOff (gdb.Command,DebugFlagComplete):
    """ debug flag Off"""
    def __init__ (self):
        super (DebugFlagOff, self).__init__ (
            "debugFlagOff",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        for a in arg.replace(","," ").split(" "):
            if(len(a)>0):
                monitor("debug_flag:"+a+":off")
DebugFlagOff()

class DebugFlagList (gdb.Command):
    """ debug flag List"""
    def __init__ (self):
        super (DebugFlagList, self).__init__ (
            "debugFlagList",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        str_a=monitor("debug_flag:list",True)
        fmt=[f"{s}, "for s in str_a.split(",")]
        print("flag list:","".join(fmt))
DebugFlagList()
class DumpCacheToFile(gdb.Command):
    def __init__ (self):
        super (DumpCacheToFile, self).__init__ ("dumpL2ToFile",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        args=arg.split(",")
        with open(args[1],"w") as f:
            out=gdb.execute(f"monitor dumpCacheRaw:{args[0]},l2",to_string=True)
            f.write(out)
    def complete(self, text: str, word: str) -> object:
        if not ',' in text:
            return [',']
        else:
            return super().complete(text, word)



DumpCacheToFile()

class DumpL1CacheToFile(gdb.Command):
    def __init__ (self):
        super (DumpL1CacheToFile, self).__init__ ("dumpL1ToFile",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        args=arg.split(",")
        cluster=args[0]
        cpu=args[1]
        d_i=args[2]
        file=args[3]
        with open(file,"w") as f:
            #thread=gdb.selected_thread().num-1
            out=gdb.execute(f"monitor dumpCacheRaw:{cluster},{cpu},{d_i}cache",to_string=True)
            f.write(out)

DumpL1CacheToFile()

class MonitorFast(gdb.Command):
    def __init__ (self):
        super (MonitorFast, self).__init__ ("fast",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        monitor("fast")
        
class MonitorSlow(gdb.Command):
    def __init__ (self):
        super (MonitorSlow, self).__init__ ("slow",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        monitor("slow")

MonitorSlow()
MonitorFast()

class StepCommand(gdb.Command):
    class ExampleBp(random_bp.StepBp):
        def __init__(self,step):
            super(StepCommand.ExampleBp,self).__init__(step)
            self.step = step
            self.enabled=True
        def stop(self):
            self.enabled=False
            return random_bp.BP_STOP
    def __init__ (self,cmd):
        super (StepCommand, self).__init__ (cmd,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        try:
            step=0
            try:
                step=int(arg)
            except:
                pass
            StepCommand.ExampleBp(step)
            gdb.post_event(Executor("c"))
        except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
StepCommand("hwstep")
StepCommand("hwsi") 

class pythonInterpreter(gdb.Command):
    def __init__ (self,):
        super (pythonInterpreter, self).__init__ ("pi",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        ipshell=None
        import code
        import readline
        import rlcompleter

        vars = globals()
        vars.update(locals())

        readline.set_completer(rlcompleter.Completer(vars).complete)
        readline.parse_and_bind("tab: complete")
        code.InteractiveConsole(vars).interact()


pythonInterpreter()

class GhidraCmd(gdb.Command):
    """ disable Attack """
    def __init__ (self):
        super (GhidraCmd, self).__init__ ("ghidra",gdb.COMMAND_USER)

    def invoke (self, arg, from_tty):
        gdb.execute(f"new-ui mi2 /dev/pts/{arg}")
class StepUntilBreak(gdb.Command):
    """ disable Attack """
    def __init__ (self):
        super (StepUntilBreak, self).__init__ ("StepUntilBreak",gdb.COMMAND_USER)

    def invoke (self, arg, from_tty):
        def stop_handler(event):
            try:
                if hasattr(event,"stop_signal"):
                    print(event.stop_signal,"@",gdb.parse_and_eval("$pc"))
                Executor("si").post()
            except BaseException as e:
                print(type(event),event,event.stop_signal)
                print(e)
                traceback.print_exc(file=sys.stdout)
        gdb.events.stop.connect(stop_handler)
        Executor("si").post()
StepUntilBreak()
GhidraCmd()


SimpleCommand("checkpoint",lambda x: monitor(f"checkpoint:{x}"))
SimpleCommand("restore",lambda x: monitor(f"restore:{x}"))

class MMU_Anotate(gdb.Command):
    def __init__ (self):
        super (MMU_Anotate, self).__init__ ('anotateMMU',gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        args=arg.split(":")
        clu_n=args[0]
        cpu_n=args[1]
        on_off=args[2]=="on"
        exec_line=f"system.cpu_cluster[{clu_n}].active_cpus()[{cpu_n}].mmu._ccParams.annotate_translation={on_off}"
        monitor(f"exec:{exec_line}")
MMU_Anotate()

class WatchLine(gdb.Command):
    def __init__ (self):
        super (WatchLine, self).__init__ ('watchLine',gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        line_type="char[64]*"
        line_addr=int(arg,16)&(~0x3f)
        gdb.execute(f"aw *({line_type})0x{line_addr:x}")

WatchLine()