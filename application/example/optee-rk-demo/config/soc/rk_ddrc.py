import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_device import *#rk_device
class RK_DDRC(RK_Pio):
    
    _REG_NAMES={
       
    }
    _REG_DEFAULT={
 
    }
    def __init__(self, **kwargs):
        super(RK_DDRC,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._unknown_reg={}
        self.saved={}
    def handleDummy(self,p:RK_Packet):
        if p.isRead():
            if p.daddr in self._unknown_reg.keys():
                    p.set_int(self._unknown_reg[p.daddr])
        else:
            self._unknown_reg[p.daddr] =p.to_int()
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            if p.daddr==0x32c:
                p.set_int(((1<<3)|(1<<21)))
            elif p.daddr==0x2150:
                #self.triggerGdb()
                self.handleDummy(p)
            elif p.daddr==0xab8:#memory training complete
                p.set_int(((1<<20)|(1<<21))) #bit 6 has to be zero
            else:
                self.handleDummy(p)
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