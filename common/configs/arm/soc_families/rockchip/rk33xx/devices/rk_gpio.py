import m5
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from ..rk_device import *
import traceback
class RK_GPIO(RK_PioInt):
    #PowerManagementUnit
    _REG_NAMES={
        0x0000:"GPIO_SWPORTA_DR", #Port A data register default:0x00000000
        0x0004:"GPIO_SWPORTA_DDR", #Port A data direction register default:0x00000000
        0x0030:"GPIO_INTEN", #Interrupt enable register default:0x00000000
        0x0034:"GPIO_INTMASK", #Interrupt mask register default:0x00000000
        0x0038:"GPIO_INTTYPE_LEVEL", #Interrupt level register default:0x00000000
        0x003c:"GPIO_INT_POLARITY", #Interrupt polarity register default:0x00000000
        0x0040:"GPIO_INT_STATUS", #Interrupt status of port A default:0x00000000
        0x0044:"GPIO_INT_RAWSTATUS", #Raw Interrupt status of port A default:0x00000000
        0x0048:"GPIO_DEBOUNCE", #Debounce enable register default:0x00000000
        0x004c:"GPIO_PORTA_EOI", #Port A clear interrupt register default:0x00000000
        0x0050:"GPIO_EXT_PORTA", #Port A external port register default:0x00000000
        0x0060:"GPIO_LS_SYNC", #Level_sensitive synchronization enable register  default:0x00000000
    }
    _REG_DEFAULT={
        "GPIO_SWPORTA_DR":0x0,
        "GPIO_SWPORTA_DDR":0x0,
        "GPIO_INTEN":0x0, 
        "GPIO_INTMASK":0x0,
        "GPIO_INTTYPE_LEVEL":0x0,
        "GPIO_INT_POLARITY":0x0,
        "GPIO_INT_STATUS":0x0,
        "GPIO_INT_RAWSTATUS":0x0,
        "GPIO_DEBOUNCE":0x0,
        "GPIO_PORTA_EOI":0x0,
        "GPIO_EXT_PORTA":0x0,
        "GPIO_EXT_PORTA_OLD":0x0,
        "GPIO_LS_SYNC":0x0,
        
    }

    def __init__(self, **kwargs):
        super(RK_GPIO,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        
    def startup(self):
        super().startup()
        pass
    def check_interrupt(self):
        if self._ccObject==None:
            return
        vec=0
        intmask=self.regs["GPIO_INTMASK"]
        in_vec=self.regs["GPIO_EXT_PORTA"]
        in_vec_old=self.regs["GPIO_EXT_PORTA_OLD"]
        #polarity => 0 active-low, A active-high
        polarity=self.regs["GPIO_INT_POLARITY"]
        edge_mask=self.regs["GPIO_INTTYPE_LEVEL"]
        eoi=self.regs["GPIO_PORTA_EOI"]
        rising_edge_vec=((in_vec_old^in_vec)&in_vec)
        falling_edge_vec=((in_vec_old^in_vec)&in_vec_old)
        edge_vec=~eoi&((rising_edge_vec&polarity)|(falling_edge_vec&~polarity))
        
        level_vec=~(polarity^in_vec)
        vec= (edge_vec&edge_mask)|(~edge_mask&level_vec)
        raw_int=vec&self.regs["GPIO_INTEN"]
        self.regs["GPIO_INT_RAWSTATUS"]=raw_int
        int_status=raw_int&~intmask
        self.regs["GPIO_PORTA_EOI"]=int_status
        self.regs["GPIO_INT_STATUS"]=int_status
        if int_status>0:
            if not self.isIntActive():
                self.print(f"Interrupt\n",output=["file"])
                self.raiseInt()
                
        else:
            if self.isIntActive():
                self.print(f"Interrupt cleared\n",output=["file"])
                self.clearInt()
        #string=(f"polarity={polarity:x},edge_vec={edge_vec:x},level_vec={level_vec:x},"+
        #      f"raw_int={raw_int:x},rising_edge_vec={rising_edge_vec:x},"+
        #      f"falling_edge_vec={falling_edge_vec:x},eoi={eoi:x},in_vec={in_vec:x},"+
        #      f"in_vec_old={in_vec_old:x},intmask={intmask:x},"+
        #      f"int_status={int_status:x}, vec={vec}\n")
        #self.writeToFile(string)
        #print(string)
        self.regs["GPIO_EXT_PORTA_OLD"]=in_vec
    def output(self,pin):
        return (self.regs["GPIO_SWPORTA_DDR"]&(1<<pin))
    def input(self,pin,one_or_zero):
        if one_or_zero==1:
            self.regs["GPIO_EXT_PORTA"]|=(1<<pin)
        else:
            self.regs["GPIO_EXT_PORTA"]&=~(1<<pin)
        self.check_interrupt()
    def is_output(self,pin)->bool:
        return (self.regs["GPIO_SWPORTA_DDR"]&(1<<pin))>0
    def is_input(self,pin):
        return not self.is_output(pin)
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        
        if reg=="GPIO_INTMASK":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                #self.triggerGdb(reg)
                self.regs[reg]=p.to_int()
        elif reg=="GPIO_INTEN":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                #self.triggerGdb(reg)
                self.regs[reg]=p.to_int()
        elif reg=="GPIO_INT_POLARITY":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                #self.triggerGdb(reg)
                self.regs[reg]=p.to_int()
        elif reg=="GPIO_PORTA_EOI":
            if p.isWrite():#set 1 to clear
                self.regs["GPIO_PORTA_EOI"]&=~p.to_int()
                self.regs["GPIO_INT_STATUS"]&=~p.to_int()
                self.regs["GPIO_INT_RAWSTATUS"]&=~p.to_int()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        msg=f"{str(self)}:{reg}:0x{self.regs[reg]:x}-[{p.RorW()}{p.size()}:0x{p.to_int():x}]"
        self.print(msg,output=["file"])
        self.check_interrupt()
        return True
       