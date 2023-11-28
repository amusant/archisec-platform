import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *
class RK_HDMI(RK_Pio):
    
    _REG_NAMES={

    }
    _REG_DEFAULT={
        
    }
    def __init__(self, **kwargs):
        super(RK_HDMI,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        
    def handleUnkownReg(self,p:RK_Packet):
        
        if p.daddr==0x3004:
            if p.isRead():
                p.set_int(0x0)#not plugin
        #self.triggerGdb()
        self.print(f"{str(self)}:UNKNOWN_REG[0x{p.daddr//4:x}]:{p.RorW()}:0x{p.to_int():x}",output=["gem5"])
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            #If we want to configure it, its real address is 0xff980000+0x0100*4 (p. 165)
            self.handleUnkownReg(p)
            
            return False
        #REG name
        reg=self._REG_NAMES[p.daddr]
        #reg dispatch
        if reg=="":
            #self.triggerGdb()
            pass
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")