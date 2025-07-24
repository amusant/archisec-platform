import m5
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from ..rk_device import *
import traceback
class RK_efuse(RK_Pio):
    #PowerManagementUnit
    _REG_NAMES={
        0x0000: "EFUSE_CTRL" ,#efuse control register default:0x00000000
        0x0004: "EFUSE_DOUT" ,#efuse data out register default:0x00000000
        0x0008: "EFUSE_RF" ,#efuse redundancy bit used indicator register default:0x00000000
        0x0010: "EFUSE_JTAG_PASS" ,#Jtag password default:0x0cf7680a
        0x0014: "EFUSE_STROBE_FINISH_CTRL" ,#efuse strobe finish control register default:0x00009003
    }
    _REG_DEFAULT={
        "EFUSE_CTRL":0x0,
        "EFUSE_DOUT":0x0,
        "EFUSE_RF":0x0,
        "EFUSE_JTAG_PASS":0x0cf7680a,
        "EFUSE_STROB_FINISH_CTRL":0x00009003,
    }
    def __init__(self, amba_id=0x0,secure=False,**kwargs):
        super(RK_efuse,self).__init__(amba_id=amba_id,**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._secure=secure
    def startup(self):
        super().startup()
        pass

    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            self.print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        
        if reg=="":
            pass
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.print_dbg_reg(p,reg)
        return True
       