from m5.defines import buildEnv
import m5
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_realview import fakePioDevice

class RK_Timer(PyAmbaIntDevice):
    #PowerManagementUnit
    _REG_NAMES={
        0x0000:"TIMER_LOAD_COUNT0",    #Timer 0 higher Load Count Register, default: 0x00000000
        0x0004:"TIMER_LOAD_COUNT1",    #Timer 0 higher Load Count Register, default: 0x00000000
        0x0008:"TIMER_CURRENT_VALUE0", #Timer 0 Current Value Register, default: 0x00000000
        0x000c:"TIMER_CURRENT_VALUE1", #Timer 0 Current Value Register, default: 0x00000000
        0x0010:"TIMER_LOAD_COUNT2",    #Timer 0 lower Load Count Register, default: 0x00000000
        0x0014:"TIMER_LOAD_COUNT3",    #Timer 0 lower Load Count Register, default: 0x00000000
        0x0018:"TIMER_INTSTATUS",      #Timer 0 Interrupt Stauts Register, default: 0x00000000
        0x001c:"TIMER_CONTROLREG",     #Timer 0 Control Register, default: 0x00000000
    }
    _REG_DEFAULT={
        "TIMER_LOAD_COUNT0": 0x00000000,
        "TIMER_LOAD_COUNT1": 0x00000000,
        "TIMER_CURRENT_VALUE0": 0x00000000,
        "TIMER_CURRENT_VALUE1": 0x00000000,
        "TIMER_LOAD_COUNT2": 0x00000000,
        "TIMER_LOAD_COUNT3": 0x00000000,
        "TIMER_INTSTATUS": 0x00000000,
        "TIMER_CONTROLREG": 0x00000000,
        "TIMER_START_TIME":0x0,
    }
    def is_timer_enabled(self):
        controlreg=self.regs[f"TIMER_CONTROLREG"]
        return controlreg&0x1>0
    def timer_disable(self,n):
        self.regs[f"TIMER_CONTROLREG"]=~0x1&self.regs[f"TIMER_CONTROLREG"]
        
    def is_timer_interrupt(self):
        controlreg=self.regs[f"TIMER_CONTROLREG"]
        return controlreg&0x4>0
    def is_timer_freerunning(self):
        controlreg=self.regs[f"TIMER_CONTROLREG"]
        return controlreg&0x2>0
    def set_timer_starttime(self,val):
        self.regs[f"TIMER_START_TIME"]=val
    def get_timer_currvalue(self):
        return self.get_timer_loadcount32()+(m5.curTick()-self.get_timer_starttime())//self._period
    def get_timer_loadcount10(self,):
        return (self.regs[f"TIMER_LOAD_COUNT1"]<<32)+self.regs[f"TIMER_LOAD_COUNT0"]
    def get_timer_loadcount32(self):
        return (self.regs[f"TIMER_LOAD_COUNT3"]<<32)+self.regs[f"TIMER_LOAD_COUNT2"]
    def get_timer_starttime(self,):
        return self.regs[f"TIMER_START_TIME"]
    def raise_timer_interrupt(self):
        if self.regs[f"TIMER_INTSTATUS"]==0x0:
            self.raiseInt()
            print(self,"interupt",self.get_timer_currvalue(),"load10=",self.get_timer_loadcount10())
            self.regs[f"TIMER_INTSTATUS"]=0x1
        
    def clear_timer_interrupt(self):
        if self.regs[f"TIMER_INTSTATUS"]==0x1:
            self.regs[f"TIMER_INTSTATUS"]=0x0
            self.clearInt()
    def update_timer_currvalue(self):
        val=self.get_timer_currvalue()
        self.regs[f"TIMER_CURRENT_VALUE0"]=0xffffffff&val
        self.regs[f"TIMER_CURRENT_VALUE0"]=0xffffffff&(val>>32)
    #timer functions
    def update_timer(self):
        #print(self, "update_timer")
        if self.is_timer_enabled():
            if self.get_timer_starttime()==0:
                self.set_timer_starttime(m5.curTick())
            val=self.get_timer_currvalue()
            if val > self.get_timer_loadcount10():
                if self.is_timer_freerunning():
                    self.set_timer_starttime(m5.curTick())
                    if self.is_timer_interrupt():
                        self.raise_timer_interrupt()
                else:
                    self.timer_disable()
                    self.raise_timer_interrupt()
            if self.get_timer_starttime()==0:
                self.set_timer_starttime(m5.curTick())
            self.update_timer_currvalue()
            self.update_event()
        else:
            self.set_timer_starttime(0)
    class TimerEvent(m5.event.Event):
        def __init__(self, timer):
            super().__init__()
            self.timer=timer
            self.period = int(self.timer._period)
            self.eventq = m5.event.getEventQueue(timer.eventq_index)
        def __call__(self):
            self.timer.update_timer()
        def schedule(self):
            if not self.scheduled():
                self.eventq.schedule(self, m5.curTick() + self.period)
    def update_event(self):
        if self.is_timer_enabled():
                self._event.schedule()
    def __init__(self, **kwargs):
        super(RK_Timer,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._period=1
        self._file=None
        self._gdb_enabled=True
    def startup(self):
        self._event=RK_Timer.TimerEvent(self)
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
        self.update_timer()
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]

        if reg=="TIMER_INTSTATUS":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                if p.to_int()&1>0:
                    self.clear_timer_interrupt()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.update_timer()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        
        return True
       