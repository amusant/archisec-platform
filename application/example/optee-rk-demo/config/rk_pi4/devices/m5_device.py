import m5
import os
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *
class M5_Device(RK_Pio):
    
    _REG_NAMES={

    }
    _REG_DEFAULT={
        
    }
    def __init__(self, **kwargs):
        super(M5_Device,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        

    def handlePacket(self,p:RK_Packet):
        
        root=self._parent._parent._parent
        if p.daddr==0:
            #self.triggerGdb()
            if p.isRead():
                p.set_int(0xdeadbeef)
        else:
            self.triggerGdb()
        self.print(f"{str(self)}:{p.daddr:x}:{p.RorW()}:0x{p.to_int():x}")