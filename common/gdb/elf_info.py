import gdb
import os
import sys
import elftools
import elftools.elf.elffile
import elftools.dwarf.abbrevtable
import elftools.dwarf.callframe
import gdb_mem
import traceback
class ElfInfo:
    """This class hold the information 
        to activate a elf in a context
        It also can also notify other object 
        that the elf has been updated (loaded, activeThread changed,...)
    """
    def __init__(self,elf,load_offset=0,loaded=True,thread=None):
        if not os.path.exists(elf):
            print("Invalid elf file:",elf)
        self._file=elf
        self._offset=load_offset
        self._loaded=loaded
        self._add_symbol=False
        self._thread=thread#None=All (-1 no thread)
        if self._loaded:
            gdb_mem.add_symbol_file(self._file,self._offset)
        #list of function to call when ElfInfo state is changed
        self._notify_list={}
        self._new_id=0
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
            self.add_symbole_file()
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
    def activate(self):
        """Activate the elf file for the GDB module
        """
        if self.offset()!=0:
            gdb.execute("symbol-file -o "+str(self.offset())+" "+self.file())
        else:
            gdb.execute("symbol-file "+self.file())
    def add_symbole_file(self):
        """
        register the Symbole file for GDB module (postponed if not loaded)
        """
        self._add_symbol=True
        if self.isLoaded()==False:
            print(f"{self} is not loaded")
            return
        if self.offset()!=0:
            gdb.execute("add-symbol-file -o "+str(self.offset())+" "+self.file())
        else:
            gdb.execute("add-symbol-file "+self.file())
    def _elfFile(self)-> elftools.elf.elffile.ELFFile:
        if not hasattr(self,"_elfFile_"):
            self._elfFile_file=open(self._file, 'rb')
            self._elfFile_=elftools.elf.elffile.ELFFile(self._elfFile_file)
        return self._elfFile_
    def addrOf(self,symbol):
        i_off=0
        which_s=0
        #AddrOf use an extended symbol definition
        if "@" in symbol:
            #symbol@w+offset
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
    def __str__(self):
        return self.file()
    def descr(self):
        return f"{self.file()}+{hex(self.offset())}"
if __name__ == "__main__":
    e=ElfInfo("bin/main")
    print(e.addrOf("main"))