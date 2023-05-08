
from typing import Any
import gdb
from elf_info import ElfInfo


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
            self._elf=elfBp._elfi.file()
            self._spec=elfBp._spec
            self._pc_offset=self._pc_offset
            self._addr=self._elfi.addrOf(self._spec)
            super(ElfBp.UnderlyingBp,self).__init__(
                "f*{self._addr}"
            )
            self.enabled=False 
        def stop(self):
            return self._elfBP._stop()
    def __init__(self,spec,elf_i:ElfInfo,enabled=True) -> None:
        self._elfi=elf_i
        self._spec=spec
        self._enabled=enabled
        self._bp=None
        self._pc_offset=0
        self._thread=None
        l=lambda : self.notified()
        self._notif_id=self._elfi.register_notify(l)
    def notified(self):
        self._update_enable()
    def _init_bp(self):
        if self._bp==None:
            self._bp=ElfBp.UnderlyingBp(self)
        else:
            if self._bp._offset!=self._elfi.offset():
                self._remove_bp()
                self._init_bp()
    def _remove_bp(self):
        if self._bp!=None:
            del self._bp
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
                    self._bp.enabled=th==self._thread and self._enabled
        else:
            self._remove_bp()
    def changeBin(self):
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
            pass
    
    def __getattr__(self, __name: str) -> Any:
        if __name[0]=="_":
            return super().__getattr__(__name)
        else:
            return super().__getattr__(__name)
        
    def __del__(self):
        self._elfi.unregister_notify(self._notif_id)
        self._remove_bp()
    #USER OVERIDABLE FUNCTION
    
    def stop(self):
        print("Default Stop for ElfBp")
        return BP_STOP