import m5
from m5.params import *
from m5.proxy import *
import m5.ticks as ticks
from m5.util.fdthelper import *
from ..rk_device import *
import traceback
import random
class RK_Timer(RK_PioInt):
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
    }
    def timer_error(self):
        print(f"{self}:timer error")
        traceback.print_stack()
        self.triggerGdb()
    def is_timer_enabled(self):
        controlreg=self.regs[f"TIMER_CONTROLREG"]
        return controlreg&0x1>0
    def is_timer_running(self):
        return self.get_timer_starttime()>0
    def disable_timer(self):
        self.regs[f"TIMER_CONTROLREG"]&=~0x1
        self.set_timer_starttime(0)
        
    def is_timer_interrupt(self):
        controlreg=self.regs[f"TIMER_CONTROLREG"]
        #timer has interrupt enabled and is enabled and running
        return (controlreg&0x5==5) and self. is_timer_running()
    def is_timer_freerunning(self):
        controlreg=self.regs[f"TIMER_CONTROLREG"]
        return controlreg&0x2>0
    
    def get_timer_currvalue(self):
        return self.get_timer_loadcount32()+(m5.curTick()-self.get_timer_starttime())//self.period()
    def get_timer_loadcount10(self,):
        return (self.regs[f"TIMER_LOAD_COUNT1"]<<32)+self.regs[f"TIMER_LOAD_COUNT0"]
    def get_timer_loadcount32(self):
        return (self.regs[f"TIMER_LOAD_COUNT3"]<<32)+self.regs[f"TIMER_LOAD_COUNT2"]
    
    def set_timer_starttime(self,val):
        self._start_time=val
        self.saved[f"TIMER_START_TIME"]=str(val)
        self.print(f"start time={val}",output=["file"])
    def get_timer_starttime(self,):
        if hasattr(self,"_start_time"):
            return self._start_time
        self._start_time=int(self.saved[f"TIMER_START_TIME"])
        return self._start_time
    
    def get_timer_endtime(self,):
        if not self.is_timer_running():
            self.timer_error()
        #end cycle
        ec=self.get_timer_loadcount10()-self.get_timer_loadcount32()
        #trying to inject enthropy in timer.
        #ec+=random.randint(0,100) #trying to have more consitent result ?
        ec+=20
        et=self.get_timer_starttime()+ec*self.period()
        
        return et
            
    def raise_timer_interrupt(self):
        if self.regs[f"TIMER_INTSTATUS"]==0x0 or not self.isIntActive():
            self.raiseInt()
            #self.triggerGdb()
            self.print("interrupt",self.get_timer_currvalue(),"load10=",hex(self.get_timer_loadcount10()),output=["file","gem5"])
            self.regs[f"TIMER_INTSTATUS"]=0x1
        
    def clear_timer_interrupt(self):
        if self.regs[f"TIMER_INTSTATUS"]==0x1:
            self.regs[f"TIMER_INTSTATUS"]=0x0
            self.clearInt()
    def update_timer_currvalue(self):
        val=self.get_timer_currvalue()
        self.regs[f"TIMER_CURRENT_VALUE0"]=0xffffffff&val
        self.regs[f"TIMER_CURRENT_VALUE0"]=0xffffffff&(val>>32)
        return val
    #updating timer registers
    def update_timer_regs(self):
        if self.is_timer_enabled():
            val=self.update_timer_currvalue()
            if val >= self.get_timer_loadcount10():
                if self.is_timer_interrupt():
                    self.print(f"interrupt",output=["file"])
                    self.raise_timer_interrupt()
                #we reach the end
                if self.is_timer_freerunning():
                     #starting again
                     self.set_timer_starttime(m5.curTick())
                     self.update_timer_currvalue()
                     self.print(f"free-running auto schedule",output=["file"])
                     self.update_event()
                else:
                    #disabling timer
                    self.disable_timer()
                    self.update_event()
                    
               
                    
    #modify timer state according to control register
    def update_timer_control(self):
        self.print(
            f"reg updated {self.regs['TIMER_CONTROLREG']:x}, {self.get_timer_loadcount10():x}\n",output=["file"])
        if not self.is_timer_enabled():
            self.disable_timer()
            self.update_event()
        else:
            #is timer running
            if not self.is_timer_running():
                #enabling timer
                self.set_timer_starttime(m5.curTick())
                self.update_event()
            
        
            
    class TimerEvent(m5.event.Event):
        def __init__(self, timer:RK_Amba):
            super().__init__()
            self.timer=timer
            self.eventq = m5.event.getEventQueue(timer.eventq_index)
        def __call__(self):
            self.timer.print("event called",output=["file"])
            self.timer.update_timer_regs()
        def schedule(self,expected_end):
            if not self.scheduled():
                self.expected_end=expected_end
                self.timer.print("event schedule for",expected_end,f"(curr{m5.curTick()})",output=["file"])
                self.eventq.schedule(self, expected_end)
            else:
                self.timer.print(f"already scheduled {self.expected_end}",output=["file"])
        def deschedule(self):
            if self.scheduled():
                self.eventq.deschedule(self)
                self.timer.print("timer deschedule",output=["file"])
        
    def update_event(self):
        if self.is_timer_enabled():
            et=self.get_timer_endtime()
            self._event.schedule(et)
            if not self._event.scheduled():
                self.timer_error()
        else:
            self._event.deschedule()
            if self._event.scheduled():
                self.timer_error()
                    
    def period(self):
        if self._turbo:
            return 1
        return ticks.fromAny(self._frequency)
    def __init__(self, **kwargs):
        super(RK_Timer,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self.saved={}
        self._frequency="24MHz"
        self._turbo=False
    def turbo(self):
        self._turbo=not self._turbo
        print("turbo=",self._turbo)
    def startup(self):
        super().startup()
        self._event=RK_Timer.TimerEvent(self)
        self.update_event()
        
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            self.print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]

        #update regs according to current state
        self.update_timer_regs()
        
        if reg=="TIMER_LOAD_COUNT0":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                if self.is_timer_enabled():
                    self.timer_error()
                self.regs[reg]=p.to_int()
                
        elif reg=="TIMER_LOAD_COUNT1":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                if self.is_timer_enabled():
                    self.timer_error()
                self.regs[reg]=p.to_int()
        elif reg== "TIMER_CURRENT_VALUE0":
            if p.isRead():
                p.set_int(self.regs[reg])
        elif reg== "TIMER_CURRENT_VALUE1":
            if p.isRead():
                p.set_int(self.regs[reg])
        elif reg== "TIMER_LOAD_COUNT2":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                if self.is_timer_enabled():
                    self.timer_error()
                self.regs[reg]=p.to_int()
        elif reg== "TIMER_LOAD_COUNT3":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                if self.is_timer_enabled():
                    self.timer_error()
                self.regs[reg]=p.to_int()
        elif reg=="TIMER_INTSTATUS":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                if p.to_int()&1>0:
                    self.clear_timer_interrupt()
        elif reg=="TIMER_CONTROLREG":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val= p.to_int()
                #timer is enabled but other beat are modified
                if(self.regs[reg]&0x1>0 and 
                   ((val^self.regs[reg])&0xe)>0
                   and val&0x1>0):
                    self.timer_error()
                self.regs[reg]=val
                self.update_timer_control()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        #print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        
        return True
       