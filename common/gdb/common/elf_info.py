import gdb
import os
import sys
import elftools
import elftools.elf.elffile
import elftools.dwarf.abbrevtable
import elftools.dwarf.callframe
import common.gdb_mem as gdb_mem
import traceback
from common.elf_handler import GlobalElfHandler
GREEN_FG="\033[92m"
BLUE_FG="\033[94m"
RED_FG="\033[91m"
DEFAULT_FG="\033[39m"
class ElfInfo:
    """This class hold the information 
        to activate a elf in a context
        It also can also notify other object 
        that the elf has been updated (loaded, activeThread changed,...)
    """
    @staticmethod
    def GLOBAL_HANDLER()->GlobalElfHandler:
        #can only produce one handler
        return GlobalElfHandler()
    def global_handler_id(self):
        return self._global_handler_id
    def __new__(cls,_elfi_uuid):
        elfi_from_h=ElfInfo.GLOBAL_HANDLER().elfInfo_uuid(_elfi_uuid)
        if elfi_from_h==None:
            elfi=super().__new__(cls)
            elfi._elfi_uuid=_elfi_uuid
            return elfi
        else:
            return elfi_from_h
    def isInitied(self):
        if not hasattr(self,"_initied"):
            return False
        """
        check if a ElfInfo is initied
        Returns:
            bool: is already initied
        """
        return self._initied
    def __init__(self,elf,load_offset=0,loaded=True,thread=None,_flags=[]):
        if self.isInitied():
            return
        eelf=os.path.expandvars(elf)
        if not os.path.exists(eelf) or not os.path.isfile(eelf):
            print("Invalid elf file:",eelf)
            return
        self._file=eelf
        self._offset=load_offset
        self._loaded=loaded
        self._add_symbol=False
        self._thread=thread#None=All (-1 no thread)
        self._flags=set(_flags)
        self._global_handler_id=ElfInfo.GLOBAL_HANDLER().register(self,self.uuid())
        if self._loaded:
            gdb_mem.add_symbol_file(self._file,self._offset)
        #list of function to call when ElfInfo state is changed
        self._notify_list={}
        self._new_id=0
        self._initied=True
    def flags(self):
        return list(self._flags)
    def is_symbole_active(self):
        return self._add_symbol
    def file(self)-> str:
        return self._file
    def offset(self):
        return self._offset
    def isLoaded(self):
        return self._loaded
    def load(self,offset=None):
        self._loaded=True
        if offset!=None:
            self._offset=offset
        print(f"Loading: {self.file()} @ {hex(self._offset)}")
        self.register()
        if self.is_symbole_active():
            self.add_symbol_file()
        self.notify()
    def unload(self):
        self._loaded=False
        self.notify()
    def notify(self):
        for id,f in self._notify_list.items():
            try:
                f()
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
                print("a notification failed")
    def register_notify(self,f):
        """add a function to the notify list
            this function will be called when the ElfInfo is Modified
        Args:
            f (function): _description_

        Returns:
            int : notification_id (is used to unregister a function)
        """
        id=self._new_id
        self._new_id+=1
        self._notify_list[id]=f
        return id
    def unregister_notify(self,notify_id):
        del self._notify_list[notify_id]
    def thread(self):
        """
            return active thread for elf
        Returns:
            int: None correspond to all thread, -1 to No thread
        """
        return self._thread
    def changeThread(self,th):
        self._thread=th
        self.notify()
    def register(self):
        gdb_mem.add_symbol_file(self._file,self._offset)
    def unregister(self):
        print("not implemented")
    def activate(self,silent=False):
        self.GLOBAL_HANDLER()._activate(self.global_handler_id(),silent)
        """Activate the elf file for the GDB module
        """
        if self.offset()!=0:
            gdb.execute("symbol-file -o "+str(self.offset())+" "+self.file())
        else:
            gdb.execute("symbol-file "+self.file())
    def deactivate(self,silent=False):
       if(self.GLOBAL_HANDLER().active()==self):
           self.GLOBAL_HANDLER()._deactivate(self.global_handler_id(),silent)
           gdb.execute("symbol-file ")
        
    def _add_symbol_file(self):
        #low level add symbol file
        print("adding symbol from ",self.descr())
        if self.offset()!=0:
            gdb.execute("add-symbol-file -o "+str(self.offset())+" "+self.file())
        else:
            gdb.execute("add-symbol-file "+self.file())
    def add_symbol_file(self):
        """
        register the Symbole file for GDB module (postponed if not loaded)
        """
        self._add_symbol=True
        if self.isLoaded()==False:
            print(f"{self} is not loaded")
            return
        self._add_symbol_file()
    def _elfFile(self)-> elftools.elf.elffile.ELFFile:
        if not hasattr(self,"_elfFile_"):
            self._elfFile_file=open(self._file, 'rb')
            self._elfFile_=elftools.elf.elffile.ELFFile(self._elfFile_file)
        return self._elfFile_
    def addrOfVar(self,_symbol):
        v_off=0
        if "+" in _symbol:
            #spec+offset
            e=_symbol.split("+")
            _symbol=e[0]
            v_off=int(e[1]) 
        
        #decoding
        self.activate()
        symbol=_symbol.replace("#","")
        dec_value=gdb.parse_and_eval(symbol)
        sizeof=dec_value.type.sizeof
        addr=int(dec_value.address)
        return f"(*((char[{sizeof}]*)(0x{addr+v_off:x})))"
    def addrOf(self,_symbol:str):
        symbol=_symbol.replace("#","")
        i_off=0
        which_s=0
        #AddrOf use an extended symbol definition
        if "@" in symbol:
            #symbol@which+offset
            e=symbol.split("@")
            symbol=e[0]
            if "+" in e[1]:
                s=e[1].split("+")
                i_off=int(s[1])
                e[1]=s[0]
            which_s=int(e[1])
                
        elif "+" in symbol and ":" in symbol:
            #file:line+offset
            e=symbol.split("+")
            symbol=e[0]
            i_off=int(e[1])
        
            
        self.activate()
       
        decoded=gdb.decode_line(symbol)
        if decoded!=None and decoded[1]!=None:
            pc=decoded[1][which_s].pc
            i_size=4
            return pc+i_off*i_size
        else:
            return None
    def is_spec_watchpoint(self,spec):
        return "#" in spec
    def __str__(self):
        return self.file()
    def descr(self):
         return f"{GREEN_FG}{self.file()}{DEFAULT_FG} + {BLUE_FG}{hex(self.offset())}{DEFAULT_FG}"
    def uuid(self):
        """
        this is used everywhere to identify elfs
        different instance of the same elf should have different UUID
        if they don't share the same address space
        elf_uuid can not change easily
        """
        return self._elfi_uuid
if __name__ == "__main__":
    e=ElfInfo("bin/main")
    print(e.addrOf("main"))