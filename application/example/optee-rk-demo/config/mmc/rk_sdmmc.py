from m5.defines import buildEnv
from m5.params import *
from m5.proxy import *
import _m5
import m5
import os
from m5.util.fdthelper import *
from m5.objects.TestPio import *
from m5.objects.TestAmba import *
from rk_realview import fakePioDevice
import queue

class IDMAC_desc:
    def __init__(self,addr,dev) -> None:
        self.addr=addr
        self.dev=dev
        DES0=self.DES(0)
        DES1=self.DES(1)
        DES2=self.DES(2)
        DES3=self.DES(3)
        print(str(self.dev),"IDMAC",hex(addr),DES0,DES1,DES2,DES3)
        self.disableInteruptOnComplete=(DES0[0]&0x2)>0
        self.firstDesc=(DES0[0]&0x8)>0
        self.lastDesc=(DES0[0]&0x4)>0
        self.chain=(DES0[0]&0x10)>0
        self.EndOfRing=(DES0[0]&0x20)>0
        self.errorSummary=(DES0[3]&0x40)>0
        
        self.buffer2Size=((DES1[3]&0x3)<<11)+((DES1[2]&0xff)<<3)+((DES1[1]&0xe0)>>5)
        self.buffer1Size=((DES1[1]&0x1f)<<8)+(DES1[0]&0xff)
        self.buffer1Size=0x2000 if self.buffer1Size==0 else self.buffer1Size
        self.buffer1Addr=(DES2[3]<<24)+(DES2[2]<<16)+(DES2[1]<<8)+(DES2[0])
        if self.chain:
            self.nextChain=(DES3[3]<<24)+(DES3[2]<<16)+(DES3[1]<<8)+(DES3[0])
        else:
            self.buffer2Addr=(DES3[3]<<24)+(DES3[2]<<16)+(DES3[1]<<8)+(DES3[0])
    def pushData(self,data):
        print(str(self.dev),f":IDMAC,push@{self.buffer1Addr:x}:",
              len(data),"bsize=",self.buffer1Size)
        self.dev.maWrite(self.buffer1Addr,data)
    def readData(self,offset):
        data=self.dev.readBlock(offset,self.buffer1Size)
        self.dev.writeToFile(str(data)+"\n")
        if type(data)!=_m5.DataVec:
            tmpdata=_m5.DataVec(len(data))
            for i in range(len(data)):
                tmpdata[i]=data[i]
            data=tmpdata
        string=f"{str(self.dev)}:IDMAC,read@{offset}->{self.buffer1Addr:x}:,{len(data)},bsize={self.buffer1Size}\n"
        print(string)
        self.dev.writeToFile(string)
        self.dev.maWrite(self.buffer1Addr,data)
        next=self.next()
        if next!=None:
            buffoffset=self.buffer1Size//self.dev._card_block_len
            new_offset=offset+buffoffset
            next.readData(new_offset)
    def readSingleBlock(self,offset):
        blklen=self.dev._card_block_len
        data=self.dev.readBlock(offset,blklen)
        print(data)
        if type(data)!=_m5.DataVec:
            tmpdata=_m5.DataVec(len(data))
            for i in range(len(data)):
                tmpdata[i]=data[i]
            data=tmpdata
        print(str(self.dev),f":IDMAC,read@{offset}->{self.buffer1Addr:x}:",
              len(data),"bsize=",self.buffer1Size)
        self.dev.maWrite(self.buffer1Addr,data)
    def next(self):
            if self.chain:
                if self.lastDesc:
                    return None
                if self.nextChain!=0:
                    return IDMAC_desc(self.nextChain,self.dev)
                else:
                    return None
            else:
                if self.lastDesc:
                    return None
                DSL=(self.dev._regs["SDMMC_BMOD"]&0x7c)>>2
                DSL=DSL*4
                return IDMAC_desc(self.addr+DSL,self.dev)
    def DES(self,i):
        DES=_m5.DataVec(4)
        self.dev.maRead(self.addr+i*4,DES)
        return DES
    def setOwn(self):
        DES0=self.DES(0)
        DES0[3]=0x80|DES0[3]
        self.dev.maWrite(self.addr,DES0)
    def resetOwn(self):
        DES0=self.DES(0)
        DES0[3]=0x7f&DES0[3]
        self.dev.maWrite(self.addr,DES0)
    
