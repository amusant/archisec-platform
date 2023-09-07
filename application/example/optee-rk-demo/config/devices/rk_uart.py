import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_device import *
class RK_UART(RK_Amba):
    
    _REG_NAMES={
        0x0000:"UART_RBR", # Receive Buffer Register, defaut: 0x00000000
        0x0000:"UART_THR", # Transmit Holding Register, defaut: 0x00000000
        0x0000:"UART_DLL", # Divisor Latch (Low), defaut: 0x00000000
        0x0004:"UART_DLH", # Divisor Latch (High), defaut: 0x00000000
        0x0004:"UART_IER", # Interrupt Enable Register, defaut: 0x00000000
        0x0008:"UART_IIR", # Interrupt Identification Register, defaut: 0x00000000
        0x0008:"UART_FCR", # FIFO Control Register, defaut: 0x00000000
        0x000c:"UART_LCR", # Line Control Register, defaut: 0x00000000
        0x0010:"UART_MCR", # Modem Control Register, defaut: 0x00000000
        0x0014:"UART_LSR", # Line Status Register, defaut: 0x00000000
        0x0018:"UART_MSR", # Modem Status Register, defaut: 0x00000000
        0x001c:"UART_SCR", # Scratchpad Register, defaut: 0x00000000
        0x0030:"UART_SRBR", # Shadow Receive Buffer Register, defaut: 0x00000000
        0x006c:"UART_STHR", # Shadow Transmit Holding Register, defaut: 0x00000000
        0x0070:"UART_FAR", # FIFO Access Register, defaut: 0x00000000
        0x0074:"UART_TFR", # Transmit FIFO Read, defaut: 0x00000000
        0x0078:"UART_RFW", # Receive FIFO Write, defaut: 0x00000000
        0x007c:"UART_USR", # UART Status Register, defaut: 0x00000000
        0x0080:"UART_TFL", # Transmit FIFO Level, defaut: 0x00000000
        0x0084:"UART_RFL", # Receive FIFO Level, defaut: 0x00000000
        0x0088:"UART_SRR", # Software Reset Register, defaut: 0x00000000
        0x008c:"UART_SRTS", # Shadow Request to Send, defaut: 0x00000000
        0x0090:"UART_SBCR", # Shadow Break Control Register, defaut: 0x00000000
        0x0094:"UART_SDMAM", # Shadow DMA Mode, defaut: 0x00000000
        0x0098:"UART_SFE", # Shadow FIFO Enable, defaut: 0x00000000
        0x009c:"UART_SRT", # Shadow RCVR Trigger, defaut: 0x00000000
        0x00a0:"UART_STET", # Shadow TX Empty Trigger, defaut: 0x00000000
        0x00a4:"UART_HTX", # Halt TX, defaut: 0x00000000
        0x00a8:"UART_DMASA", # DMA Software Acknowledge, defaut: 0x00000000
        0x00f4:"UART_CPR", # Component Parameter Register, defaut: 0x00000000
        0x00f8:"UART_UCV", # UART Component Version, defaut: 0x0330372a
        0x00fc:"UART_CTR", # Component Type Register , defaut: 0x44570110
    }
    _REG_DEFAULT={
        "UART_RBR_THR": 0x00000000,
        "UART_DLL": 0x00000000,
        "UART_DLH": 0x00000000,
        "UART_IER": 0x00000000,
        "UART_IIR": 0x00000000,
        "UART_FCR": 0x00000000,
        "UART_LCR": 0x00000000,
        "UART_MCR": 0x00000000,
        "UART_LSR": 0x00000000,
        "UART_MSR": 0x00000090,
        "UART_SCR": 0x00000000,
        "UART_SRBR": 0x00000000,
        "UART_STHR": 0x00000000,
        "UART_FAR": 0x00000000,
        "UART_TFR": 0x00000000,
        "UART_RFW": 0x00000000,
        "UART_USR": 0x00000000,
        "UART_TFL": 0x00000000,
        "UART_RFL": 0x00000000,
        "UART_SRR": 0x00000000,
        "UART_SRTS": 0x00000000,
        "UART_SBCR": 0x00000000,
        "UART_SDMAM": 0x00000000,
        "UART_SFE": 0x00000000,
        "UART_SRT": 0x00000000,
        "UART_STET": 0x00000000,
        "UART_HTX": 0x00000000,
        "UART_DMASA": 0x00000000,
        "UART_CPR": 0x00000000,
        "UART_UCV": 0x0330372a,
        "UART_CTR": 0x44570110,
    }
    def check_interupt(self,acc_reg,write):
        if self.regs["UART_IEN"]&0x2>0:
            if acc_reg=="UART_RBR_THR" and write:
                self.regs["UART_IIR"]=0x4
                self.raiseInt()
        else:
            self.clearInt()
    def terminal_print(self,c):
        if not hasattr(self,"_terminal_file"):
            path=os.path.join(m5.options.outdir,str(self)+".terminal")
            self._terminal_file=open(path,"w")
        self._terminal_file.write(c)
        self._terminal_file.flush()
    def uart_print(self,d):
        if not hasattr(self,"_buff"):
            self._buff=""
        try:
            buff=bytes([d])
            c=buff.decode("ascii")
            if c in ["\n","\r"]:
                if len(self._buff)>0:
                    self.sendToGdb(f"{str(self)}: {self._buff}\n")
                    self._buff=""
            else:    
                self._buff+=c
            self.terminal_print(c)
        except:
            traceback.print_exc()
            print(str(self),": failed write",str(d))
    def __init__(self, **kwargs):
        super(RK_UART,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        #REG name
        reg=None
        if p.daddr==0x0:
            if (self.regs["UART_LCR"]&(1<<7)):
                reg="UART_DLL"
            else:
                reg="UART_RBR_THR"
        elif p.daddr==0x4:
            if (self.regs["UART_LCR"]&(1<<7)):
                reg="UART_DLH"
            else:
                reg="UART_IER"
        else:
            reg=self._REG_NAMES[p.daddr]
        #reg dispatch
        if reg=="UART_RBR_THR":
            if p.isWrite():
                self.uart_print(p.data[0])
            else:
                p.set_int(0x0)
            return True
        elif reg=="UART_LSR":
             if p.isRead():
                p.set_int(0x60)
             return True
        elif reg=="UART_LCR":#ReadOnly
            #self.triggerGdb()
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
                #if self.regs[reg]&0x1>0:
                #    self.triggerGdb("UART FIFO ENABLED !!")
        elif reg=="UART_MSR":#ReadOnly
            #self.triggerGdb()
            if p.isRead():
                p.set_int(self.regs[reg])
        elif reg=="UART_UCV":
            #self.triggerGdb()
            if p.isRead():
                p.set_int(self.regs[reg])
        elif reg=="UART_CTR":
            #self.triggerGdb()
            if p.isRead():
                p.set_int(self.regs[reg])
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.check_interupt(reg,p.isWrite())
        self.print_dbg_reg(p,reg,output=["gem5","file"])
            
