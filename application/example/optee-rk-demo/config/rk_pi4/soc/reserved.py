import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *
class RK_Reserved(RK_Pio):
    
    _REG_NAMES={
    }
    _REG_DEFAULT={
    }
    def __init__(self, **kwargs):
        self.amba_id=0
        super(RK_Reserved,self).__init__(**kwargs)
    def handlePacket(self,p:RK_Packet):
        print(f"{str(self)}:{str(p)}")
        self.triggerGdb()
        