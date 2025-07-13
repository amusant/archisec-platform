from .elf_info import ElfInfo
from .elf_bp import ElfBp,BP_STOP,BP_CONTINUE
import gdb
import os
GREEN_FG="\033[92m"
BLUE_FG="\033[94m"
RED_FG="\033[91m"
DEFAULT_FG="\033[39m"
class RawElfInfo(ElfInfo):
    def __new__(cls,elf,load_offset=0,loaded=True,thread=None,_flags=[]):
        #Computing UUID
        uuid=f"raw:{elf}+{load_offset}"
        return super().__new__(cls,uuid)
    def __init__(self,elf,load_offset=0,loaded=True,thread=None,_flags=[]):
        if self.isInitied():
            return
        super().__init__(elf,load_offset,loaded,thread,_flags)
    def activate(self,**kwargs):
        super(RawElfInfo,self).activate(**kwargs)
    def descr(self):
        return f"{GREEN_FG}{self.file()}{DEFAULT_FG} + {BLUE_FG}{hex(self.offset())}{DEFAULT_FG}"

class RawElfBp(ElfBp):
    def __init__(self,spec,elfi:RawElfInfo, **kwargs):
        super(RawElfBp,self).__init__(spec,elfi, **kwargs)
    def stop(self):
        self.changeBin()
        return BP_STOP


class RawElfI_addElfI(gdb.Command):
    """ list all register ElfI"""
    def __init__ (self):
        super ().__init__ (
            "elfI",gdb.COMMAND_USER
            )
    def to_int(self,v):
        try:
            return int(v)
        except:
            return int(v,16)
    def resolve_dollar(self,v):
        if v[0]=="$":
            return os.environ[v[1:]]
        else:
            return v
    def invoke (self, arg, from_tty):
        #elfI file+offset
        #Also possible elfi id
        elfi=None
        try:#trying elfI id
            id=int(arg)
            elfi=RawElfInfo.GLOBAL_HANDLER().elfInfo_id(id)
        except:
            elf=""
            offset=0
            if "+" in arg:
                args=arg.split("+")
                elf=self.resolve_dollar(args[0])
                offset=self.to_int(args[1])
            else:
                elf=self.resolve_dollar(arg)
            elfi=RawElfInfo(elf,offset)
        elfi.activate()
        elfi.add_symbol_file()

class  RawElfI_ElfBP(gdb.Command):
    """ Create a basic elf bp"""
    def __init__ (self):
        super ().__init__ (
            "elfBp",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        RawElfBp(arg,RawElfInfo.GLOBAL_HANDLER().active())
                
RawElfI_addElfI()
RawElfI_ElfBP()

