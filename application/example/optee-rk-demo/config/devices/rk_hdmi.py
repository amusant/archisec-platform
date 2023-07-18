from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.TestPio import *
from m5.objects.TestAmba import * #TestAmbaPioDevice,TestAmbaDevice,TestAmbaIntDevice
from rk_realview import fakePioDevice
class RK_HDMI(TestAmbaPioDevice):
    
    _REG_NAMES={

    }
    _REG_DEFAULT={
        
    }
    def __init__(self, **kwargs):
        super(RK_HDMI,self).__init__(**kwargs)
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
            #If we want to configure it, its real address is 0xff980000+0x0100*4 (p. 165)

            print(f"{str(self)}:UNKNOWN_REG[0x{p.daddr//4:x}]:{p.RorW()}:0x{p.to_int():x}")
            self.triggerGdb()
            return False
        #REG name
        reg=self._REG_NAMES[p.daddr]
        #reg dispatch
        if reg=="":
            #self.triggerGdb()
            pass
        else:
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self._regs[reg]:x}-0x{p.to_int():x}")