class RK_sdMMC(TestAmbaDevice):
    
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
        "SDMMC_PWREN": 0x00000000,
        "SDMMC_CLKDIV": 0x00000000,
        "SDMMC_CLKSRC": 0x00000000,
        "SDMMC_CLKENA": 0x00000000,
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
        "SDMMC_STATUS": 0x00000504,#adding card present
        "SDMMC_FIFOTH": 0x00000000,
        "SDMMC_CDETECT": 0x00000000,
        "SDMMC_WRTPRT": 0x00000000,
        "SDMMC_TCBCNT": 0x00000000,
        "SDMMC_TBBCNT": 0x00000000,
        "SDMMC_DEBNCE": 0x00ffffff,
        "SDMMC_USRID": 0x07967797,
        "SDMMC_VERID": 0x5342270a,
        "SDMMC_HCON": 0x00000000,
        "SDMMC_UHS_REG": 0x00000000,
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
    }
    #FIFO go up to 0x10000
    def handleFifoReq(self,p):
        print(str(self),"FIFO ACCESS:",p.RorW(),self._fifo.qsize())
        #self.triggerGdb()
        if p.isRead():
            if self._fifo.empty():
                self.regSetBit("SDMMC_STATUS",2)#is empty
            else:
                for i in range(len(p.data)):
                    p.data[i]=self._fifo.get()
                if self._fifo.empty():
                    self.regSetBit("SDMMC_STATUS",2)#is empty
                    self.regResetBit("SDMMC_RINTSTS",5)
                else:
                    self.regResetBit("SDMMC_STATUS",3)#is not empty
        else:
            for i in range(len(p.data)):
                self._fifo.put(p.data[i])
    def getFifoBase(self):
       
        #self.triggerGdb()
        val=0x00001000
        return val
    
    def pushFifo(self,data):
        for i in range(len(data)):
            self._fifo.put(data[i])
            
        #29:17 FIFO COUNT
        self._regs["SDMMC_STATUS"]=self._regs["SDMMC_STATUS"]&(~(0xfff<<17))|((0xfff&len(data))<<17)
        print(str(self),"PUSH FIFO:",len(data),"fifo len=",self._fifo.qsize())
        self._regs["SDMMC_BYTCNT"]
        #fifo is not empty
        self.regResetBit("SDMMC_STATUS",2)
        #fifo is not full
        self.regResetBit("SDMMC_STATUS",3)
        #not waiting for more data
        self.regResetBit("SDMMC_RINTSTS",5)
    def regSet(self,reg,mask):
        self._regs[reg]=self._regs[reg]|mask
    def regReset(self,reg,mask):
        self._regs[reg]=self._regs[reg]&~mask
    def regSetBit(self,reg,bit):
         self.regSet(reg,(1<<bit))
    def regResetBit(self,reg,bit):
        self.regReset(reg,(1<<bit))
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
        
    """
    def commanDone(self):
        self.regSetBit("SDMMC_RINTSTS",2)
        self.regResetBit("SDMMC_RINTSTS",1)
        self.regResetBit("SDMMC_CMD",31)
    def commandFailure(self):
        #self.regSetBit("SDMMC_RINTSTS",9)
        self.regSetBit("SDMMC_RINTSTS",8)
        self.regSetBit("SDMMC_RINTSTS",2)
        self.regSetBit("SDMMC_RINTSTS",1)
    def __init__(self, **kwargs):
        super(RK_sdMMC,self).__init__(**kwargs)
        self._regs=self._REG_DEFAULT.copy()
        self._file=None
        self._acmd=False
        self._fifo=queue.Queue(256*32)
        self._img="system/semihosting/rockpi4.img"
    def readBlock(self,k,blklen=None,unitblk=None):
        if blklen==None:
            blklen=self._card_block_len
        if unitblk==None:
            unitblk=blklen
        with open(self._img, 'rb') as f:
            f.seek(k*unitblk)
            d=f.read(blklen)
            return list(d)
    def writeToFile(self, string):
        if self._file==None:
            self._file=open(os.path.join(m5.options.outdir,str(self)),"w")
        self._file.write(string)
        self._file.flush()
    def IDMACenabled(self):
        return (self._regs["SDMMC_BMOD"]&0x80)>0
    def resetFifo(self):
        #fifo is empty
        self.regSetBit("SDMMC_STATUS",2)
        #fifo is not full
        self.regResetBit("SDMMC_STATUS",3)
        self._fifo=queue.Queue(256*32)
    def fillFifo(self):
        #fifo is not empty
        self.regResetBit("SDMMC_STATUS",2)
        #fifo is full 
        self.regSetBit("SDMMC_STATUS",3)
    def sendToGdb(self,msg): 
        root=self._parent._parent._parent
        root.system.workload.sendToGdb(msg)
    def triggerGdb(self): 
        root=self._parent._parent._parent
        root.system.workload.triggerGDB(7,0,"",0)
    def handleRegister(self,reg,p):
        if p.isRead():
            p.set_int(self._regs[reg])
        else:
            self._regs[reg]=p.to_int()
            
    def handlePacket(self,p):
        p2=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        p=p2
        if not p.daddr in self._REG_NAMES.keys():
            if p.daddr>0x1000:
                self.handleFifoReq(p)
                return
            #RESP registers unalign access(0x10->0x20):
            if p.daddr>=0x10 and p.daddr<0x20 and p.isRead():
                self.ReadRespUnaligned(p)
                return
            print("error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="SDMMC_STATUS":
            #self.triggerGdb()
            self.handleRegister(reg,p)
        elif reg=="SDMMC_CTRL":
            if p.isRead():
                p.set_int(0x0)
            if p.isWrite():
                if p.to_int()&0x2:
                  self.resetFifo()
                self._regs[reg]=p.to_int()
        elif reg=="SDMMC_BMOD":
            if p.isRead():
                p.set_int(self._regs[reg]&0xfffffffe)
            else:
                self._regs[reg]=p.to_int()
        elif reg=="SDMMC_CMD":
            if p.isWrite():
                self._regs[reg]=p.to_int()
                if self._regs[reg]&0x80000000:
                    self.HandleCmd()
                    self._regs[reg]=self._regs[reg]&~0x80000000
            else:
                p.set_int(self._regs[reg])
        elif reg =="SDMMC_RINTSTS":
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=self._regs[reg]&~(p.to_int()&0x80f)
        elif reg =="SDMMC_IDSTS":
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=self._regs[reg]&~(p.to_int()&0x337)
        elif reg =="SDMMC_MASKINT":
            self.triggerGdb()
            if p.isWrite():
                self.regSet("SDMMC_MINTSTS",0x80f&p.to_int())
                if 0x80f&p.to_int()!=0:
                    self.triggerInt()
                self.triggerInt()
            self.handleRegister(reg,p)
        elif reg=="SDMMC_FIFO_BASE":
            #self.triggerGdb()
            self.handleFifoReq(p)
        elif reg=="SDMMC_DBADDR":
            self.handleRegister(reg,p)
            #self.triggerGdb()
        else:
            
            self.handleRegister(reg,p)
        self.sendToGdb(f"{str(self)}:{reg}:{p.RorW()}{p.size}:{p.to_int():x}\n")
        self.sendToGdb(f"{reg}={self._regs[reg]:x}\n")
        self.writeToFile(f"{str(self)}:{reg}:{p.RorW()}{p.size}:{p.to_int():x}\n")
        self.writeToFile(f"{reg}={self._regs[reg]:x}\n")
        return True
    def dmaEnabled(self):
        return bool(self._regs["SDMMC_CTRL"]&(1<<5))
    #CMD
    def illegalCmdR1(self):
        self._regs["SDMMC_RESP0"]=0x5
    def idleR1(self):
        self._regs["SDMMC_RESP0"]=0x1
    def idleR1b(self):
        self._regs["SDMMC_RESP0"]=0xff01
    def HandleCmd(self):
        raw_cmd=self._regs["SDMMC_CMD"]&0xffffffff
        arg=self._regs["SDMMC_CMDARG"]
        cmd=raw_cmd&0x03f
        cmd_type=""
        if raw_cmd&0x800:
            cmd_type+="t-"
        if raw_cmd&0x1000:
            cmd_type+="auto-"
        if raw_cmd&0x400:
            cmd_type+="W"
        else:
            cmd_type+="R"
        self._regs["SDMMC_RESP0"]=0x1
        self._regs["SDMMC_RESP1"]=0x0
        self._regs["SDMMC_RESP2"]=0x0
        self._regs["SDMMC_RESP3"]=0x0
        self._regs["SDMMC_RINTSTS"]=0x00000006
        print(str(self),":",f"0x{raw_cmd:x}:cmd({cmd_type}:{cmd}):",hex(arg))
        if cmd==0:
            self._regs["SDMMC_RESP0"]=0x1
            self.commanDone()
        elif cmd==2:
            
            self.illegalCmdR1()
            #self._regs["SDMMC_RESP0"]=0xdeadbeef
            #self._regs["SDMMC_RESP1"]=0xdeadbeef
            #self._regs["SDMMC_RESP2"]=0xdeadbeef
            #self._regs["SDMMC_RESP3"]=0xdeadbeef
            self.commanDone()
        elif cmd==3:
            self.idleR1()
            if not(hasattr(self,"_old_rca")):
                self._old_rca=0
            self._regs["SDMMC_RESP0"]=0x0003+(self._old_rca<<16)
            self._old_rca+=1
            self.commanDone()
        elif cmd==5:
            self._regs["SDMMC_RESP0"]= 0x88ffff00
            self.illegalCmdR1()
            self.commandFailure()
        elif cmd==6: #ACMD6
            if self._acmd:
                self._regs["SDMMC_RESP0"]=1
                self.commanDone()
            else:
                fifo=[i+1 for i in range((0x40))]
                fifo[49]=0x2 # (local_2e >> 1 & 1) != 0
                fifo[44]=0x1# (local_31 & 0xf) == 1) 
                fifo[50]=0x0 #(local_2f & 0xf) && ((local_2f & 0xf0) != 0xf0
                fifo[51]=0x0 # (local_30 & 0xf) != 0xf) (local_30 & 0xf0) != 0xf0
                fifo[32]=0x1# || (local_31 == 1 && ((local_3d >> 1 & 1) == 0)), (local_31 & 0xf0) != 0xf0)
                self.pushFifo(fifo)
                self.regSetBit("SDMMC_RINTSTS",3)#data transfer Over
                self.commanDone()
                self.triggerInt()
        elif cmd==7:#r1B
            self.idleR1b()
            self.commanDone()
        elif cmd==8:
            self.illegalCmdR1()
            #self._regs["SDMMC_RESP0"]=0x000001AA
            self.commanDone()
        elif cmd==9:#SEND_CSD:/sys/block/device/mmcblk1/csd
            self._regs["SDMMC_RESP3"]=0x400e0032
            self._regs["SDMMC_RESP2"]=0x53590000
            self._regs["SDMMC_RESP1"]=0xe8f37f80 
            self._regs["SDMMC_RESP0"]=0x0a4040df
            self.commanDone()
            self.triggerGdb()
        elif cmd==12:
            self.regSet("SDMMC_RINTSTS",0xc)
            self._regs["SDMMC_RESP0"]= 0x1
            self.commanDone()
        elif cmd==16:#blockLen
            self._card_block_len=arg
            self.idleR1()
            self.commanDone()
        elif cmd==17:#READ_SINGLE_BLOCK
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_readSingleBlock(arg)
            else:
                self.FIFO_readSingleBlock(arg)
            #self.regSetBit("SDMMC_RINTSTS",3)#Data transfer over
            #self.regSetBit("SDMMC_RINTSTS",2)
            self.commanDone()
            self._regs["SDMMC_RINTSTS"]=0xc
        elif cmd==18:#READ_MULTIPLE_BLOCK
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_readMultipleBlock(arg)
            else:
                self.FIFO_readMultipleBlock(arg)
            #self.regSetBit("SDMMC_RINTSTS",3)#Data transfer over
            #self.regSetBit("SDMMC_RINTSTS",2)
            self.commanDone()
            self._regs["SDMMC_RINTSTS"]=0xc
            
        elif cmd==55:
            self._acmd=True
            self._regs["SDMMC_CMD"]
            self._regs["SDMMC_RESP0"]=0x7F#why does this work ?
            self.commanDone()
        elif cmd==41:#send OCR
            self._regs["SDMMC_RESP0"]= 0xc0ff8000 
            #self._regs["SDMMC_RESP0"]=int(input("input RESP0:"),16)
            self.commanDone()
        elif cmd==51:
            self._regs["SDMMC_RINTSTS"]=0x002c
            base=self._regs["SDMMC_FIFO_BASE"]
            blk_count=self._regs["SDMMC_BYTCNT"]
            blk_size=self._regs["SDMMC_BLKSIZ"]
            fifo=[0 for i in range((8))]
            self.pushFifo(fifo)
            self.regReset("SDMMC_CMD",0x4200)
            self.commanDone()
        
        else:
            self.illegalCmdR1()
            self.commanDone()
            pass
        if cmd!=55:
            self._acmd=False
        
        #self.triggerGdb()
        resp=self._regs["SDMMC_RESP0"]
        print(str(self),":",f"0x{raw_cmd:x}:cmd({cmd_type}:{cmd}):",hex(arg),"->",hex(resp))
        msg=f"{str(self)}: 0x{raw_cmd:x}:cmd({cmd_type}:{cmd}):{arg:x}->{resp:x}\n"
        self.sendToGdb(msg)
        self.writeToFile(msg)
        
    def receive(self,data):
        if(self.IDMACenabled()):
            self.launchIDMAC(data)
        else:
            self.pushFifo(data)
    def readMultipleBlocks(self,offset):
        if(self.IDMACenabled()):
            self.IDMAC_readMultipleBlock(offset)
        else:
            self.readFifo(offset)
    def readSingleBlock(self,offset):
        if(self.IDMACenabled()):
            self.IDMAC_readSingleBlock(offset)
        else:
            self.readFifo(offset)
    def IDMAC_readMultipleBlock(self,offset):
        addr=self._regs["SDMMC_DBADDR"]
        desc=IDMAC_desc(addr,self)
        desc.readData(offset)
        self.regResetBit("SDMMC_IDSTS",0)#Transmit
        self.regResetBit("SDMMC_IDSTS",1)#Receive
        self.regSetBit("SDMMC_IDSTS",1)
        self.regSetBit("SDMMC_IDSTS",8)
        self.regResetBit("SDMMC_IDSTS",10)
        self.regResetBit("SDMMC_IDSTS",11)
        self.regResetBit("SDMMC_IDSTS",12)
        #self.triggerGdb()
    def IDMAC_readSingleBlock(self,offset):
        addr=self._regs["SDMMC_DBADDR"]
        desc=IDMAC_desc(addr,self)
        desc.readSingleBlock(offset)
        self.regResetBit("SDMMC_IDSTS",0)#Transmit
        self.regResetBit("SDMMC_IDSTS",1)#Receive
        self.regSetBit("SDMMC_IDSTS",1)
        self.regSetBit("SDMMC_IDSTS",8)
        self.regResetBit("SDMMC_IDSTS",10)
        self.regResetBit("SDMMC_IDSTS",11)
        self.regResetBit("SDMMC_IDSTS",12)
        #self.triggerGdb()
        
    def FIFO_readSingleBlock(self,offset):
        blklen=self._card_block_len
        data=self.readBlock(offset,blklen)
        self.pushFifo(data)
        self.triggerGdb()
    def FIFO_readMultipleBlock(self,offset):
        blklen=self._card_block_len
        for i in range(4):
            data=self.readBlock(offset,blklen)
            self.pushFifo(data)
            offset+=1
        self.triggerGdb()