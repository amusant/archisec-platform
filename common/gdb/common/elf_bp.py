
from typing import Any
import gdb
from .elf_info import ElfInfo
import traceback
import sys

BP_CONTINUE=False
BP_STOP=True
class ElfBp:
    """
    This class is a virtual BP that instantiate a real
    BP when necessary based on the State of the Given ElfInfo
    """
    class UnderlyingBp(gdb.Breakpoint):
        def __init__(self,elfBp):
            self._elfBP=elfBp
            self._offset=elfBp._elfi.offset()
            self._elfi=elfBp._elfi
            self._spec=elfBp._spec
            self._pc_offset=elfBp._pc_offset
            self._addr=self._elfi.addrOf(self._spec)

            print(f"Underlying Bp initied: {self._spec}@{hex(self._addr)}")
            
            super(ElfBp.UnderlyingBp,self).__init__(
                f"*{self._addr}"
            )
            self.thread
            self.enabled=False 
        def stop(self):
            try:
                self._elfi.activate(silent=True)
                out=self._elfBP._stop()
                if out==BP_CONTINUE:
                    self._elfi.deactivate(silent=True)
                return out
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
                return BP_STOP
        def __del__(self):
            self.enabled=False 
            print(f"Removing Underlying Bp {self._spec}@{hex(self._addr)}")
            #super(ElfBp.UnderlyingBp,self).__del__()
    class UnderlyingAW(gdb.Breakpoint):
        def __init__(self,elfBp):
            self._elfBP=elfBp
            self._offset=elfBp._elfi.offset()
            self._elfi=elfBp._elfi
            self._spec=elfBp._spec
            self._pc_offset=elfBp._pc_offset
            self._addr=self._elfi.addrOfVar(self._spec)

            print(f"Underlying AW initied: {self._spec}@({self._addr})")
            
            super(ElfBp.UnderlyingAW,self).__init__(
                self._addr,type=gdb.BP_WATCHPOINT,
                wp_class=gdb.WP_ACCESS
            )
            self.thread
            self.enabled=False 
        def stop(self):
            try:
                return self._elfBP._stop()
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
                return BP_STOP
        def __del__(self):
            self.enabled=False 
            print(f"Removing Underlying AW {self._spec}@({self._addr})")
            #super(ElfBp.UnderlyingBp,self).__del__()
    def __init__(self,spec,elf_i:ElfInfo,enabled=True,threads=None) -> None:
        self._elfi=elf_i
        self._spec=spec
        self._enabled=enabled
        self._bp=None
        self._pc_offset=0
        self._thread=threads
        l=lambda : self.notified()
        self._notif_id=self._elfi.register_notify(l)
        print(f"Breakpoint created with ELF({self._elfi.global_handler_id()}):{self._elfi.descr()}")
        self._update_enable()
        
    def notified(self):
        self._update_enable()
    def _create_bp(self):
        if self._elfi.is_spec_watchpoint(self._spec):
            self._bp=ElfBp.UnderlyingAW(self)
        else:
            self._bp=ElfBp.UnderlyingBp(self)
    def _init_bp(self):
        if self._bp==None:
            self._create_bp()
        else:
            if self._bp._offset!=self._elfi.offset():
                self._remove_bp()
                self._init_bp()
            else:
                #nothing to
                pass
    def _remove_bp(self):
        if self._bp!=None:
            print("deleting a BP")
            try:
                self._bp.__del__()
                del self._bp
            except:
                pass
            self._bp=None
    def _update_enable(self):
        if self._elfi.isLoaded():
            #we can create a BP
                self._init_bp()
                th=self._elfi.thread()
                if th==None:
                    self._bp.thread=self._thread
                    self._bp.enabled=self._enabled
                elif th>0:
                    self._bp.thread=th
                    if self._thread==None:
                        self._bp.enabled= (self._enabled)
                    else:
                        self._bp.enabled= (th==self._thread and self._enabled)
        else:
            self._remove_bp()
    def changeBin(self):
        """Activate the symbol context needed for 
        GDB functions
        """
        self._elfi.activate() 
    def _stop(self):
        return self.stop()
    def __setattr__(self, __name: str, __value: Any) -> None:
        if __name[0]=="_":
            super().__setattr__(__name,__value)
        elif __name=="thread":
            self._thread=__value
            self._update_enable()
        elif __name=="enabled":
            self._enabled=__value
            self._update_enable()
        else:
            super(ElfBp,self).__setattr__(__name,__value)
    
    def __getattr__(self, __name: str) -> Any:
        if __name[0]=="_":
            return super(ElfBp,self).__getattr__(__name)
        elif __name=="thread":
            return self._thread
        elif __name=="enabled":
            return self._enabled
        else:
            return super(ElfBp,self).__getattr__(__name)
        
    def __del__(self):
        self._elfi.unregister_notify(self._notif_id)
        self._remove_bp()
    #USER OVERIDABLE FUNCTION
    
    def stop(self):
        print("Default Stop for ElfBp")
        return BP_STOP
    
