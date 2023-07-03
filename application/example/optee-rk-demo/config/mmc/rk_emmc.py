from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.TestPio import *
from m5.objects.TestAmba import *
from rk_realview import fakePioDevice
class RK_eMMC(TestAmbaDevice):
    
    _REG_NAMES={
        0x0000:"MMC_SADDR", # System address/ Argument 2 register , default: 0x00000000
        0x0004:"MMC_BLKSIZ", # Block size register , default: 0x0000
        0x0006:"MMC_BLKCNT", # Block count register , default: 0x0000
        0x0008:"MMC_ARG", # Argument register , default: 0x00000000
        0x000c:"MMC_TRANSMOD", # Transfer mode register , default: 0x0000
        0x000e:"MMC_CMD", # Command register , default: 0x0000
        0x0010:"MMC_RESP0", # Response register bit [31:0] , default: 0x00000000
        0x0014:"MMC_RESP1", # Response register bit [63:32] , default: 0x00000000
        0x0018:"MMC_RESP2", # Response register bit [95:64] , default: 0x00000000
        0x001c:"MMC_RESP3", # Response register bit [127:98] , default: 0x00000000
        0x0020:"MMC_BUFFER", # Buffer data port register , default: 0x00000000
        0x0024:"MMC_PRESTS", # Present state register , default: 0x1fff0000
        0x0028:"MMC_HOSTCTRL1", # Host control 1 register , default: 0x00
        0x0029:"MMC_PWRCTRL", # Power control register , default: 0x00
        0x002a:"MMC_BLKGAPCTRL", # Block gap control register , default: 0x00
        0x002c:"MMC_CLKCTRL", # Clock control Register , default: 0x0000
        0x002e:"MMC_TIMEOUT", # Timeout control register , default: 0x00
        0x002f:"MMC_SWRST", # Software reset register , default: 0x00
        0x0030:"MMC_NORINTSTS", # Normal interrupt status register , default: 0x0000
        0x0032:"MMC_ERRINTSTS", # Error interrupt status register , default: 0x0000
        0x0034:"MMC_NORINTSTSENA", # Normal interrupt status enable register , default: 0x0000
        0x0036:"MMC_ERRINTSTSENA", # Error interrupt status enable register , default: 0x0000
        0x0038:"MMC_NORINTSIGENA", # Normal interrupt signal enable register , default: 0x0000
        0x003a:"MMC_ERRINTSIGENA", # Error interrupt signal enable register , default: 0x0000
        0x003c:"MMC_ACMDERRSTS", # Auto CMD error status register , default: 0x0000
        0x003e:"MMC_HOSTCTRL2", # Host Control 2 Register , default: 0x0000
        0x0040:"MMC_CAP", # 44ed0000 Capabilities register , default: 0x80002007
        0x0050:"MMC_FEACMD", # Force event register for Auto CMD error status , default: 0x0000
        0x0052:"MMC_FEERRINT", # Force event register for error interrupt status , default: 0x0000
        0x0054:"MMC_ADMAERRSTS", # ADMA error status register , default: 0x0000
        0x0058:"MMC_ADMAADDR", # 00000000 ADMA system address register , default: 0x00000000
        0x0060:"MMC_PVALINIT", # Preset value register for Initialization , default: 0x0000
        0x0062:"MMC_PVALDS", # Preset value register for Default Speed , default: 0x0000
        0x0064:"MMC_PVALHS", # Preset value register for High Speed , default: 0x0000
        0x0066:"MMC_PVALSDR12", # Preset value register for SDR12 , default: 0x0000
        0x0068:"MMC_PVALSDR25", # Preset value register for SDR25 , default: 0x0000
        0x006a:"MMC_PVALSDR50", # Preset value register for SDR50 , default: 0x0000
        0x006c:"MMC_PVALSDR104", # Preset value register for SDR104 , default: 0x0000
        0x006e:"MMC_PVALDDR50", # Preset value register for DDR50 , default: 0x0000
        0x0070:"MMC_BOOTTIMEOUT", # Boot timeout control register , default: 0x00000000
        0x0074:"MMC_PVALHS400", # Preset value register for HS400 , default: 0x0000
        0x0078:"MMC_VENDOR", # Vendor register , default: 0x0000
        0x00fc:"MMC_SLOTINTSTS", # Slot interrupt status register , default: 0x0000
        0x00fe:"MMC_VERSION", # Host controller version register , default: 0x1002
        0x0200:"MMC_CQVER", # Command queueing version register , default: 0x00000510
        0x0204:"MMC_CQCAP", # Command queueing capabilities register , default: 0x00000000
        0x0208:"MMC_CQCFG", # Command queueing configuration register , default: 0x00000000
        0x020c:"MMC_CQCTRL", # Command queueing control register , default: 0x00000000
        0x0210:"MMC_CQINTSTS", # Command queueing interrupt status register , default: 0x00000000
        0x0214:"MMC_CQINTSTSENA", # Command queueing interrupt status enable register , default: 0x00000000
        0x0218:"MMC_CQINTSIGENA", # Command queueing interrupt signal enable register  , default: 0x00000000

        0x021c:"MMC_CQINTCOAL", # Command queueing interrupt coalescing register , default: 0x00000000
        0x0220:"MMC_CQTDLBA", # Command queueing task descriptor list base address register , default: 0x00000000
        0x0224:"MMC_CQTDLBAU", # Command queueing task descriptor list base address upper 32bits register , default: 0x00000000
        0x0228:"MMC_CQTDB", # Command queueing task doorbell register , default: 0x00000000
        0x022c:"MMC_CQTDBN", # Command queueing task doorbell notification register , default: 0x00000000
        0x0230:"MMC_CQDQSTS", # Command queueing device queue status register , default: 0x00000000
        0x0234:"MMC_CQDPT", # Command queueing device pending tasks register , default: 0x00000000
        0x0238:"MMC_CQTCLR", # Command queueing task clear register , default: 0x00000000
        0x0240:"MMC_CQSSC1", # Command queueing send status configuration register 1 , default: 0x00011000
        0x0244:"MMC_CQSSC2", # Command queueing send status configuration register 2 , default: 0x00000000
        0x0248:"MMC_CQCRDT", # Command queueing command response for direct-command task register , default: 0x00000000
        0x0250:"MMC_CQRMEM", # Command queueing response mode error mask register , default: 0xfdf9a080
        0x0254:"MMC_CQTEI", # Command queueing task error information register , default: 0x00000000
        0x0258:"MMC_CQCRI", # Command queueing command response index register , default: 0x00000000
        0x025c:"MMC_CQCRA", # Command queueing command response argument register , default: 0x00000000
    }
    _REG_DEFAULT={
        "MMC_SADDR":0x00000000,
        "MMC_BLKSIZ":0x0000,
        "MMC_BLKCNT":0x0000,
        "MMC_ARG":0x00000000,
        "MMC_TRANSMOD":0x0000,
        "MMC_CMD":0x0000,
        "MMC_RESP0":0x00000000,
        "MMC_RESP1":0x00000000,
        "MMC_RESP2":0x00000000,
        "MMC_RESP3":0x00000000,
        "MMC_BUFFER":0x00000000,
        "MMC_PRESTS":0x1fff0000,
        "MMC_HOSTCTRL1":0x00,
        "MMC_PWRCTRL":0x00,
        "MMC_BLKGAPCTRL":0x00,
        "MMC_CLKCTRL":0x0000,
        "MMC_TIMEOUT":0x00,
        "MMC_SWRST":0x00,
        "MMC_NORINTSTS":0x0000,

        "MMC_ERRINTSTS":0x0000,
        "MMC_NORINTSTSENA":0x0000,
        "MMC_ERRINTSTSENA":0x0000,
        "MMC_NORINTSIGENA":0x0000,
        "MMC_ERRINTSIGENA":0x0000,
        "MMC_ACMDERRSTS":0x0000,
        "MMC_HOSTCTRL2":0x0000,
        "MMC_CAP":0x8000200744ed0000,
        "MMC_FEACMD":0x0000,
        "MMC_FEERRINT":0x0000,
        "MMC_ADMAERRSTS":0x0000,
        "MMC_ADMAADDR":0x00000000,
        "MMC_PVALINIT":0x0000,
        "MMC_PVALDS":0x0000,
        "MMC_PVALHS":0x0000,
        "MMC_PVALSDR12":0x0000,
        "MMC_PVALSDR25":0x0000,
        "MMC_PVALSDR50":0x0000,
        "MMC_PVALSDR104":0x0000,
        "MMC_PVALDDR50":0x0000,
        "MMC_BOOTTIMEOUT":0x00000000,
        "MMC_PVALHS400":0x0000,
        "MMC_VENDOR":0x0000,
        "MMC_SLOTINTSTS":0x0000,
        "MMC_VERSION":0x1002,
        "MMC_CQVER":0x00000510,
        "MMC_CQCAP":0x00000000,
        "MMC_CQCFG":0x00000000,
        "MMC_CQCTRL":0x00000000,
        "MMC_CQINTSTS":0x00000000,
        "MMC_CQINTSTSENA":0x00000000,
        "MMC_CQINTSIGENA":0x00000000,

        "MMC_CQINTCOAL":0x00000000,
        "MMC_CQTDLBA":0x00000000,
        "MMC_CQTDLBAU":0x00000000,
        "MMC_CQTDB":0x00000000,
        "MMC_CQTDBN":0x00000000,
        "MMC_CQDQSTS":0x00000000,
        "MMC_CQDPT":0x00000000,
        "MMC_CQTCLR":0x00000000,
        "MMC_CQSSC1":0x00011000,
        "MMC_CQSSC2":0x00000000,
        "MMC_CQCRDT":0x00000000,
        "MMC_CQRMEM":0xfdf9a080,
        "MMC_CQTEI":0x00000000,
        "MMC_CQCRI":0x00000000,
        "MMC_CQCRA":0x00000000,
    }
    def __init__(self, **kwargs):
        super(RK_eMMC,self).__init__(**kwargs)
        self._regs=self._REG_DEFAULT.copy()
        self._file=None
    def sendToGdb(self,msg): 
        root=self._parent._parent._parent
        root.system.workload.sendToGdb(msg)
    def triggerGdb(self): 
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
        if not p.daddr in self._REG_NAMES.keys():
            #RESP registers unalign access(0x10->0x20):
            if p.daddr>=0x10 and p.daddr<0x20 and p.isRead():
                self.ReadRespUnaligned(p)
                return
            print("error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="MMC_CAP":
            if p.isRead():
                p.set_int(0x0)
        elif reg=="MMC_VERSION":
            if p.isRead():
                p.set_int(0x0)
        elif reg=="MMC_CMD":
            if p.isWrite():
                self._regs["MMC_CMD"]=p.to_int()
                self.HandleCmd()
        elif reg=="MMC_NORINTSTS":
            if p.isRead():
                p.set_int(self._regs[reg])
            #self._regs["MMC_NORINTSTS"]=0x0
        elif reg=="MMC_SWRST":
            if p.isRead():
                p.set_int(0x0)#everything is ready
                #p.set_int(0xffff)#failure
            else:
                pass
        elif reg=="MMC_PRESTS":
            if p.isRead():
                #self.triggerGdb()
                
                p.set_int(0x000b0000)
                p.set_int(0x000b0000)
        elif reg=="MMC_CLKCTRL":
            if p.isRead():
                #clock is stable
                p.set_int(self._regs[reg]|0x2)
            else:
                self._regs[reg]=p.to_int()
        elif reg=="MMC_HOSTCTRL1":#8bit
            if p.isRead():
                p.set_int(0b00000000)
            else:
                pass   
        elif reg == "MMC_NORINTSTSENA":
            if p.isWrite() and p.to_int()!=0:
                self.triggerInt()
                self._regs["MMC_NORINTSTS"]=0x8
                #self.triggerGdb()
        else:
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=p.to_int()
            
            #self.triggerGdb()
        self.sendToGdb(f"{str(self)}:{reg}:{p.RorW()}{p.size}:{p.to_int():x}\n")
        self.sendToGdb(f"{reg}={self._regs[reg]:x}\n")
        self.writeToFile(f"{str(self)}:{reg}:{p.RorW()}{p.size}:{p.to_int():x}\n")
        return True
    
    def HandleCmd(self):
        raw_cmd=self._regs["MMC_CMD"]&0xff
        arg=self._regs["MMC_ARG"]
        cmd=raw_cmd&0x03f
        cmd_type=(raw_cmd>>(7))&0x3
        self._regs["MMC_RESP0"]=0x05
        self._regs["MMC_NORINTSTS"]=0x000060f3
        if cmd_type==0:
            if cmd==0:
               self._regs["MMC_RESP0"]=0x5
            elif cmd==2:#ALL_SEND_CID
                self._regs["MMC_RESP0"]=0xdeadbeef
                self._regs["MMC_RESP0"]=0x0
                self._regs["MMC_NORINTSTS"]=0x08000
                
            elif cmd==9:
                self._regs["MMC_RESP0"]=0x1
            elif cmd==26:#PROGRAM_CSD
                self._regs["MMC_RESP0"]=0xdeadbeef
            elif cmd==58:#Read OCR
                self._regs["MMC_RESP0"]=0x7fffffff
                self._regs["MMC_RESP1"]=0x1
        elif cmd_type==1:
            
            self._regs["MMC_RESP0"]=0x1
        
        resp=self._regs["MMC_RESP0"]
        print(str(self),":",f"0x{raw_cmd:x}:cmd({cmd_type}:{cmd}):",hex(arg),"->",resp)
       
    
    def ReadRespUnaligned(self,p):
        resp0=self._regs["MMC_RESP0"]
        resp1=self._regs["MMC_RESP1"]
        resp2=self._regs["MMC_RESP2"]
        resp3=self._regs["MMC_RESP3"]
        big_resp=(resp0.to_bytes(4,"little")+resp1.to_bytes(4,"big")+
            resp2.to_bytes(4,"big")+resp3.to_bytes(4,"big"))
        offset=p.daddr-0x10
        for i in range(p.size):
            p.data[i]=big_resp[offset+i]
