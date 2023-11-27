import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from rk_pi4.rk_device import *#rk_device
class RK_DDRC(RK_Pio):
    
    _REG_NAMES={
        #0x2fc:"SDRAM_CAP_INFO_RANK",
        #0x300:"SDRAM_CAP_INFO_COL",
        #0x304:"SDRAM_CAP_INFO_BK",
        #0x308:"SDRAM_CAP_INFO_BW",
        #0x30c:"SDRAM_CAP_INFO_DBW",
        #0x310:"SDRAM_CAP_INFO_ROW_3_4",
        #0x314:"SDRAM_CAP_INFO_CS0_ROW",
        #0x318:"SDRAM_CAP_INFO_CS1_ROW",
        #0x31c:"SDRAM_CAP_INFO_CS0_H16B_ROW",
        #0x320:"SDRAM_CAP_INFO_CS1_H16B_ROW",
        #0x324:"SDRAM_CAP_INFO_DDRCONFIG",
    }
    _REG_DEFAULT={
       
    }
    
    
   
    #PHY_REGS => 0x2000 to 0x2efc
    
    def __init__(self, **kwargs):
        super(RK_DDRC,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._reg_names={}
        self.add_pctl_regs()
        self.add_phy_regs()
        self.add_pi_regs()
        self._unknown_reg={}
        self.saved={}
    #PCTL_REGS=> 0x0 to 0x530
    def add_pctl_regs(self):
        for i in range(332):
            reg=f"SDRAM_PCTL_{i}"
            self._reg_names[0x0+i*4]=reg
            self.regs[reg]=0x0
    #PI_REGS => 0x800 to 0xb20
    def add_pi_regs(self):
        for i in range(200):
            reg=f"SDRAM_PI_{i}"
            self._reg_names[0x800+i*4]=reg
            self.regs[reg]=0x0
    def add_phy_regs(self):
        for i in range(959):
            reg=f"SDRAM_PHY_{i}"
            self._reg_names[0x2000+i*4]=reg
            self.regs[reg]=0x0
    def handleDummy(self,p:RK_Packet):
        if p.isRead():
            if p.daddr in self._unknown_reg.keys():
                    p.set_int(self._unknown_reg[p.daddr])
        else:
            self._unknown_reg[p.daddr] =p.to_int()
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._reg_names.keys():
            if p.isRead():
                self.triggerGdb()
            if p.daddr==0x32c:
                p.set_int(((1<<3)|(1<<21)))
            elif p.daddr==0x2150:
                #self.triggerGdb()
                self.handleDummy(p)
            elif p.daddr==0xab8:
                p.set_int(((1<<20)|(1<<21))) #bit 6 has to be zero
            else:
                self.handleDummy(p)
            self.print_dbg_unknown(p,output=["file","gdb","gem5"])
            return False
        reg=self._reg_names[p.daddr]
        if reg=="SDRAM_PI_174":
            if p.isRead():#memory training complete
                p.set_int(((1<<20)|(1<<21)|(1<<18)|(1<<17)|(1<<16))) #bit 6 has to be zero
        elif reg=="SDRAM_PCTL_203":
            if p.isRead():
                p.set_int(((1<<3)|(1<<21)))
        elif reg=="SDRAM_PCTL_119":
            #mr5!=0 && mr12 ==0x4d && mr14==0x4d
            #mr  entry num is in PCTL_118
             if p.isRead():
                mr_n=((self.regs["SDRAM_PCTL_118"]>>8)&0xff)
                if mr_n==5:
                    p.set_int(0x0)#set to 0x0 to crash RAM verification
                elif mr_n==12 or mr_n==14:
                    p.set_int(0x4d)
                else:
                    p.set_int(0x0)
                 
        else:
            if p.isRead():
                #self.triggerGdb()
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True