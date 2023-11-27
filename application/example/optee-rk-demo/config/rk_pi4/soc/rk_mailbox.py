import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *
class RK_Mailbox(RK_Pio):
    
    _REG_NAMES={
       
    }
    _REG_DEFAULT={
        
    }
    def __init__(self, **kwargs):
        super(RK_Mailbox,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self.saved={}
    def handlePacket(self,p:RK_Packet):
        self.triggerGdb()
        if not p.daddr in self._REG_NAMES.keys():
            self.print_dbg_unknown(p)
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="":
            pass
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True
            