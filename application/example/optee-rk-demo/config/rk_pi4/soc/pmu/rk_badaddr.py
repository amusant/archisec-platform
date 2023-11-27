import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *#rk_device
class RK_BadAddr(RK_Pio):
    
    _REG_NAMES={

    }
    _REG_DEFAULT={
       
    }
    
    
   
    #PHY_REGS => 0x2000 to 0x2efc
    
    def __init__(self, **kwargs):
        super(RK_BadAddr,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._reg_names={}
        self._unknown_reg={}
        self.saved={}
        self.amba_id=0x0
        #self.interrupt=ArmSPI(num=)
    def handleDummy(self,p:RK_Packet):
        if p.isRead():
            if p.daddr in self._unknown_reg.keys():
                    p.set_int(self._unknown_reg[p.daddr])
        else:
            self._unknown_reg[p.daddr] =p.to_int()
    def handlePacket(self,p:RK_Packet):
        if p.isRead():
            p.set_int(0x0)
        self.print(f"{str(self)}[0x{p.daddr:x}]:{p.RorW()}{p.size()}:0x{p.to_int():x}")