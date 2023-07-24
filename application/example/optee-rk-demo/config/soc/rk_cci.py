from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_realview import fakePioDevice
class RK_CCI(PyAmbaPioDevice):
    
    _REG_NAMES={

    }
    _REG_DEFAULT={

    }
    def __init__(self, **kwargs):
        super(RK_CCI,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._file=None
        self._gdb_enabled=True
    def sendToGdb(self,msg): 
        root=self._parent._parent._parent
        root.system.workload.sendToGdb(msg)
    def printToGem5(self,msg):
        print(f"{str(self)}:{msg}",end='')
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
            return self.HandleUnknownReg(p)
        reg=self._REG_NAMES[p.daddr]
        return self.HandleReg(reg,p)
    def HandleReg(self,reg,p):
        if reg=="":
            pass
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.printToGem5(f"{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}\n")
        return True
    def HandleUnknownReg(self,p:fakePioDevice.Packet):
        #self.triggerGdb()
        if p.daddr==0xfe0:
            if p.isRead():
                p.set_int(0x22)
        elif p.daddr==0xfe4:
            if p.isRead():
                p.set_int(0x04)
        else:
            pass
        self.printToGem5(f"UNKNOWN_REG[0x{p.daddr:x}]:{p.RorW()}:0x{p.to_int():x}\n")
        
    