from m5.defines import buildEnv
from m5.params import *
from m5.proxy import *
import m5
import os
from m5.util.fdthelper import *
from m5.objects.TestPio import *
from m5.objects.TestAmba import *
from rk_realview import fakePioDevice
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
        "SDMMC_STATUS": 0x00000506,#adding card present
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
        "SDMMC_FIFO_BASE": 0x00000000,
    }
    def __init__(self, **kwargs):
        super(RK_sdMMC,self).__init__(**kwargs)
        self._regs=self._REG_DEFAULT.copy()
        self._file=None
    def writeToFile(self, string):
        if self._file==None:
            self._file=open(os.path.join(m5.options.outdir,str(self)),"w")
        self._file.write(string)
        self._file.flush()
    def resetFifo(self):
        #fifo is not empty
        self._regs["SDMMC_STATUS"]=self._regs["SDMMC_STATUS"]|0x4
        #fifo is full
        self._regs["SDMMC_STATUS"]=self._regs["SDMMC_STATUS"]&~0x8
    def fillFifo(self):
        #fifo is not empty
        self._regs["SDMMC_STATUS"]=self._regs["SDMMC_STATUS"]&~0x4
        #fifo is full
        self._regs["SDMMC_STATUS"]=self._regs["SDMMC_STATUS"]|0x8
    def sendToGdb(self,msg): 
        root=self._parent._parent._parent
        root.system.workload.sendToGdb(msg)
    def triggerGdb(self): 
        root=self._parent._parent._parent
        root.system.workload.triggerGDB(7,0,"",0)
    def handlePacket(self,p):
        p2=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        p=p2
        if not p.daddr in self._REG_NAMES.keys():
            #RESP registers unalign access(0x10->0x20):
            if p.daddr>=0x10 and p.daddr<0x20 and p.isRead():
                self.ReadRespUnaligned(p)
                return
            print("error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="SDMMC_STATUS":
            self.triggerGdb()

        if reg=="SDMMC_CTRL":
            if p.isRead():
                p.set_int(0x0)
            if p.isWrite():
               self.resetFifo()
        elif reg=="SDMMC_BMOD":
            if p.isRead():
                p.set_int(self._regs[reg]&0xffffffff)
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
                #self._regs[reg]=0x00004006
                #self._regs[reg]=0x00000
            else:
                self._regs[reg]=self._regs[reg]&~(p.to_int()&~0xf)
        else:
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=p.to_int()
            
        self.sendToGdb(f"{str(self)}:{reg}:{p.RorW()}{p.size}:{p.to_int():x}\n")
        self.sendToGdb(f"{reg}={self._regs[reg]:x}\n")
        self.writeToFile(f"{str(self)}:{reg}:{p.RorW()}{p.size}:{p.to_int():x}\n")
        self.writeToFile(f"{reg}={self._regs[reg]:x}\n")
        return True
    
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
        self._regs["SDMMC_RINTSTS"]=0x00004006
        if cmd==2:
            self._regs["SDMMC_RESP0"]=0xdeadbeef
            self._regs["SDMMC_RESP1"]=0xdeadbeef
            self._regs["SDMMC_RESP2"]=0xdeadbeef
            self._regs["SDMMC_RESP3"]=0xdeadbeef
        elif cmd==3:
            self._regs["SDMMC_RESP0"]=0xdeadbeef
        elif cmd==5:
            self._regs["SDMMC_RESP0"]= 0x88ffff00
        elif cmd==55:
            self._regs["SDMMC_CMD"]
            self._regs["SDMMC_RESP0"]=0xdeadbeef#why does this work ?
        elif cmd==41:
            self._regs["SDMMC_RESP0"]=0xc0ff8080
        elif cmd==51:
            self._regs["SDMMC_RINTSTS"]=0xa288
            base=self._regs["SDMMC_FIFO_BASE"]
            blk_count=self._regs["SDMMC_BYTCNT"]
            blk_size=self._regs["SDMMC_BLKSIZ"]
            self.maWrite(base,blk_count*blk_size*[0xea])
            self.fillFifo()
            self._regs["SDMMC_CMD"]=self._regs["SDMMC_CMD"]|(1<<14)
        
        elif cmd==12:
            self._regs["SDMMC_RINTSTS"]=0x00400f
            self._regs["SDMMC_RESP0"]= 0x88ffff00
        else:
            pass
        
        self.triggerGdb()
        resp=self._regs["SDMMC_RESP0"]
        print(str(self),":",f"0x{raw_cmd:x}:cmd({cmd_type}:{cmd}):",hex(arg),"->",resp)
        msg=f"{str(self)}: 0x{raw_cmd:x}:cmd({cmd_type}:{cmd}):{arg:x}->{resp:x}\n"
        self.sendToGdb(msg)
        self.writeToFile(msg)