from common.binary_inv import BP_STOP, BP_CONTINUE,BinIndpBP
import gdb
from gdb_tools.tools import *
import re
import traceback
import sys
import os
from common.elf_bp import ElfBp,ElfInfo
from common.elf_handler import GlobalElfHandler
def thread():
    return gdb.selected_thread().num-1
class LinuxOSBP(ElfBp):
    OS_ELF=GlobalElfHandler.instance().elfInfo_flag("linux")
    def __init__(self,spec):
        if self.OS_ELF==None:
            print("Error please define environment variable OS_ELF")
        super(LinuxOSBP,self).__init__(spec,(self.OS_ELF))
    def stop(self):
        self.changeBin()
        return self.main()  
    def main(self):
        print("default main")
        return BP_STOP
 


class LinuxUserRetInfo(LinuxOSBP):
    def __init__(self):
        super(LinuxUserRetInfo,self).__init__("*(do_notify_resume+28)")
    def main(self):
        self.enabled=True
        task=gdb.parse_and_eval("(struct task_struct*)$x20")
        #print("do_notify_resume",task.dereference()["pid"],thread())
        return BP_CONTINUE

class LinuxHandler:
    RESUMEBP_SYMB="sched_update_worker"
    RESUMEBP_TASK_REG="$x19"
    class ResumeBP(LinuxOSBP):
        def __init__(self,handler):
            self.handler=handler
            super(LinuxHandler.ResumeBP,self).__init__(LinuxHandler.RESUMEBP_SYMB)
        def main(self):
            try:
                #monitor("flush")#TO FIX (ON NE DOIT PAS FLUSH ICI)
                #p ((struct task_struct*)$x20)->pid
                task=gdb.parse_and_eval("(struct task_struct*)"+LinuxHandler.RESUMEBP_TASK_REG)
                pid=int(task.dereference()["pid"])
                self.handler.resume(pid,thread())
                print("resume:",pid,thread())
                return BP_CONTINUE
            except:
                traceback.print_exc(file=sys.stdout)
                return BP_STOP
    class ExecveatBP(LinuxOSBP):
        def __init__(self,handler):
            self.handler=handler
            super(LinuxHandler.ExecveatBP,self).__init__("*(do_execveat_common+68)")
        def main(self):
            try:
                #monitor("flush")#TO FIX (ON NE DOIT PAS FLUSH ICI)
                val=gdb.parse_and_eval("filename").dereference()["name"]
                task=gdb.parse_and_eval("(struct task_struct*)$x0")
                m=re.search('"(.+)"',str(val))
                name=str(val)
                pid=int(task.dereference()["pid"])
                if m:
                    name=m.group(1)
                self.handler.execveat(pid,name)
                return BP_CONTINUE
            except:
                traceback.print_exc(file=sys.stdout)
                return BP_STOP
    class BinStatus:
        def __init__(self,fs_name) -> None:
            self.fs_name=fs_name#filesystem name
            self.filename=fs_name#binary name
            self.pids=[]
            self._threads=[]
            self.elfinfo=None
        def filled(self):
            """return if the BinStatus is associated with a elfinfo
            """
            return self.elfinfo!=None
        def isRunning(self):
            """return only if the Binary is running (the associated thread are in self._threads)
            """
            return len(self._threads)>0
        def isLoaded(self):
            """return only if the Binary is loaded (the task was created with execveat)
            """
            return len(self.pids)>0
        def addThread(self,th):
            if not th in self._threads:
                self._threads.append(th)
                self.update_elfinfo_threads()
        def removeThread(self,th):
            if th in self._threads:
                self._threads.remove(th)
                self.update_elfinfo_threads()
        def update_elfinfo_threads(self):
            if self.elfinfo!=None:
                if len(self._threads)>1:
                    self._thread=None#All threds
                    self.elfinfo.load()
                elif len(self._threads)>0:
                    self._thread=self._threads[0]#current thread
                    self.elfinfo.load()
                else:
                    self.elfinfo.unload()
        def elfi_uuid(self):
           if self.elfinfo!=None:
               return self.elfinfo.uuid()
           else:
               return "linux:self.fs_name"
        def name(self):
            return self.fs_name
    def __init__(self):
        self._bin_status={}# fs_name -> binStatus
        self._pid_map={}# pid -> binStatus
        self._thread_map={}# thread -> binStatus
        self._resumeBP=LinuxHandler.ResumeBP(self)
        self._execveateBP=LinuxHandler.ExecveatBP(self)
        self.update_resumeBP()
    def resume(self,pid,thread):
        if thread in self._thread_map.keys():
            last_bin=self._thread_map[thread]
            if pid not in last_bin.pids:
                #we are leaving
                last_bin.removeThread(thread)
                del self._thread_map[thread]
        if pid in self._pid_map.keys():
            #we are resuming to a new program
            new_bin=self._pid_map[pid]
            new_bin.addThread(thread)
            self._thread_map[thread]=new_bin
            
    def execveat(self,pid,fs_name):
        name=fs_name
        self.update_bin_status(name)
        #we are sure that self._bin_status[name] exists
        self._bin_status[name].pids.append(pid)
        if pid in self._pid_map.keys():
            #pid already exists ?!?
            self._pid_map[pid].pids.remove(pid)
        #updating pid 
        self._pid_map[pid]=self._bin_status[name]
        print("exec:",name,"->",pid)
        self.update_resumeBP()
    def switch_ExecveatBP(self,enabled):
        self._execveateBP.enabled=enabled
    def switch_ResumeBP(self,enabled):
        self._resumeBP.enabled=enabled
    def update_resumeBP(self):
        for n,b in self._bin_status.items():
            if b.filled() and b.isLoaded():
                self.switch_ResumeBP(True)
                return 
        self.switch_ResumeBP(False)
    def update_bin_status(self,name):
        if not name in self._bin_status.keys():
            self._bin_status[name]=LinuxHandler.BinStatus(name)
    def get_bin_status(self,name)-> BinStatus:
        if not name in self._bin_status.keys():
            return None
        return self._bin_status[name]

    
