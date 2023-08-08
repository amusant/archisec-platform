from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_realview import fakePioDevice
class RK_PMUCRU(PyAmbaPioDevice):
    
    _REG_NAMES={
        0x0000:"PMUCRU_PPLL_CON0", # PPLL configuration register0, defaut: 0x000000a9
        0x0004:"PMUCRU_PPLL_CON1", # PPLL configuration register1, defaut: 0x00001203
        0x0008:"PMUCRU_PPLL_CON2", # PPLL configuration register2, defaut: 0x0000031f
        0x000c:"PMUCRU_PPLL_CON3", # PPLL configuration register3, defaut: 0x00000008
        0x0010:"PMUCRU_PPLL_CON4", # PPLL configuration register4, defaut: 0x00000007
        0x0014:"PMUCRU_PPLL_CON5", # PPLL configuration register5, defaut: 0x00007f00
        0x0080:"PMUCRU_CLKSEL_CON0", # Internal clock select and divide register0, defaut: 0x00000706
        0x0084:"PMUCRU_CLKSEL_CON1", # Internal clock select and divide register1, defaut: 0x00001986
        0x0088:"PMUCRU_CLKSEL_CON2", # Internal clock select and divide register2, defaut: 0x00000303
        0x008c:"PMUCRU_CLKSEL_CON3", # Internal clock select and divide register3, defaut: 0x00000003
        0x0090:"PMUCRU_CLKSEL_CON4", # Internal clock select and divide register4, defaut: 0x000002dc
        0x0094:"PMUCRU_CLKSEL_CON5", # Internal clock select and divide register5, defaut: 0x00000200
        0x0098:"PMUCRU_CLKFRAC_CON0", # Internal clock select and divide register6, defaut: 0x0bb8ea60
        0x009c:"PMUCRU_CLKFRAC_CON1", # Internal clock select and divide register7, defaut: 0x0bb8ea60
        0x0100:"PMUCRU_CLKGATE_CON0", # Internal clock gating register0, defaut: 0x00000000
        0x0104:"PMUCRU_CLKGATE_CON1", # Internal clock gating register1, defaut: 0x00000000
        0x0108:"PMUCRU_CLKGATE_CON2", # Internal clock gating register2, defaut: 0x00000000
        0x0110:"PMUCRU_SOFTRST_CON0", # Internal software reset control register0, defaut: 0x00000024
        0x0114:"PMUCRU_SOFTRST_CON1", # Internal software reset control register1, defaut: 0x00000000
        0x0120:"PMUCRU_RSTNHOLD_CON0", # Internal reset hold control register0, defaut: 0x00000000
        0x0124:"PMUCRU_RSTNHOLD_CON1", # Internal reset hold control register1, defaut: 0x00000000
        0x0130:"PMUCRU_GATEDIS_CON0", # Internal gate disable control register0, defaut: 0x00000000
    }
    _REG_DEFAULT={
        "PMUCRU_PPLL_CON0": 0x000000a9,
        "PMUCRU_PPLL_CON1": 0x00001203,
        "PMUCRU_PPLL_CON2": 0x0000031f,
        "PMUCRU_PPLL_CON3": 0x00000008,
        "PMUCRU_PPLL_CON4": 0x00000007,
        "PMUCRU_PPLL_CON5": 0x00007f00,
        "PMUCRU_CLKSEL_CON0": 0x00000706,
        "PMUCRU_CLKSEL_CON1": 0x00001986,
        "PMUCRU_CLKSEL_CON2": 0x00000303,
        "PMUCRU_CLKSEL_CON3": 0x00000003,
        "PMUCRU_CLKSEL_CON4": 0x000002dc,
        "PMUCRU_CLKSEL_CON5": 0x00000200,
        "PMUCRU_CLKFRAC_CON0": 0x0bb8ea60,
        "PMUCRU_CLKFRAC_CON1": 0x0bb8ea60,
        "PMUCRU_CLKGATE_CON0": 0x00000000,
        "PMUCRU_CLKGATE_CON1": 0x00000000,
        "PMUCRU_CLKGATE_CON2": 0x00000000,
        "PMUCRU_SOFTRST_CON0": 0x00000024,
        "PMUCRU_SOFTRST_CON1": 0x00000000,
        "PMUCRU_RSTNHOLD_CON0": 0x00000000,
        "PMUCRU_RSTNHOLD_CON1": 0x00000000,
        "PMUCRU_GATEDIS_CON0": 0x00000000,
    }
    def __init__(self, **kwargs):
        super(RK_PMUCRU,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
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
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="PMUCRU_PPLL_CON2":
            if p.isRead():
                #self.triggerGdb()
                p.set_int(self.regs[reg]|(1<<31))
            else:
                #self.triggerGdb()
                self.regs[reg]=p.to_int()|(1<<31) #PLL is locked
        elif reg =="PMUCRU_SOFTRST_CON0":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True
            