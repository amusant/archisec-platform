import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *
class RK_CCI(RK_Pio):
    
    _REG_NAMES={

    }
    _REG_DEFAULT={

    }
    def __init__(self, **kwargs):
        super(RK_CCI,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self.saved={}
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            return self.HandleUnknownReg(p)
        reg=self._REG_NAMES[p.daddr]
        return self.HandleReg(reg,p)
    def HandleReg(self,reg,p:RK_Packet):
        if reg=="":
            pass
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.print(f"{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True
    def HandleUnknownReg(self,p:RK_Packet):
        #self.triggerGdb()
        if p.daddr==0xfe0:
            if p.isRead():
                p.set_int(0x22)
        elif p.daddr==0xfe4:
            if p.isRead():
                p.set_int(0x04)
        else:
            pass
        self.print(f"UNKNOWN_REG[0x{p.daddr:x}]:{p.RorW()}{p.size()}:0x{p.to_int():x}",output=["file"])
        
    