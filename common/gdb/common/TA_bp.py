import common.ta_bootstrap as ta_bootstrap
import gdb
import re
import os
import traceback,sys
from .elf_info import ElfInfo,GREEN_FG,BLUE_FG,RED_FG,DEFAULT_FG
from .elf_bp import ElfBp
sys.setrecursionlimit(500)


class TALoadingHander:
    class TALoader(ta_bootstrap.TAEntryBreakpoint):
        def __init__(self,handler):
            self.handler=handler
            super(TALoadingHander.TALoader,self).__init__(None,handler._tee_bin)
        def main(self,args):
            #gdb.execute("monitor debug_flag:Exec:on")
            self.handler.ta_entry(self._uuid,self._entry_func)
            return ta_bootstrap.BP_CONTINUE
    class TAUnloader(ta_bootstrap.TAExitBreakpoint):
        def __init__(self,handler):
            self.handler=handler
            super(TALoadingHander.TAUnloader,self).__init__(None,handler._tee_bin)
        def main(self,args):
            #gdb.execute("monitor debug_flag:Exec:off")
            self.handler.ta_exit(self._uuid)
            return ta_bootstrap.BP_CONTINUE

    class TAStatus:
        """This is a Tool class to hold uuid and state of running TA
        As they are notified by the the TEE (we may lack the elf associated with them)
        """
        def __init__(self,uuid):
            self.uuid=uuid
            self.filename=uuid+".ta"
            self._executing=False
            self.entry_func=0
            self.elfinfo=None
        def offset(self):
            entry_ta=0
            file= (self.filename.replace(".ta",".map") if ".ta" in self.filename 
                   else self.filename.replace(".elf",".map") )
            with open(file,"r") as f:
                for l in f.readlines():
                    m=re.match(".+ (0x[a-f\d]+) +__ta_entry",l)
                    if m:
                        entry_ta=int(m.group(1),16)
            return self.entry_fun-entry_ta
        def update_elfinfo(self):
            if self.elfinfo!=None:
                #this with automatically notified related
                #Breakpoint
                self.elfinfo._thread=self._thread
                if self._executing:
                    self.elfinfo.load(self.offset())
                else:
                    self.elfinfo.unload()   
        def setExecuting(self,val,thread=None):
            self._executing=val
            self._thread=thread
            self.update_elfinfo()
        def elfi_uuid(self):
            return f"ta:{self.uuid}"
        def descr(self):
            return f"exec:{self._executing},ta_entry:{self.entry_func}"
    #Handler init
    def __init__(self):
        TEE_ELF=os.environ["TEE_ELF"]
        if TEE_ELF==None:
            print("Error please define environment variable TEE_ELF")
        self._tee_bin=TEE_ELF
        self._ta_status={}
        self._loader=TALoadingHander.TALoader(self)
        self._unloader=TALoadingHander.TAUnloader(self)
    def update_ta_status(self,uuid):
        if not uuid in self._ta_status.keys():
            self._ta_status[uuid]=TALoadingHander.TAStatus(uuid)
    def ta_entry(self,uuid,entry_func):
        self.update_ta_status(uuid)
        self._ta_status[uuid].entry_fun=entry_func
        self._ta_status[uuid].setExecuting(True)
    def ta_exit(self,uuid):
        self.update_ta_status(uuid)
        self._ta_status[uuid].setExecuting(False)
    def get_ta_status(self,uuid):
        #return None if not found
        if not uuid in self._ta_status.keys():
            return None
        return self._ta_status[uuid]
   
class TAElfInfo(ElfInfo):
    TA_HANDLER=None
    @staticmethod
    def __init_handler():
        if TAElfInfo.TA_HANDLER==None:
            TAElfInfo.TA_HANDLER=TALoadingHander()
    def __new__(cls,ta_file):
        res=os.path.basename(ta_file).split(".")
        uuid=res[0]
        #initializing everything
        TAElfInfo.__init_handler()
        TAElfInfo.TA_HANDLER.update_ta_status(uuid)
        ta_status=TAElfInfo.TA_HANDLER.get_ta_status(uuid)
        elfi_uuid=ta_status.elfi_uuid()
        #Ta status is necessary created
        if ta_status.elfinfo==None:
            ta_status.elfinfo=super().__new__(cls,elfi_uuid)
            ta_status.elfinfo._ta_status=ta_status
        else:
            #skiping initialization
            pass
        return ta_status.elfinfo
    def __init__(self,ta_file):
        if self.isInitied():
            return
        
        path=os.path.abspath(ta_file)
        #self._ta_status is defined at this point
        file=path.split(".")[0]+".elf"
        super(TAElfInfo,self).__init__(file,0,False)
        self._ta_status.filename=self.ta_file()
    def __del__(self):
        self.ta_status.elfinfo=None
        super(TAElfInfo,self).__del__()
    def ta_status(self)->TALoadingHander.TAStatus:
        #cannot be None
        return self._ta_status
    def uuid(self)->str:
        return self.ta_status().uuid
    def ta_file(self):
        return self.file().split(".")[0]+".ta"
    def descr(self):
        return f"{GREEN_FG}{self.file()}{DEFAULT_FG} + {BLUE_FG}{self.ta_status().descr()}{DEFAULT_FG}"
    

class TABreakpoint(ElfBp):
    """
    This is the class from which Trusted Application Breakpoint have to be inherited
    """
    def __init__(self,spec,taelf:TAElfInfo,enabled=True):
        if type(taelf)!=TAElfInfo:
            print("Bad taelf type:",type(taelf))
        super(TABreakpoint,self).__init__(spec,taelf,enabled)
    def uuid(self):
        return self._elfi.uuid()
    def stop(self):
        print("default user function")
        return ta_bootstrap.BP_STOP
   


class TAExemple(TABreakpoint):
    def __init__(self,spec,taelf:TAElfInfo):
         super(TAExemple,self).__init__(spec,taelf,False)
    def stop(self):
        print("example")
        return ta_bootstrap.BP_STOP
class TAExemple(TABreakpoint):
    def __init__(self,spec,taelf:TAElfInfo):
         super(TAExemple,self).__init__(spec,taelf,False)
    def stop(self):
        print("example")
        return ta_bootstrap.BP_STOP

class register_ta_cmd(gdb.Command):
    """register a new ta"""
    def __init__ (self):
        super (register_ta_cmd, self).__init__ (
            "optee_ta",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        TAElfInfo(arg).add_symbol_file()
register_ta_cmd()

class breakpoint_ta_cmd(gdb.Command):
    """Ta Breakpoint """
    def __init__ (self):
        super (register_ta_cmd, self).__init__ (
            "ta_b",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        #Ta breakpoint is binary invariant and use elf BP
        pass