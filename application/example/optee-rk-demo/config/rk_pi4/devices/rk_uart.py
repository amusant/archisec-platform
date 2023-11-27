import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *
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
        "UART_IIR": 0x00000001,
        "UART_FCR": 0x00000000,
        "UART_LCR": 0x00000000,
        "UART_MCR": 0x00000000,
        "UART_LSR": 0x00000060,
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
    #IER
    #[7]prog_thre_int_en
    #   Programmable THRE Interrupt Mode Enable
    #   This is used to enable/disable the generation of THRE Interrupt.
    #   0 = disabled
    #   1 = enabled
    #[3]modem_status_int_en
    #   Enable Modem Status Interrupt.
    #   This is used to enable/disable the generation of Modem Status
    #   Interrupt. This is the fourth highest priority interrupt.
    #   0 = disabled
    #   1 = enabled 
    #[2]receive_line_status_int_en
    #   Enable Receiver Line Status Interrupt.
    #   This is used to enable/disable the generation of Receiver Line
    #   Status Interrupt. This is the highest priority interrupt.
    #   0 = disabled
    #   1 = enabled 
    #[1] trans_hold_empty_int_en
    #    Enable Transmit Holding Register Empty Interrupt. 
    #[0]receive_data_available_int_en
    #   Enable Received Data Available Interrupt.
    #   This is used to enable/disable the generation of Received Data
    #   Available Interrupt and the Character Timeout Interrupt (if in
    #   FIFO mode and FIFOs enabled). These are the second highest
    #   priority interrupts.
    #   0 = disabled
    #   1 = enabled
    
    #UART IIR
    #[7:6]fifos_en (RO)
    #   FIFOs Enabled.
    #   This is used to indicate whether the FIFOs are enabled or
    #   disabled.
    #   00 = disabled
    #   11 = enabled 
    #[3:0]int_id (RO)
    #   Interrupt ID
    #   This indicates the highest priority pending interrupt which can be
    #   one of the following types:
    #   0000 = modem status
    #   0001 = no interrupt pending
    #   0010 = THR empty
    #   0100 = received data available
    #   0110 = receiver line status
    #   0111 = busy detect
    #   1100 = character timeout
    
    #UART_LSR (RO)
    #[7]receiver_fifo_error
    #   Receiver FIFO Error bit.
    #   This bit is relevant FIFOs are enabled (FCR[0] set to one). This is
    #   used to indicate if there is at least one parity error, framing error,
    #   or break indication in the FIFO.
    #   0 = no error in RX FIFO
    #   1 = error in RX FIFO 
    #[6]trans_empty
    #   Transmitter Empty bit.
    #   Transmitter Empty bit. If FIFOs enabled (FCR[0] set to one), this
    #   bit is set whenever the Transmitter Shift Register and the FIFO
    #   are both empty. If FIFOs are disabled, this bit is set whenever the
    #   Transmitter Holding Register and the Transmitter Shift Register
    #   are both empty
    #[5]trans_hold_reg_empty
    #   Transmit Holding Register Empty bit.
    #   If THRE mode is disabled (IER[7] set to zero) and regardless of
    #   FIFO's being implemented/enabled or not, this bit indicates that
    #   the THR or TX FIFO is empty.
    #   This bit is set whenever data is transferred from the THR or TX
    #   FIFO to the transmitter shift register and no new data has been
    #   written to the THR or TX FIFO. This also causes a THRE Interrupt
    #   to occur, if the THRE Interrupt is enabled. If IER[7] set to one
    #   and FCR[0] set to one respectively, the functionality is switched
    #   to indicate the transmitter FIFO is full, and no longer controls
    #   THRE interrupts, which are then controlled by the FCR[5:4]
    #   threshold setting. 
    #[4]break_int
    #   Break Interrupt bit.
    #   This is used to indicate the detection of a break sequence on the
    #   serial input data. 
    #[3]framing_error
    #   Framing Error bit.
    #   This is used to indicate the occurrence of a framing error in the
    #   receiver. A framing error occurs when the receiver does not
    #   detect a valid STOP bit in the received data
    #[2]parity_eror
    #   Parity Error bit.
    #   This is used to indicate the occurrence of a parity error in the
    #   receiver if the Parity Enable (PEN) bit (LCR[3]) is set. 
    #[1]overrun_error
    #   Overrun error bit.
    #   This is used to indicate the occurrence of an overrun error. This
    #   occurs if a new data character was received before the previous
    #   data was read. 
    #[0]data_ready
    #   Data Ready bit.
    #   This is used to indicate that the receiver contains at least one
    #   character in the RBR or the receiver FIFO.
    #   0 = no data ready
    #   1 = data ready 
    
    #UART_FCR
    #[7:6]rcvr_trigger
    #   RCVR Trigger.
    #   This is used to select the trigger level in the receiver FIFO at
    #   which the Received Data Available Interrupt is generated. In auto
    #   flow control mode it is used to determine when the rts_n signal is
    #   de-asserted. It also determines when the dma_rx_req_n signal is
    #   asserted in certain modes of operation. The following trigger
    #   levels are supported:
    #   00 = 1 character in the FIFO
    #   01 = FIFO 1/4 full
    #   10 = FIFO 1/2 full
    #   11 = FIFO 2 less than ful
    #[5:4]tx_empty_trigger
    #   TX Empty Trigger.
    #   This is used to select the empty threshold level at which the THRE
    #   Interrupts are generated when the mode is active. It also
    #   determines when the dma_tx_req_n signal is asserted when in
    #   certain modes of operation. The following trigger levels are
    #   supported:
    #   00 = FIFO empty
    #   01 = 2 characters in the FIFO
    #   10 = FIFO 1/4 full
    #   11 = FIFO 1/2 full 
    #[3]dma_mode
    #   DMA Mode
    #   This determines the DMA signalling mode used for the
    #   dma_tx_req_n and dma_rx_req_n output signals when additional
    #   DMA handshaking signals are not selected .
    #   0 = mode 0
    #   1 = mode 11100 = character timeout. 
    #[2]xmit_fifo_reset
    #   XMIT FIFO Reset.
    #   This resets the control portion of the transmit FIFO and treats the
    #   FIFO as empty. This also de-asserts the DMA TX request and
    #   single signals when additional DMA handshaking signals are
    #   selected . Note that this bit is 'self-clearing'. It is not necessary to
    #   clear this bit. 
    #[1]rcvr_fifo_reset
    #   RCVR FIFO Reset.
    #   This resets the control portion of the receive FIFO and treats the
    #   FIFO as empty. This also de-asserts the DMA RX request and
    #   single signals when additional DMA handshaking signals are
    #   selected. Note that this bit is 'self-clearing'. It is not necessary to
    #   clear this bit. 
    #[0]fifo_en
    #   FIFO Enable.
    #   FIFO Enable. This enables/disables the transmit (XMIT) and
    #   receive (RCVR) FIFOs. Whenever the value of this bit is changed
    #   both the XMIT and RCVR controller portion of FIFOs is reset
    def isTHRE_enabled(self):
        return self.regs["UART_IER"]&0x80>0
    def isFifoEnabled(self):
        return self.regs["UART_FCR"]&0x1>0

    def intCause(self):
        return self.regs["UART_IIR"]&0xf
    def update_regs(self,acc_reg="",write=False):
        ier=self.regs["UART_IER"]
        #Also handles intterupt
        if acc_reg=="UART_RBR_THR"and write:
            self.regSetBit("UART_LSR",6)
            self.regSetBit("UART_LSR",5)
        
        #DATA ready LSR
        if len(self.inbuff())>0:
            self.regSetBit("UART_LSR",0)
        else:
            self.regResetBit("UART_LSR",0)
            
        if ier&0x2>0:
                if ((acc_reg=="UART_IIR" and not write)
                    and self.intCause()==0b0010):
                    #Source: wikibook 8250
                    #Reading Interrupt Identification Register
                    #reset this interrupt
                    self.regs["UART_IIR"]=0x1#no Int
                else:
                    if acc_reg=="UART_IER" or (acc_reg=="UART_RBR_THR"and write):
                        self.regs["UART_IIR"]=0b0010
        else:
            if self.intCause()==0b0010:
                self.regs["UART_IIR"]=0x1#no Int
        
        if ier&0x1>0:##Data Ready
            if len(self.inbuff())>0:#Data in inbuff
                self.regs["UART_IIR"]=0b0100
        else:
            if self.intCause()==0b0100:
                self.regs["UART_IIR"]=0x1#no Int
        
        #Checking IIR to determine if we shoud raise int
        if self.isIntActive():
            if self.intCause()==0x1:
                self.clearInt()
        else:
            if self.intCause()!=0x1:
                self.raiseInt()
            
        if self.isFifoEnabled():
            self.regSet("UART_IIR",0xc0)
        else:
            self.regReset("UART_IIR",0xc0)
            
            
    def input(self,string):
        self._inbuff+=string
        self.update_regs("",False)
    def inbuff(self):
        return self._inbuff
    def pull_inbuff(self):
        if self._inbuff!="":
            c=self._inbuff[0]
            self._inbuff=self._inbuff[1:]
            return c.encode("ascii")[0]
        else:
            return None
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
        self._inbuff=""
    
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
                c=self.pull_inbuff()
                if c!=None:
                    p.set_int(c)
                else:
                    p.set_int(0x0)
        elif reg=="UART_LSR":
             if p.isRead():
                p.set_int(self.regs[reg])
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
                
        self.update_regs(reg,p.isWrite())
        if not reg in["UART_RBR_THR","UART_LSR"]:
            self.print_dbg_reg(p,reg,output=["file"])
        else:
            self.print_dbg_reg(p,reg,output=["file"])
            
