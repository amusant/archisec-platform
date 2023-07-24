from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_realview import fakePioDevice
class RK_DDRC(PyAmbaPioDevice):
    
    _REG_NAMES={
       
    }
    _REG_DEFAULT={
 
    }
    def __init__(self, **kwargs):
        super(RK_DDRC,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._unknown_reg={}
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
            if p.daddr==0x32c:
                p.set_int(((1<<3)|(1<<21)))
            elif p.daddr==0xab8:#memory training complete
                p.set_int(((1<<20)|(1<<21))) #bit 6 has to be zero
            else:
                if p.isRead():
                    if p.daddr in self._unknown_reg.keys():
                        p.set_int(self._unknown_reg[p.daddr])
                else:
                    self._unknown_reg[p.daddr] =p.to_int()
            print(f"{str(self)}:UNKNOWN_REG[0x{p.daddr:x}]:{p.RorW()}:0x{p.to_int():x}")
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