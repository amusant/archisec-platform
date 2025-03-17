#from elf_info import ElfInfo
import gdb
import os
GREEN_FG="\033[92m"
BLUE_FG="\033[94m"
RED_FG="\033[91m"
DEFAULT_FG="\033[39m"

class GlobalElfHandler:
    __handler=None
    #ID are user-frindly notation
    #UUID allow to identiy each instance in a reliable way
    #elfs:dict[int,ElfInfo]
    def __new__(cls):
        if GlobalElfHandler.__handler is None:
            print("Elf Global handler __new__")
            GlobalElfHandler.__handler=super().__new__(cls)
        return GlobalElfHandler.__handler
    @staticmethod
    def instance():
        return GlobalElfHandler()
    def __init__(self):
        if hasattr(self,"_initied"):
            return
        print("Elf Global handler initied")
        self.elfs={}
        self.last_id=0
        self.active_id=None
        self._initied=True
    def activate(self,id):
        if self.active_id!=id:
            if id in self.elfs:
                self.elfInfo_id(id).activate()
    def add_symbol(self,id):
        if self.active_id!=id:
            if id in self.elfs:
                self.elfInfo_id(id)._add_symbol_file()
    def _activate(self,id,silent=False):
        #internal activation routine
        if id in self.elfs:
            if self.active_id!=id:
                self.active_id=id
                if(not silent):
                    print(f"Activated ELF({self.active_id}) : {self.active().descr()}")
    def _deactivate(self,id,silent=False):
        if self.active_id==id:
                if(not silent):
                    print(f"Dectivating ELF({self.active_id}) : {self.active().descr()}")
                self.active_id=None
    def active(self):
        #return ElfInfo
        return self.elfInfo_id(self.active_id)
    def register(self,elfi,uuid=None):
        if uuid==None:
            uuid=elfi.uuid()
        if self.elfInfo_uuid(uuid)==None:
            id=self.last_id
            self.elfs[id]=elfi
            self.last_id+=1
            print(f"ELF({id}):{uuid} registered")
            print(f"\t flags={elfi.flags()}")
            return id
        else:
            return None
    def elfInfo_id(self,id):
        #get elfi using handler id
        if id in self.elfs:
            return self.elfs[id]
        else:
            return None
    def elfInfo_name(self,file):
        #elfinfo using file name
        l=self.elfs.values()
        file_l= [e.file() for e in l]
        if file in file_l:
            return l[file_l.index(file)]
        else:
            return None
    def elfInfo_uuid(self,uuid):
        #elfinfo using uuid
        l=list(self.elfs.values())
        uuid_l= [e.uuid() for e in l]
        if uuid in uuid_l:
            return l[uuid_l.index(uuid)]
        else:
            return None
    def elfInfo_flag(self,flag):
        #elfinfo using flags
        for elfi in self.elfs.values():
            if flag in elfi._flags:
                return elfi
        else:
            return None
    def listElfi(self):
        # id: \t file() + offset , loaded(L)=1/0,add_Symbol(S)=1/0,Thread(T)=
        print("ElfI list:")
        for id,elf in self.elfs.items():
            print(f"{id}\t{elf.descr()}, L={elf.isLoaded()},T={elf.thread()},S={elf.is_symbole_active()}")
    def remove(self,id):
        elfi=self.elfInfo_id(id)
        if elfi!=None:
            elfi._global_handler_id=None
            del self.elfs[id]
            if id==self.active_id:
                new_id=0
                if len(self.elfs.keys())>0:
                    new_id=self.elfs.keys()[0]
                else:
                    new_id=self.last_id
                self.activate(new_id)

class ElfI_ListElfI(gdb.Command):
    """ list all register ElfI"""
    def __init__ (self):
        super ().__init__ (
            "listElfI",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        GlobalElfHandler().listElfi()
        
class ElfI_ActivateElfI(gdb.Command):
    """ list all register ElfI"""
    def __init__ (self):
        super ().__init__ (
            "selectElfI",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        GlobalElfHandler().activate(int(arg))

class ElfI_AddSymbolElfI(gdb.Command):
    """ list all register ElfI"""
    def __init__ (self):
        super ().__init__ (
            "addSymbolElfI",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        GlobalElfHandler().add_symbol(int(arg))


ElfI_ListElfI()
ElfI_ActivateElfI()
ElfI_AddSymbolElfI()