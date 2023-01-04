import gdb
import sys
import random
import datetime
import os
from telnetlib import Telnet
from multiprocessing import Process
from threading import Thread
from signal import pthread_kill, SIGTSTP
import signal
def monitor(fun):
    gdb.execute("monitor "+fun)
def tick():
    return int(gdb.execute("monitor tick",to_string=True))
class TelnetHandler:
    open_telnet={}
    def __init__ (self,port:int):
        self.port=port
        self.tel=Telnet('localhost', port)
        self.p=Thread(target=self)
        self.p.start()
        self.stop=False
        if not port in TelnetHandler.open_telnet.keys():
            TelnetHandler.open_telnet[port]=self
    @staticmethod
    def open(port):
        port=int(port)
        if not port in TelnetHandler.open_telnet.keys():
            TelnetHandler(port)
    @staticmethod       
    def close(port):
        port=int(port)
        if port in TelnetHandler.open_telnet.keys():
            TelnetHandler.open_telnet[port].kill()
            del TelnetHandler.open_telnet[port]
        else:
            print(port,"is not open")
            print(TelnetHandler.open_telnet.keys())
    def __call__ (self):
        self.main()
    def main(self):
        try:
            while not self.stop:
                    out=self.tel.read_until(b"\n",200)
                    if len(out)>0:
                        print(f"telnet[{self.port}]:",out.decode("utf-8").strip("\n"))
        except EOFError:
            print("telnet error")
        except:
            print("telnet except")
        self.tel.close()
        self.tel=None
        print(f"telnet[{self.port}] closed")
        return
    def kill(self):
        if self.tel!=None:
            self.stop=True
            print(f"closing telnet[{self.port}]")
            self.p.join()
    def __del__(self):
        self.kill()

class TelnetConnect(gdb.Command):
    def __init__ (self):
        super (TelnetConnect, self).__init__ ("telConnect",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        TelnetHandler.open(arg)
        
TelnetConnect()        
        
class TelnetDisconnect(gdb.Command):
    def __init__ (self):
        super (TelnetDisconnect, self).__init__ ("telDisconnect",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        TelnetHandler.close(arg)

TelnetDisconnect()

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

class DebugFlagOn (gdb.Command):
    """ debug flag on"""
    def __init__ (self):
        super (DebugFlagOn, self).__init__ (
            "debugFlagOn",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        monitor("debug_flag:"+arg+":on")
DebugFlagOn()

class DebugFlagOff (gdb.Command):
    """ debug flag Off"""
    def __init__ (self):
        super (DebugFlagOff, self).__init__ (
            "debugFlagOff",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        monitor("debug_flag:"+arg+":off")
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