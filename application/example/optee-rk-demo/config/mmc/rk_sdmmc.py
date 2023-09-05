from m5.params import *
from m5.proxy import *
import _m5
import m5
import os
from m5.util.fdthelper import *
from rk_device import *
import queue
from .rk_sd_idmac import IDMAC_desc
class RK_sdMMC(RK_Amba):
    
    _REG_NAMES={
        0x0000 :"SDMMC_CTRL", # Control register default: 0x01000000
        0x0004 :"SDMMC_PWREN", # Power-enable register default: 0x00000000
        0x0008 :"SDMMC_CLKDIV", # Clock-divider register default: 0x00000000
        0x000c :"SDMMC_CLKSRC", # SD clock source register default: 0x00000000
        0x0010 :"SDMMC_CLKENA", # Clock-enable register default: 0x00000000
        0x0014 :"SDMMC_TMOUT", # Time-out register default: 0xffffff40
        0x0018 :"SDMMC_CTYPE", # Card-type register default: 0x00000000
        0x001c :"SDMMC_BLKSIZ", # Block-size register default: 0x00000200
        0x0020 :"SDMMC_BYTCNT", # Byte-count register default: 0x00000200
        0x0024 :"SDMMC_INTMASK", # Interrupt-mask register default: 0x00000000
        0x0028 :"SDMMC_CMDARG", # Command-argument register default: 0x00000000
        0x002c :"SDMMC_CMD", # Command register default: 0x00000000
        0x0030 :"SDMMC_RESP0", # Response-0 register default: 0x00000000
        0x0034 :"SDMMC_RESP1", # Response-1 register default: 0x00000000
        0x0038 :"SDMMC_RESP2", # Response-2 register default: 0x00000000
        0x003c :"SDMMC_RESP3", # Response-3 register default: 0x00000000
        0x0040 :"SDMMC_MINTSTS", # Masked interrupt-status register default: 0x00000000
        0x0044 :"SDMMC_RINTSTS", # Raw interrupt-status register default: 0x00000000
        0x0048 :"SDMMC_STATUS", # Status register default: 0x00000406
        0x004c :"SDMMC_FIFOTH", # FIFO threshold register default: 0x00000000
        0x0050 :"SDMMC_CDETECT", # Card-detect register default: 0x00000000
        0x0054 :"SDMMC_WRTPRT", # Write-protect register default: 0x00000000
        0x005c :"SDMMC_TCBCNT", # Transferred CIU card byte count default: 0x00000000
        0x0060 :"SDMMC_TBBCNT", # Transferred host/DMA to/from BIU-FIFO byte count default: 0x00000000
        0x0064 :"SDMMC_DEBNCE", # Card detect debounce register default: 0x00ffffff
        0x0068 :"SDMMC_USRID", # User ID register default: 0x07967797
        0x006c :"SDMMC_VERID", # Version ID register default: 0x5342270a
        0x0070 :"SDMMC_HCON", # Hardware configuration register  default: 0x00000000
        0x0074 :"SDMMC_UHS_REG", # UHS-1 register default: 0x00000000
        0x0078 :"SDMMC_RST_n", # Hardware reset register default: 0x00000001
        0x0080 :"SDMMC_BMOD", # Bus mode register default: 0x00000000
        0x0084 :"SDMMC_PLDMND", # Poll demand register default: 0x00000000
        0x0088 :"SDMMC_DBADDR", # Descriptor list base address register default: 0x00000000
        0x008c :"SDMMC_IDSTS", # Internal DMAC status register default: 0x00000000
        0x0090 :"SDMMC_IDINTEN", # Internal DMAC interrupt enable register default: 0x00000000
        0x0094 :"SDMMC_DSCADDR", # Current host descriptor address register default: 0x00000000
        0x0098 :"SDMMC_BUFADDR", # Current buffer descriptor address register default: 0x00000000
        0x0100 :"SDMMC_CARDTHRCTL", # Card read threshold enable register default: 0x00000000
        0x0104 :"SDMMC_BACK_END_POWER", # Back-end power register default: 0x00000000
        0x010c :"SDMMC_EMMC_DDR_REG", # eMMC4.5 DDR start bit detection control register default: 0x00000000
        0x0200 :"SDMMC_FIFO_BASE", # FIFO base address register default: 0x00000000
    }
    
    _REG_DEFAULT={
        "SDMMC_CTRL": 0x01000000,
        "SDMMC_PWREN": 0x00000001,
        "SDMMC_CLKDIV": 0x00000000,
        "SDMMC_CLKSRC": 0x00000000,
        "SDMMC_CLKENA": 0x00000001,
        "SDMMC_TMOUT": 0xffffff40,
        "SDMMC_CTYPE": 0x00000000,
        "SDMMC_BLKSIZ": 0x00000200,
        "SDMMC_BYTCNT": 0x00000200,
        "SDMMC_INTMASK": 0x00000000,
        "SDMMC_CMDARG": 0x00000000,
        "SDMMC_CMD": 0x00000000,
        "SDMMC_RESP0": 0x00000000,
        "SDMMC_RESP1": 0x00000000,
        "SDMMC_RESP2": 0x00000000,
        "SDMMC_RESP3": 0x00000000,
        "SDMMC_MINTSTS": 0x00000000,
        "SDMMC_RINTSTS": 0x00000000,
        "SDMMC_STATUS": 0x00000004,#fifo is full
        "SDMMC_FIFOTH": 0x00000000,
        "SDMMC_CDETECT": 0x00000001,
        "SDMMC_WRTPRT": 0x00000000,
        "SDMMC_TCBCNT": 0x00000000,
        "SDMMC_TBBCNT": 0x00000000,
        "SDMMC_DEBNCE": 0x00ffffff,
        "SDMMC_USRID": 0x00000000,
        "SDMMC_VERID": 0x270a,
        "SDMMC_HCON": 0x04C434C1,
        "SDMMC_UHS_REG": 0x00010000,
        "SDMMC_RST_n": 0x00000001,
        "SDMMC_BMOD": 0x00000000,
        "SDMMC_PLDMND": 0x00000000,
        "SDMMC_DBADDR": 0x00000000,
        "SDMMC_IDSTS": 0x00000000,
        "SDMMC_IDINTEN": 0x00000000,
        "SDMMC_DSCADDR": 0x00000000,
        "SDMMC_BUFADDR": 0x00000000,
        "SDMMC_CARDTHRCTL": 0x00000000,
        "SDMMC_BACK_END_POWER": 0x00000000,
        "SDMMC_EMMC_DDR_REG": 0x00000000,
        "SDMMC_FIFO_BASE": 0x00001000,
        "SDCARD_BLOCKLEN": 0x00000200,
    }
    def interrupt_enabled(self):
        return (self.regs["SDMMC_CTRL"]&(1<<4))>0
    def check_interrupt(self):
        if not self.interrupt_enabled():
            if self.isIntActive():
                self.clearInt()
            return
        
        if self.check_intsts() or self.check_idsts():
             if not self.isIntActive():
                 self.raiseInt()
        #otherwise interupt are cleared
        else:
            if self.isIntActive():
                self.clearInt()
       
    def check_intsts(self):
        #return true if in interrupt
        rintsts=self.regs["SDMMC_RINTSTS"]
        #check if we should trigger an interrupt (b7fe)
        intmask=self.regs["SDMMC_INTMASK"]
        #From "SDMMC_INTMASK"
        #Bits used to mask unwanted interrupts. Value of 0 masks
        #interrupt; value of 1 enables interrupt.
        old_mintsts=self.regs["SDMMC_MINTSTS"]
        mintsts=rintsts&intmask
        self.regs["SDMMC_MINTSTS"]=mintsts
        #mintsts is RO 
        if mintsts>0:
            #triggering interrupt
            #self.triggerGdb()
            if not self.isIntActive():
                self.writeToFile(f"raising interupt:{self.regs['SDMMC_MINTSTS']:x},mask={intmask}\n")
            else:
                self.writeToFile(f"interupt still active:{self.regs['SDMMC_MINTSTS']:x},mask={intmask}\n")
            return True
        else:#mintsts==0
            return False
    def check_idsts(self):
        #return true if in interrupt
        #IDSTS update
        idinten=self.regs["SDMMC_IDINTEN"]
        idsts=self.regs["SDMMC_IDSTS"]
        ret=False
        #NIS (TI or RI)
        if idsts&(1<<0)>0 or idsts&(1<<1)>0:
            self.regSetBit("SDMMC_IDSTS",8)
        #AIS (FBE or DU )
        if idsts&(1<<2)>0 or idsts&(1<<4)>0:
            self.regSetBit("SDMMC_IDSTS",9)
        #NIS interupt enabled
        if idinten&(1<<8)>0:
            #TI or RI  enabled:
            if (idinten&0x3&idsts)>0:
                ret=True
            #FBE and DU not checked (there are never raised by this implementation)
        return ret
                
    def regSet(self,reg,mask):
        self.regs[reg]=self.regs[reg]|mask
    def regReset(self,reg,mask):
        self.regs[reg]=self.regs[reg]&~mask
    def regSetBit(self,reg,bit):
         self.regSet(reg,(1<<bit))
    def regResetBit(self,reg,bit):
        self.regReset(reg,(1<<bit))
        
    def resetController(self):
        self.regs["SDMMC_CMD"]=0
        self.regs["SDMMC_RINTSTS"]=0
        self.regs["SDMMC_PWREN"]=0x1
    """"SDMMC_RINTSTS:
        [24]:Interrupt from SDIO card; Writes to these bits clear them. Value
        of 1 clears bit and 0 leaves bit intact.
        0: no SDIO interrupt from card
        1: SDIO interrupt from card 
        [16]:Data no busy interrupt status 
        Writes to bits clear status bit. Value of 1 clears status bit, and
        value of 0 leaves bit intact. Bits are logged regardless of interrupt
        mask status.
        [15]: End-bit error (read)/Write no CRC (EBE)
        [14]: Auto command done (ACD)
        [13]: Start-bit error (SBE)
        [12]: Hardware locked write error (HLE)
        [11]: FIFO underrun/overrun error (FRUN)
        [10]: Data starvation-by-host timeout (HTO) /Volt_switch_int
        [9]: Data read timeout (DRTO)
        [8]: Response timeout (RTO)
        [7]: Data CRC error (DCRC)
        [6]: Response CRC error (RCRC)
        [5]: Receive FIFO data request (RXDR)
        [4]: Transmit FIFO data request (TXDR)
        [3]: Data transfer over (DTO)
        [2]: Command done (CD)
        [1]: Response error (RE)
        [0]: Card detect (CD) 
    """
    """SDMMC_STATUS
        -[31]:dma_req
        -[30]:dma_ack 
        -[29:17]:fifo_count
        -[16:11]:response_index
        -[10]:data_state_mc_busy
        -[9]:data_busy(0: card data not busy,1: card data busy)
        -[8]:data_3_status(0:card not present,1: card present)
        -[7:4]:0: idle
            1: send init sequence
            2: Tx cmd start bit
            3: Tx cmd tx bit
            4: Tx cmd index + arg
            5: Tx cmd crc7
            6: Tx cmd end bit
            7: Rx resp start bit
            8: Rx resp IRQ response
            9: Rx resp tx bit
            10: Rx resp cmd idx
            11: Rx resp data
            12: Rx resp crc7
            13: Rx resp end bit
            14: Cmd path wait NCC
            15: Wait; CMD-to-response turnaround
            The command FSM state is represented using 19 bits.
            The STATUS Register[7:4] has 4 bits to represent the command
            FSM states. Using these 4 bits, only 16 states can be
            represented. Thus three states cannot be represented in the
            STATUS[7:4] register. The three states that are not represented
            in the STATUS Register[7:4] are:
            a. Bit 16 –Wait for CCS
            b. Bit 17 –Send CCSD
            c. Bit 18 –Boot Mode
            Due to this, while command FSM is in "Wait for CCS state" or
            "Send CCSD" or "Boot Mode", the Status register indicates status
            as 0 for the bit field [7:4]
        -[3]:fifo_full
        -[2]:fifo_empty
        -[1]:fifo_tx_watermark
        -[0]:fifo_rx_watermark ]
    """
    def fifoRXDR(self):
        self.regSetBit("SDMMC_RINTSTS",5)
    def fifoTXDR(self):
        self.regSetBit("SDMMC_RINTSTS",4)
    def sdClockOn(self):
        return (self.regs["SDMMC_CLKENA"]&0x1)>0
    def sdPowerOn(self):
        return (self.regs["SDMMC_PWREN"]&0x1)>0
    def cardDetect(self):
        self.regSetBit("SDMMC_RINTSTS",0)
    def commandDone(self):
        self.regSetBit("SDMMC_RINTSTS",2)#CD
        #self.regResetBit("SDMMC_RINTSTS",1)
        self.regResetBit("SDMMC_CMD",31)
    def dataTransferOver(self):
        self.regSetBit("SDMMC_RINTSTS",3)
    def commandFailure(self):
        self.regSetBit("SDMMC_RINTSTS",2)#CD
        self.regSetBit("SDMMC_RINTSTS",1)#Err
        self.regResetBit("SDMMC_CMD",31)
    def commandTimeout(self):
        self.regSetBit("SDMMC_RINTSTS",8)#Tiemout
        self.regSetBit("SDMMC_RINTSTS",2)#CD
        self.regResetBit("SDMMC_CMD",31)
    def getSDStatus(self):#/sys/block/mmcblk0/device/ssr
        ssr=0x0000000000000028000090000b050900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
        #ssr=ssr&~(0x3<<510)|(0x0<<510)#modding bus width => 1bit
        ssr=ssr.to_bytes(512,"little")
        ssr_out=[]
        for i in range(0,512,4):
             ssr_out+=[ssr[i+3],ssr[i+2],ssr[i+1],ssr[i]]
        return ssr_out
    def getSCR(self):#/sys/block/mmcblk0/device/scr
        scr=0x0225800000000000
        #scr=scr&~(0xf<<56)|(0x0<<56)#Modding SD version (spec 1.0)
        #scr=scr&~(0x1<<47)|(0x0<<47)#removing spec3 bit
        #scr=scr&~(0xf<<48)|(0x0<<48)#Modding Bus width 1 bit
        #scr=scr&~(0x7<<54)|(0x0<<54)#Modding Security => no security
        msb_scr=(scr>>32)&0xffffffff
        
        #msb_scr=0x00258000#Modding SD version (spec 1.0)
        lsb_scr=0x00000000
        msb=list(msb_scr.to_bytes(4,"big"))
        lsb=list(lsb_scr.to_bytes(4,"big"))
        return msb+msb
    def getCSD(self):#/sys/block/mmcblk0/device/csd
        csd=0x002600325f5a83aefefbcfff928040df
        m=0xffffffff
        return [(csd>>0)&m,(csd>>32)&m,(csd>>64)&m,(csd>>96)&m]
    def getCID(self):
        cid=0x035344535530324780073e139800c87d
        m=0xffffffff
        return [(cid>>0)&m,(cid>>32)&m,(cid>>64)&m,(cid>>96)&m]
    def getOCR(self):
        ocr=0xc0ff8000 
        return ocr
    def getSwitchFunctionStatus(self):
        sfs=0x0
        sfs|=(1&0xffff)<<496#Maxium current consumption (1mA)
        sfs|=(0x0&0xffff)<<480#function group 6
        sfs|=(0x0&0xffff)<<464#function group 5
        sfs|=(0x0&0xffff)<<448#function group 4
        sfs|=(0x0&0xffff)<<432#function group 3
        sfs|=(0x0&0xffff)<<416#function group 2
        sfs|=(0x0&0xffff)<<400#function group 1
        sfs|=(0x0&0xf)<<396#function group 6 info
        sfs|=(0x0&0xf)<<392#function group 5 info
        sfs|=(0x0&0xf)<<388#function group 4 info
        sfs|=(0x0&0xf)<<384#function group 3 info
        sfs|=(0x0&0xf)<<380#function group 2 info
        sfs|=(0x0&0xf)<<376#function group 1 info
        sfs|=(0x0&0xff)<<368#data structure 
        #following bit only exit if data structure is 0x1
        sfs|=(0x0&0xffff)<<352#busy status for function group 6
        sfs|=(0x0&0xffff)<<336#busy status for function group 5
        sfs|=(0x0&0xffff)<<320#busy status for function group 4
        sfs|=(0x0&0xffff)<<304#busy status for function group 3
        sfs|=(0x0&0xffff)<<288#busy status for function group 2
        sfs|=(0x0&0xffff)<<272#busy status for function group 1
        sfs=sfs.to_bytes(512,"little")
        return list(sfs)
        
        
    def getSD_BlockLen(self):
        return self.regs["SDCARD_BLOCKLEN"]
    def __init__(self, **kwargs):
        super(RK_sdMMC,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._file=None
        self._acmd=False
        self.resetFifo()
        self._img="system/mmc/rockpi4.img"
        self._readingMultipleBlock=False
        self._writingMultipleBlock=False
    def readBlock(self,k,blklen=None,unitblk=None):
        if blklen==None:
            blklen=self.getSD_BlockLen()
        if unitblk==None:
            unitblk=self.getSD_BlockLen()
        with open(self._img, 'rb') as f:
            f.seek(k*unitblk)
            d=f.read(blklen)
            return list(d)
    def writeBlock(self,k,data,blklen=None,unitblk=None):
        if blklen==None:
            blklen=self.getSD_BlockLen()
        if unitblk==None:
            unitblk=self.getSD_BlockLen()
        with open(self._img, 'rb+') as f:
            f.seek(k*unitblk)
            f.write(bytes(data))
    def writeToFile(self, string):
        if self._file==None:
            self._file=open(os.path.join(m5.options.outdir,str(self)),"w")
        self._file.write(string)
        self._file.flush()
        return
    def IDMACenabled(self):
        return (self.regs["SDMMC_BMOD"]&0x80)>0
    
            
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            if p.daddr>0x1000:
                self.handleFifoReq(p)
                return
            #RESP registers unalign access(0x10->0x20):
            if p.daddr>=0x10 and p.daddr<0x20 and p.isRead():
                self.ReadRespUnaligned(p)
                return
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="SDMMC_STATUS":
            #self.triggerGdb()
            self.handleRegPacket(reg,p)
        elif reg=="SDMMC_CTRL":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val= p.to_int()
                if val&0x4>0:
                    self.resetDma()
                if val&0x2>0:
                  self.resetFifo()
                if val&0x1>0:
                    self.resetController()
                self.regs[reg]=(~0x7)&p.to_int()
        elif reg=="SDMMC_BMOD":
            if p.isRead():
                p.set_int(self.regs[reg]&0xfffffffe)
            else:
                self.regs[reg]=p.to_int()
        elif reg=="SDMMC_CMD":
            if p.isWrite():
                self.regs[reg]=p.to_int()
                if self.regs[reg]&0x80000000:
                    self.HandleCmd()
                    self.regs[reg]=self.regs[reg]&~0x80000000
            else:
                p.set_int(self.regs[reg])
        elif reg =="SDMMC_RINTSTS":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=self.regs[reg]&~(p.to_int())
        elif reg =="SDMMC_IDSTS":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=self.regs[reg]&~(p.to_int())
        elif reg =="SDMMC_MASKINT":
            #self.triggerGdb()
            self.handleRegPacket(reg,p)
        elif reg =="SDMMC_MINTSTS":
            if p.isRead():#Ro
                #self.triggerGdb(reg)
                p.set_int(self.regs[reg])
        elif reg=="SDMMC_FIFO_BASE":
            #self.triggerGdb()
            self.handleFifoReq(p)
        elif reg=="SDMMC_DBADDR":
            self.handleRegPacket(reg,p)
            #self.triggerGdb()
        elif reg=="SDMMC_RESP2":
            self.handleRegPacket(reg,p)
            #self.triggerGdb()
        elif reg=="SDMMC_HCON":
            self.handleRegPacket(reg,p)
            #self.triggerGdb()
        elif reg=="SDMMC_UHS_REG":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
            #self.triggerGdb()
        else:
            self.handleRegPacket(reg,p)
           
        #self.regs["SDMMC_RINTSTS"]|=0x00000001 
        sta=f"{reg}:{self.regs[reg]:x}-[{p.RorW()}{p.size()}:{p.to_int():x}]"
        #self.sendToGdb(f"{str(self)}:{reg}:{p.RorW()}{p.size}:{p.to_int():x}\n")
        #self.sendToGdb(f"{reg}={self.regs[reg]:x}\n")
        #print(str(self),":",sta)

        self.print(sta,output=["file"])
        
        self.check_interrupt()
        return True
    def dmaEnabled(self):
        return (self.regs["SDMMC_CTRL"]&(1<<5))>0
    
    #CMD
    def illegalCmdR1(self):
        self.regs["SDMMC_RESP0"]=0x5
    def idleR1(self):
        self.regs["SDMMC_RESP0"]=0x1
    def idleR1b(self):
        self.regs["SDMMC_RESP0"]=0xff01
    def idleR2(self):
        self.regs["SDMMC_RESP0"]=0x0901
    def HandleCmd(self):
        raw_cmd=self.regs["SDMMC_CMD"]&0xffffffff
        arg=self.regs["SDMMC_CMDARG"]
        cmd=raw_cmd&0x03f
        response_length=(raw_cmd&(1<<7))>0 #True if a long response
        ccs_expected=(raw_cmd&(1<<23))>0 #DTO expected
        start_cmd=(raw_cmd&(1<<31))>0
        use_hold_reg=(raw_cmd&(1<<29))>0
        volt_switch=(raw_cmd&(1<<28))>0
        stop_abort_cmd=(raw_cmd&(1<<14))>0
        wait_prvdata_complete=(raw_cmd&(1<<13))>0
        send_initialization=(raw_cmd&(1<<15))>0
        send_auto_stop=(raw_cmd&(1<<12))>0
        update_clock_registers_only=(raw_cmd&(1<<21))>0
        self.regs["SDMMC_RESP0"]=0x1
        self.regs["SDMMC_RESP1"]=0x0
        self.regs["SDMMC_RESP2"]=0x0
        self.regs["SDMMC_RESP3"]=0x0
        
        cmd_name_code=f"{'A' if self._acmd else ''}CMD{cmd}"
        
        if volt_switch:
            self.regSetBit("SDMMC_RINTSTS",10)#Volt_switch_int
        if update_clock_registers_only:
            #When bit is set, there are no Command Done interrupts because no command is sent to SD_MMC_CEATA
            self.regResetBit("SDMMC_CMD",31)
            #self.triggerGdb()
            self.print(f"0x{raw_cmd:x}:cmd({cmd}):",hex(arg),"updating clock register",output=["gem5","file"])
            return
        #if not self.sdClockOn() or not self.sdPowerOn():
        #    self.print(f"clock_on:{self.sdClockOn()} power_on{self.sdPowerOn()}",output=["gem5","file"])
        #    self.commandTimeout()
        #    return
        
        
        print(str(self),":",f"0x{raw_cmd:x}:{cmd_name_code}:",hex(arg))
        
        if cmd==0:
            if send_initialization:
                #self.triggerGdb()
                self.commandDone()
            else:
                self.regs["SDMMC_RESP0"]=0x1
                self.commandDone()
            #self.triggerGdb()
        elif cmd==1:#SEND_OP_COND => OCR
            self.regs["SDMMC_RESP0"]= self.getOCR()
            self.commandDone()
        elif cmd==2:#ALL_SEND_CID
            format_cid=self.getCID()
            self.regs["SDMMC_RESP3"]=format_cid[3]  
            self.regs["SDMMC_RESP2"]=format_cid[2]
            self.regs["SDMMC_RESP1"]=format_cid[1]
            self.regs["SDMMC_RESP0"]=format_cid[0]
            self.commandDone()
        elif cmd==3:
            self.idleR1()
            if not(hasattr(self,"_old_rca")):
                self._old_rca=0
            self.regs["SDMMC_RESP0"]=0x0003+(self._old_rca<<16)
            self._old_rca+=1
            self.commandDone()
        elif cmd==5:
            self.regs["SDMMC_RESP0"]= 0x88ffff01
            #self.illegalCmdR1()
            self.commandDone()
        elif cmd==6: #ACMD6 and CMD6
            if self._acmd:
                self.regs["SDMMC_RESP0"]=1
                self.commandDone()
            else:#CMD6=Switch Function Status
                #fifo=[i+1 for i in range((0x40))]
                #fifo[49]=0x2 # (local_2e >> 1 & 1) != 0
                #fifo[44]=0x1# (local_31 & 0xf) == 1) 
                #fifo[50]=0x0 #(local_2f & 0xf) && ((local_2f & 0xf0) != 0xf0
                #fifo[51]=0x0 # (local_30 & 0xf) != 0xf) (local_30 & 0xf0) != 0xf0
                #fifo[32]=0x1# || (local_31 == 1 && ((local_3d >> 1 & 1) == 0)), (local_31 & 0xf0) != 0xf0)
                sfs=self.getSwitchFunctionStatus()
                #self.triggerGdb()
                if self.dmaEnabled():
                    self.IDMAC_pushdata(sfs)
                else:
                    self.pushFifo(sfs)
                    self.fifoRXDR()
                self.commandDone()
                self.dataTransferOver()
        elif cmd==7:#r1B
            self.idleR1b()
            self.commandDone()
        elif cmd==8:
            self.illegalCmdR1()
            #self.regs["SDMMC_RESP0"]=0x000001AA
            self.commandDone()
        elif cmd==9:#SEND_CSD:/sys/block/device/mmcblk1/csd
            format_csd=self.getCSD()
            self.regs["SDMMC_RESP3"]=format_csd[3]
            self.regs["SDMMC_RESP2"]=format_csd[2]
            self.regs["SDMMC_RESP1"]=format_csd[1]
            self.regs["SDMMC_RESP0"]=format_csd[0]
            self.commandDone()
            #self.triggerGdb()
        elif cmd==12:#Interupt multiple block OP
            self.dataTransferOver()
            self.regs["SDMMC_RESP0"]= 0x1
            self._readingMultipleBlock=False
            self._writingMultipleBlock=False
            self.commandDone()
        elif cmd==13:
            if self._acmd:#acmd13
                ssr=self.getSDStatus()
                #self.regs["SDMMC_RINTSTS"]=0x002c
                if self.dmaEnabled():
                    self.IDMAC_pushdata(ssr)
                else:
                    self.pushFifo(ssr)
                    self.fifoRXDR()
                self.idleR1()
                self.dataTransferOver()
                self.commandDone()
            else:#cmd13 don't use data path
                #self.triggerGdb()
                self.idleR2()
                self.commandDone()
        elif cmd==16:#blockLen
            self.regs["SDCARD_BLOCKLEN"]=arg
            self.idleR1()
            self.commandDone()
        elif cmd==17:#READ_SINGLE_BLOCK
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_readSingleBlock(arg)
            else:
                self.FIFO_readSingleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==18:#READ_MULTIPLE_BLOCK
            if arg==0x4000:
                #self.triggerGdb()
                pass
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_readMultipleBlock(arg)
            else:
                self.FIFO_readMultipleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==23:#SET_BLOCK_COUNT
            #optional
            self.idleR1()
            self.commandDone()
            #self.triggerGdb()
        elif cmd==24:#WRITE_MULTIPLE_BLOCK
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_writeSingleBlock(arg)
            else:
                self.FIFO_writeSingleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==25:#WRITE_MULTIPLE_BLOCK
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_writeMultipleBlock(arg)
            else:
                self.FIFO_writeMultipleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==55:
            self._acmd=True
            self.regs["SDMMC_CMD"]
            self.regs["SDMMC_RESP0"]=0x7F#why does this work ?
            self.commandDone()
        elif cmd==41:#send OCR
            if self._acmd:
                self.regs["SDMMC_RESP0"]= self.getOCR()
                #self.regs["SDMMC_RESP0"]=int(input("input RESP0:"),16)
                self.commandDone()
        elif cmd==51:
            blk_count=self.regs["SDMMC_BYTCNT"]
            blk_size=self.regs["SDMMC_BLKSIZ"]
            #self.triggerGdb()
            scr=self.getSCR()
            if self.dmaEnabled():
                self.IDMAC_pushdata(scr)
            else:
                self.pushFifo(scr)
                self.fifoRXDR()
            self.dataTransferOver()
            self.commandDone()
        elif cmd==52:
            self.illegalCmdR1()
            self.commandFailure()
            self.triggerGdb()
        else:
            self.illegalCmdR1()
            self.commandDone()
            pass
        if cmd!=55:
            self._acmd=False
        #if stop_abort_cmd:
        #    self.regSetBit("SDMMC_RINTSTS",14)
        #self.triggerGdb()
        if ccs_expected:
            self.dataTransferOver()
        resp=f'{self.regs["SDMMC_RESP0"]:x}'
        if response_length:
            resp0=self.regs["SDMMC_RESP0"]
            resp1=self.regs["SDMMC_RESP1"]
            resp2=self.regs["SDMMC_RESP2"]
            resp3=self.regs["SDMMC_RESP3"]
            resp=f'{resp0:x},{resp1:x},{resp2:x},{resp3:x}'
        self.print(f"0x{raw_cmd:x}:{cmd_name_code}:{arg:x}->{resp}")
        
    #***********************************
    #DMA
    #***********************************
    def resetDma(self):
        self.regs["SDMMC_IDSTS"]=0x0
        #self.regs["SDMMC_DBADDR"]=0x0
    def IDMAC_readMultipleBlock(self,offset):
        addr=self.regs["SDMMC_DBADDR"]
        desc=IDMAC_desc(addr,self)
        blkcnt=None
        if self.regs["SDMMC_BYTCNT"]!=0:
            blkcnt=self.regs["SDMMC_BYTCNT"]//self.getSD_BlockLen()
        desc.readAll(offset,blkcnt)
        self.regs["SDMMC_BYTCNT"]=0
    def IDMAC_pushdata(self,data):
        addr=self.regs["SDMMC_DBADDR"]
        desc=IDMAC_desc(addr,self)
        desc.pushAll(data)

    def IDMAC_readSingleBlock(self,offset):
        addr=self.regs["SDMMC_DBADDR"]
        desc=IDMAC_desc(addr,self)
        desc.readAll(offset,1)
    def IDMAC_writeMultipleBlock(self,offset):
        addr=self.regs["SDMMC_DBADDR"]
        desc=IDMAC_desc(addr,self)
        blkcnt=None
        if self.regs["SDMMC_BYTCNT"]!=0:
            blkcnt=self.regs["SDMMC_BYTCNT"]//self.getSD_BlockLen()
        desc.writeAll(offset,blkcnt)
        self.regs["SDMMC_BYTCNT"]=0
    def IDMAC_writeSingleBlock(self,offset):
        addr=self.regs["SDMMC_DBADDR"]
        desc=IDMAC_desc(addr,self)
        desc.writeAll(offset,1)
    #******FIFO
    def fifo_len(self):
        return self._fifo.qsize()
    def fifo_empty(self):
        return self._fifo.empty()
    def fifo_full(self):
        return self._fifo.full()
    def fifo_rx_wmark(self):
        return (self.regs["SDMMC_FIFOTH"]>>16)&0xfff
    def resetFifo(self):
        #fifo is empty
        self._fifo=queue.Queue(256*16)
        self.updateFifoRegs()
    def FIFO_readSingleBlock(self,offset):
        blklen=self.getSD_BlockLen()
        data=self.readBlock(offset,blklen)
        self.pushFifo(data)
        self.fifoRXDR()
        #self.updateFifo()
    def updateFifo(self):
        blksiz=self.getSD_BlockLen()
        if self._readingMultipleBlock:
            bytcnt=self.regs["SDMMC_BYTCNT"]
            if self.fifo_len()<self.fifo_rx_wmark():
                self.FIFO_readSingleBlock(self._readoffset)
                self.regs["SDMMC_BYTCNT"]-=blksiz
                self._readoffset+=1
        if bytcnt>0 and self.regs["SDMMC_BYTCNT"]<=0:
            #automatically stoping transmission
            self._readingMultipleBlock=False
        self.updateFifoRegs()
    def FIFO_readMultipleBlock(self,offset):
        blklen=self.getSD_BlockLen()
        self._readoffset=offset
        self._readingMultipleBlock=True
        self.fifoRXDR()#Waitin for more data
        self.updateFifo()
    def handleFifoReq(self,p):
        #print(str(self),"FIFO ACCESS:",p.RorW(),self._fifo.qsize())
        #self.triggerGdb()
        if p.isRead():
            if self.fifo_empty():
                self.regSetBit("SDMMC_STATUS",2)#is empty
            else:
                for i in range(len(p.data)):
                    p.data[i]=self._fifo.get()
                self.updateFifo()
        else:
            for i in range(len(p.data)):
                self._fifo.put(p.data[i])
    def updateFifoRegs(self):
        fifo_len=self.fifo_len()
        if self.fifo_empty():
            self.regSetBit("SDMMC_STATUS",2)
        else:
            self.regResetBit("SDMMC_STATUS",2)
        if self.fifo_full():
            self.regSetBit("SDMMC_STATUS",3)
        else:
            self.regResetBit("SDMMC_STATUS",3)
        if fifo_len>self.fifo_rx_wmark():
            
            self.regResetBit("SDMMC_STATUS",0)#fifo_rx_watermark 
        if fifo_len>0xfff:
            self.print("fifo len is too long for STATUS",hex(fifo_len))
        self.regs["SDMMC_STATUS"]=(self.regs["SDMMC_STATUS"]&(~(0xfff<<17)))|((0xfff&fifo_len)<<17)
    def pushFifo(self,data):
        for i in range(len(data)):
            self._fifo.put(data[i])
            
        #29:17 FIFO COUNT
        
        print(str(self),"PUSH FIFO:",len(data),"fifo len=",self._fifo.qsize())
        self.updateFifoRegs()