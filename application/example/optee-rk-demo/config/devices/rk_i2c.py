from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.TestPio import *
from m5.objects.TestAmba import *
from rk_realview import fakePioDevice
class RK_I2C(TestAmbaDevice):
    
    _REG_NAMES={
        0x0000:"RKI2C_CON", # control register, defaut: 0x00000000
        0x0004:"RKI2C_CLKDIV", # clock divider register, defaut: 0x00000001
        0x0008:"RKI2C_MRXADDR", # the slave address accessed for master rx mode, defaut: 0x00000000
        0x000c:"RKI2C_MRXRADDR", # the slave register addressaccessed for master rx mode, defaut: 0x00000000
        0x0010:"RKI2C_MTXCNT", # master transmit count, defaut: 0x00000000
        0x0014:"RKI2C_MRXCNT", # master rx count, defaut: 0x00000000
        0x0018:"RKI2C_IEN", # interrupt enable register, defaut: 0x00000000
        0x001c:"RKI2C_IPD", # interrupt pending register, defaut: 0x00000000
        0x0020:"RKI2C_FCNT", # finished count, defaut: 0x00000000
        0x0024:"RKI2C_SCL_OE_DB", # slave hold debounce configureregister, defaut: 0x00000020
        0x0100:"RKI2C_TXDATA0", # I2C tx data register 0 , defaut: 0x00000000
        0x0104:"RKI2C_TXDATA1", # I2C tx data register 1, defaut: 0x00000000
        0x0108:"RKI2C_TXDATA2", # I2C tx data register 2, defaut: 0x00000000
        0x010c:"RKI2C_TXDATA3", # I2C tx data register 3, defaut: 0x00000000
        0x0110:"RKI2C_TXDATA4", # I2C tx data register 4, defaut: 0x00000000
        0x0114:"RKI2C_TXDATA5", # I2C tx data register 5, defaut: 0x00000000
        0x0118:"RKI2C_TXDATA6", # I2C tx data register 6, defaut: 0x00000000
        0x011c:"RKI2C_TXDATA7", # I2C tx data register 7, defaut: 0x00000000
        0x0200:"RKI2C_RXDATA0", # I2C rx data register 0, defaut: 0x00000000
        0x0204:"RKI2C_RXDATA1", # I2C rx data register 1, defaut: 0x00000000
        0x0208:"RKI2C_RXDATA2", # I2C rx data register 2, defaut: 0x00000000
        0x020c:"RKI2C_RXDATA3", # I2C rx data register 3, defaut: 0x00000000
        0x0210:"RKI2C_RXDATA4", # I2C rx data register 4, defaut: 0x00000000
        0x0214:"RKI2C_RXDATA5", # I2C rx data register 5, defaut: 0x00000000
        0x0218:"RKI2C_RXDATA6", # I2C rx data register 6, defaut: 0x00000000
        0x021c:"RKI2C_RXDATA7", # I2C rx data register 7, defaut: 0x00000000
        0x0220:"RKI2C_ST", # status debug register, defaut: 0x00000000
    }
    _REG_DEFAULT={
        "RKI2C_CON": 0x00000000,
        "RKI2C_CLKDIV": 0x00000001,
        "RKI2C_MRXADDR": 0x00000000,
        "RKI2C_MRXRADDR": 0x00000000,
        "RKI2C_MTXCNT": 0x00000000,
        "RKI2C_MRXCNT": 0x00000000,
        "RKI2C_IEN": 0x00000000,
        "RKI2C_IPD": 0x00000000,
        "RKI2C_FCNT": 0x00000000,
        "RKI2C_SCL_OE_DB": 0x00000020,
        "RKI2C_TXDATA0": 0x00000000,
        "RKI2C_TXDATA1": 0x00000000,
        "RKI2C_TXDATA2": 0x00000000,
        "RKI2C_TXDATA3": 0x00000000,
        "RKI2C_TXDATA4": 0x00000000,
        "RKI2C_TXDATA5": 0x00000000,
        "RKI2C_TXDATA6": 0x00000000,
        "RKI2C_TXDATA7": 0x00000000,
        "RKI2C_RXDATA0": 0x00000000,
        "RKI2C_RXDATA1": 0x00000000,
        "RKI2C_RXDATA2": 0x00000000,
        "RKI2C_RXDATA3": 0x00000000,
        "RKI2C_RXDATA4": 0x00000000,
        "RKI2C_RXDATA5": 0x00000000,
        "RKI2C_RXDATA6": 0x00000000,
        "RKI2C_RXDATA7": 0x00000000,
        "RKI2C_ST": 0x00000000,
    }
    def __init__(self, **kwargs):
        super(RK_I2C,self).__init__(**kwargs)
        self._regs=self._REG_DEFAULT.copy()
        self._file=None
        self._gdb_enabled=True
    def sendToGdb(self,msg): 
        root=self._parent._parent._parent
        root.system.workload.sendToGdb(msg)
    def triggerGdb(self): 
        if self._gdb_enabled:
            root=self._parent._parent._parent
            root.system.workload.triggerGDB(7,0,"",0)
    def writeToFile(self, string):
        if self._file==None:
            self._file=open(os.path.join(m5.options.outdir,str(self)),"w")
        self._file.write(string)
        self._file.flush()
    def handlePacket(self,p):
        p2=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        p=p2
        if not p.daddr in self._REG_NAMES.keys():
            print("error unknow register:",hex(p.daddr))
            return False
        #REG name
        reg=self._REG_NAMES[p.daddr]
        #reg dispatch
        if reg=="RKI2C_IPD":
            #self.triggerGdb()
            if p.isRead():
                p.set_int(self._regs[reg]|(0x4))
            else:
                self._regs[reg]=p.to_int()
        else:
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self._regs[reg]:x}-0x{p.to_int():x}")
            