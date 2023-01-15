import gdb
import sys
import random
import datetime
import os
from telnetlib import Telnet
import asyncio
import telnetlib3
from multiprocessing import Process
from threading import Thread
from signal import pthread_kill, SIGTSTP
from workload_sym import*
from telnet_gdb import *
import signal
def monitor(fun):
    gdb.execute("monitor "+fun)
def tick():
    return int(gdb.execute("monitor tick",to_string=True))

class TelnetHandler:
    class TelnetConnection:
        def __init__ (self,port:int):
            self.port=port
            self.tel=Telnet('localhost',port)
            #self.tel=telnetlib3.open_connection('localhost', port, shell=self)
            #self.loop= asyncio.get_event_loop()
            #daemon mode force the thread to close when killing the main thread
            self.p=Process(target=self.main,daemon=True)
            self.stop=False
            self.timeout_sec=5
            self.p.start()
        #smart trick to find that GDB is closing
        def check_closing(self):
            try: 
                for i in gdb.inferiors():
                    if i.pid==0:
                        self.stop=True
            except gdb.error as e:
                pass
        def tel_main(self):
            out=""
            while not self.stop:
                try:
                    out +=self.tel.read_until(b'\n',self.timeout_sec).decode("ascii")
                    if len(out)>0 and out[-1]=="\n":
                        print(f"telnet[{self.port}]:",out.strip("\n"))
                        out=""
                except gdb.error as e:
                    pass
                except Exception as e:
                    print("e:",type(e),e.args,self.stop)
                    break#GDB is closing
            self.stop=True
            self.tel.close()
            print(f"telnet[{self.port}] closed")
        async def shell(self,reader, writer):
            out=""
            while not self.stop:
                try:
                    outp=await asyncio.wait_for(reader.readline(),self.timeout_sec)
                    out +=outp
                    if len(out)>0 and out[-1]=="\n":
                        print(f"telnet[{self.port}]:",out.strip("\n"))
                        out=""
                except KeyboardInterrupt as e:
                    print("KbI",str(e))
                    pass
                except asyncio.TimeoutError as e:
                    pass
                except gdb.error as e:
                    pass
                except Exception as e:
                    print("e:",type(e),e.args,self.stop)
                    break#GDB is closing
            self.stop=True
            print(f"telnet[{self.port}] closed")
        
        async def __call__ (self,reader, writer):
            await self.shell(reader, writer)
        def main(self):
            signal.signal(signal.SIGINT, signal.SIG_IGN)
            self.tel_main()
            print("end loop")
            return
            while not self.stop:
                    try:
                        self.loop.run_until_complete(self.tel)
                    except KeyboardInterrupt as e:
                        print("KbI",str(e))
                    except:
                        break
            print("end loop")
            return
        def kill(self):
            if self.tel!=None:
                self.stop=True
                print(f"closing telnet[{self.port}]")
                self.p.join()
                #self.loop.close()
            else:
                print(f"telnet[{self.port}] is broken")
        def __del__(self):
            if not self.stop:
                self.kill()
    
    unique_instance=None
    def __init__(self):
        self.open_telnet={}
        if TelnetHandler.unique_instance==None:
            TelnetHandler.unique_instance=self
    
    @staticmethod
    def resolve_str(str_a):
        """This function allow to translate a SimObject name to its port

        Args:
            str_a (str):SimObject name
        Returns:
            int: port (or None if failed)
        """
        port=gdb.execute(f"monitor exec:print(str({str_a}._ccParams.port))",to_string=True)
        try:
            return int(port)
        except:
            return None
    @staticmethod
    def open(port):
        try:
            port=int(port)
        except:
            port=TelnetHandler.resolve_str(port)
        if type(port)!=int:
            return None
            
        if not port in TelnetHandler.unique_instance.open_telnet.keys():
            tel=TelnetHandler.TelnetConnection(port)
            TelnetHandler.unique_instance.open_telnet[port]=tel
            return tel
        else:
            return None
    @staticmethod
    def close(port):
        port=int(port)
        if port in TelnetHandler.unique_instance.open_telnet.keys():
            TelnetHandler.unique_instance.open_telnet[port].kill()
            del TelnetHandler.unique_instance.open_telnet[port]
        else:
            print(port,"is not open")
            print(TelnetHandler.unique_instance.open_telnet.keys())
    def __del__(self):
        TelnetHandler.unique_instance._close_all()
    def _close_all(self):
        for port in self.open_telnet.keys():
            TelnetHandler.close(port)
    def __call__(self,):
        self._close_all()
    @staticmethod
    def close_all():
        TelnetHandler.unique_instance._close_all()

telnetHandler=TelnetHandler()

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