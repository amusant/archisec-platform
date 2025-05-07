from m5.defines import buildEnv
import m5
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_platform import fakePioDevice
class RK_DeviceEx(PyAmbaDevice):
    #PowerManagementUnit
    _REG_NAMES={
        
    }
    _REG_DEFAULT={
        
    }
    class Event(m5.event.Event):
        def __init__(self, dev):
            super().__init__()
            self.dev=dev
            self.period = int(self.dev._period)
            self.eventq = m5.event.getEventQueue(dev.eventq_index)
        def __call__(self):
            self.dev.event()
        def schedule(self):
            if not self.scheduled():
                self.eventq.schedule(self, m5.curTick() + self.period)
    def __init__(self, **kwargs):
        self.amba_id=0x0
        super(RK_DeviceEx,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._period=100
        self._file=None
        self._gdb_enabled=True
    def startup(self):
        self._event=RK_DeviceEx.Event(self)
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
    def handleUnkownReg(self,p:fakePioDevice.Packet):
        #self.triggerGdb()
        print(f"{str(self)}:UNKNOWN_REG[0x{p.daddr//4:x}]:{p.RorW()}:0x{p.to_int():x}")
    def handlePacket(self,p):
        p=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        if not p.daddr in self._REG_NAMES.keys():
            self.handleUnkownReg()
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
    #DTB generate
    def generateDeviceTree(self, state):
        node = FdtNode("sysreg@%x" % int(self.pio_addr))
        node.appendCompatible("arm,vexpress-sysreg")
        node.append(
            FdtPropertyWords(
                "reg", state.addrCells(self.pio_addr) + state.sizeCells(0x1000)
            )
        )
        node.append(FdtProperty("gpio-controller"))
        node.append(FdtPropertyWords("#gpio-cells", [2]))
        node.append(FdtPropertyStrings("reset-name","reset"))
        node.appendPhandle(self)

        yield node