class LinuxElfInfo(ElfInfo):
    _LINUX_HANDLER=None
    @staticmethod
    def LINUX_HANDLER()->LinuxHandler:
        return LinuxElfInfo._LINUX_HANDLER
    @staticmethod
    def __init_handler():
        if LinuxElfInfo.LINUX_HANDLER()==None:
            LinuxElfInfo._LINUX_HANDLER= LinuxHandler()
    def __new__(cls,unix_file,fs_name):
        #initializing everything
        LinuxElfInfo.__init_handler()
        LinuxElfInfo.LINUX_HANDLER().update_bin_status(fs_name)
        bin_status=LinuxElfInfo.LINUX_HANDLER().get_bin_status(fs_name)
        elfi_uuid=bin_status.elfi_uuid()
        #bin status is necessary created
        if bin_status.elfinfo==None:
            bin_status.elfinfo=super().__new__(cls,elfi_uuid)
            bin_status.elfinfo._bin_status=bin_status
        else:
            #skiping initialization
            pass
        return bin_status.elfinfo
    def __init__(self,unix_file,fs_name):
        if self.isInitied():
            return
        #self._bin_status is defined at this point
        super(LinuxElfInfo,self).__init__(unix_file,0,False)
        self._fs_name=fs_name
        self.bin_status().filename=unix_file
    def bin_status(self)->LinuxHandler.BinStatus:
        return self._bin_status
    def pids(self):
        return self.bin_status().pids
    def __str__(self):
        return f"{self.file()}@{self._fs_name}"
class LinuxBreakpoint(ElfBp):
    def __init__(self,spec,linux_elf:LinuxElfInfo,enabled=True):
        if type(linux_elf)!=LinuxElfInfo:
            print("Bad linux_elf type:",type(linux_elf))
        super(LinuxBreakpoint,self).__init__(spec,linux_elf,enabled)

    #exemple
    def stop(self):
        print("default Linux breakpoint")
        
class linuxBpHandlerCmd (gdb.Command):
    """ Handler Information"""
    def __init__ (self):
        super (linuxBpHandlerCmd, self).__init__ (
            "linuxBpHandler",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        if LinuxElfInfo.LINUX_HANDLER!=None:
            print("bin status:")
            for n,b in LinuxElfInfo.LINUX_HANDLER._bin_status.items():
                print(n,":",b.pids,b._threads,"|",b.elfinfo)
linuxBpHandlerCmd()

        
class linuxBpHandlerSwitchOffCmd (gdb.Command):
    """ Handler Information"""
    def __init__ (self):
        super ().__init__ (
            "linuxBpHandlerOff",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        if LinuxElfInfo.LINUX_HANDLER()!=None:
            LinuxElfInfo.LINUX_HANDLER().switch_ExecveatBP(False)
            LinuxElfInfo.LINUX_HANDLER().switch_ResumeBP(False)
class linuxBpHandlerSwitchOnCmd (gdb.Command):
    """ Handler Information"""
    def __init__ (self):
        super ().__init__ (
            "linuxBpHandlerOn",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        if LinuxElfInfo.LINUX_HANDLER()!=None:
            LinuxElfInfo.LINUX_HANDLER().switch_ExecveatBP(True)
            LinuxElfInfo.LINUX_HANDLER().update_resumeBP()

linuxBpHandlerSwitchOnCmd()
linuxBpHandlerSwitchOffCmd()

class linuxBinariesRegister (gdb.Command):
    """ register binaries"""
    def __init__ (self):
        super (linuxBinariesRegister, self).__init__ (
            "linux",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        file,fs_name=arg.split(" ")
        LinuxElfInfo(file,fs_name).add_symbol_file()
linuxBinariesRegister()
class linuxBasicBreak(gdb.Command):
    """ Create a basic linux bp in"""
    def __init__ (self):
        super (linuxBinariesRegister, self).__init__ (
            "linux",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        file,fs_name=arg.split(" ")
        LinuxElfInfo(file,fs_name).add_symbol_file()
class LinuxBasicBP(LinuxBreakpoint):
    def __init__(self,spec,fs_name):
        super(LinuxExample,self).__init__(spec,fs_name)
    def stop(self):
        return BP_STOP

#example for this type of breakpoints
class LinuxExample(LinuxBreakpoint):
    def __init__(self,spec,fs_name):
         super(LinuxExample,self).__init__(spec,fs_name)
    def stop(self):
        print("example")