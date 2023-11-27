import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *
class RK_Watchdog(RK_PioInt):
    class WDTEvent(m5.event.Event):
        def __init__(self, wdt):
            super().__init__()
            self.wdt=wdt
            self.eventq = m5.event.getEventQueue(wdt.eventq_index)
        def __call__(self):
            self.wdt.counter_timeout()
        def schedule(self,expected_end):
            if not self.scheduled():
                print(str(self.wdt), "event schedule for",expected_end)
                self.eventq.schedule(self, expected_end)
        def deschedule(self):
            if self.scheduled():
                self.eventq.deschedule(self)
    
    
    _REG_NAMES={
        0x0000:"WDT_CR"  ,# Control Register default=0x0000000a
        0x0004: "WDT_TORR",  # Timeout range Register default=0x00000000
        0x0008: "WDT_CCVR", # Current counter value Register default=0x00000000
        0x000c: "WDT_CRR", #  Counter restart Register default=0x00000000
        0x0010: "WDT_STAT",# Interrupt status Register default=0x00000000
        0x0014: "WDT_EOI", # Interrupt clear Register default=0x00000000
        #0x00f4: "WDT_COMP_PARAMS_1",#Compatibility param default=0x00000040
            }
    _REG_DEFAULT={
        "WDT_CR":0x0000000a,
        "WDT_TORR":0x00000000,
        "WDT_CCVR":0x00000000,
        "WDT_CRR":0x00000000,
        "WDT_STAT":0x00000000,
        "WDT_EOI":0x00000000,
        "WDT_COMP_PARAMS_1":0x00000040,
        "WDT_START_TIME":0x0,
    }
    _saved_str={
        
    }
    
    def period(self):
        return self._period
    def __init__(self, **kwargs):
        self._period=1000
        self.amba_id=0
        super(RK_Watchdog,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self.saved={}
    def startup(self):
        self._event=RK_Watchdog.WDTEvent(self)
    def conter_enabled(self):
        return (self.regs["WDT_CR"]&0x1)>0
    def counter_timeout(self):
        print(self, "counter timeout")
        if self.conter_enabled():
            if (self.regs["WDT_CR"]&0x2)>0:
                if self.isIntActive():
                    self.sendToGdb("WDT demand system reset\n")
                    self.triggerGdb()
                else:
                    self.set_interrupt()
                    self.restart_counter()
            else:#system reset on 1st timeout
                self.sendToGdb("WDT demand system reset\n")
                self.triggerGdb()
    
    def update_counter(self):
        if self.conter_enabled():
            self.regs["WDT_CCVR"]=(m5.curTick()-self.regs["WDT_TIMEOUT_COUNT"])/self.period()
        else:
            self.regs["WDT_CCVR"]=0
    def timeout(self):
        dic={
            0b0000: 0x0000ffff,
            0b0001: 0x0001ffff,
            0b0010: 0x0003ffff,
            0b0011: 0x0007ffff,
            0b0100: 0x000fffff,
            0b0101: 0x001fffff,
            0b0110: 0x003fffff,
            0b0111: 0x007fffff,
            0b1000: 0x00ffffff,
            0b1001: 0x01ffffff,
            0b1010: 0x03ffffff,
            0b1011: 0x07ffffff,
            0b1100: 0x0fffffff,
            0b1101: 0x1fffffff,
            0b1110: 0x3fffffff,
            0b1111: 0x7fffffff,
        }
        return dic[self.regs["WDT_TORR"]&0xf]
    def restart_counter(self):
        if self.conter_enabled():
            self.regs["WDT_START_TIME"]=m5.curTick()
            self.regs["WDT_CCVR"]=0
            et=m5.curTick()+(self.timeout()*self.period())
            self._event.schedule(et)
    def stop_counter(self):
        self._event.deschedule()
        self.regs["WDT_CCVR"]=0
        self.clearInt()
        self.regs["WDT_START_TIME"]=0
    def clear_interrupt(self):
        self.clearInt()
        self.regs["WDT_STAT"]=0x0
    def set_interrupt(self):
        self.raiseInt()
        self.regs["WDT_STAT"]=0x1
    def handlePacket(self,p:RK_Packet):
        #self.triggerGdb()
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="WDT_CR":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                r=self.regs[reg]
                val=p.to_int()
                self.regs[reg]=val
                if ((r^val)&0x1)>0:
                    if val&0x1:
                        self.restart_counter()
                        self.clear_interrupt()
                    else:
                        self.stop_counter()
        elif reg=="WDT_CCVR":
            if p.isRead():
                self.update_counter()
                p.set_int(self.regs[reg])
        elif reg=="WDT_CRR":
            #counter restart (only with 0x76)
            if p.isWrite():
                if p.to_int()==0x76:
                    self.restart_counter()
                    self.clear_interrupt()
        elif reg=="WDT_EOI":
            if p.isWrite():
                if p.to_int()&0x1:
                    self.clear_interrupt()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True
    def HandleReg(self,reg,p:RK_Packet):
        if reg=="":
            pass
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.printToGem5(f"{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}\n")
        return True
    def HandleUnknownReg(self,p:RK_Packet):
        #self.triggerGdb()
        self.printToGem5(f"UNKNOWN_REG[0x{p.daddr:x}]:{p.RorW()}:0x{p.to_int():x}\n")
        
    