import gdb
import sys,traceback
import random
import datetime
import os
from workload_sym import*
from telnet_gdb import *
import random_bp
import signal
from tools import *
from IPython import embed




class SimpleCommand(gdb.Command):
    def __init__ (self,command:str,func):
        self._command = command
        self._func = func
        super (SimpleCommand, self).__init__ (command,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        self._func(arg)
class DisableAttack (gdb.Command):
    """ disable Attack """
    def __init__ (self):
        super (DisableAttack, self).__init__ ("disableAttack",gdb.COMMAND_USER)

    def invoke (self, arg, from_tty):
        monitor("disableAttack")

DisableAttack()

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
class DebugFlagOn (gdb.Command):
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

class DebugFlagOff (gdb.Command):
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

class DumpCacheToFile(gdb.Command):
    def __init__ (self):
        super (DumpCacheToFile, self).__init__ ("dumpL2ToFile",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        with open(arg,"w") as f:
            out=gdb.execute("monitor dumpCacheRaw:0,l2",to_string=True)
            f.write(out)

DumpCacheToFile()

class DumpL1CacheToFile(gdb.Command):
    def __init__ (self):
        super (DumpL1CacheToFile, self).__init__ ("dumpL1ToFile",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        with open(arg,"w") as f:
            thread=gdb.selected_thread().num-1
            out=gdb.execute(f"monitor dumpCacheRaw:0,{thread},dcache",to_string=True)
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