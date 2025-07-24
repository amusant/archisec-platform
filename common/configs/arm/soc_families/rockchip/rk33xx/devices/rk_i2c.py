import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from ..rk_device import *
class RK_I2C(RK_Amba):
    
    _REG_NAMES={
        0x0000:"RKI2C_CON", # control register, defaut: 0x00000000
        0x0004:"RKI2C_CLKDIV", # clock divider register, defaut: 0x00000001
        0x0008:"RKI2C_MRXADDR", # the slave address accessed for master rx mode, defaut: 0x00000000
        0x000c:"RKI2C_MRXRADDR", # the slave register addressaccessed for master rx mode, defaut: 0x00000000
        0x0010:"RKI2C_MTXCNT", # master transmit count, defaut: 0x00000000
        0x0014:"RKI2C_MRXCNT", # master rx count, defaut: 0x00000000
        0x0018:"RKI2C_IEN", # interrupt enable register, defaut: 0x00000000
        0x001c:"RKI2C_IPD", # interrupt pending register, defaut: 0x00000000
        0x0020:"RKI2C_FCNT", # finished count, defaut: 0x00000000
        0x0024:"RKI2C_SCL_OE_DB", # slave hold debounce configureregister, defaut: 0x00000020
        0x0100:"RKI2C_TXDATA0", # I2C tx data register 0 , defaut: 0x00000000
        0x0104:"RKI2C_TXDATA1", # I2C tx data register 1, defaut: 0x00000000
        0x0108:"RKI2C_TXDATA2", # I2C tx data register 2, defaut: 0x00000000
        0x010c:"RKI2C_TXDATA3", # I2C tx data register 3, defaut: 0x00000000
        0x0110:"RKI2C_TXDATA4", # I2C tx data register 4, defaut: 0x00000000
        0x0114:"RKI2C_TXDATA5", # I2C tx data register 5, defaut: 0x00000000
        0x0118:"RKI2C_TXDATA6", # I2C tx data register 6, defaut: 0x00000000
        0x011c:"RKI2C_TXDATA7", # I2C tx data register 7, defaut: 0x00000000
        0x0200:"RKI2C_RXDATA0", # I2C rx data register 0, defaut: 0x00000000
        0x0204:"RKI2C_RXDATA1", # I2C rx data register 1, defaut: 0x00000000
        0x0208:"RKI2C_RXDATA2", # I2C rx data register 2, defaut: 0x00000000
        0x020c:"RKI2C_RXDATA3", # I2C rx data register 3, defaut: 0x00000000
        0x0210:"RKI2C_RXDATA4", # I2C rx data register 4, defaut: 0x00000000
        0x0214:"RKI2C_RXDATA5", # I2C rx data register 5, defaut: 0x00000000
        0x0218:"RKI2C_RXDATA6", # I2C rx data register 6, defaut: 0x00000000
        0x021c:"RKI2C_RXDATA7", # I2C rx data register 7, defaut: 0x00000000
        0x0220:"RKI2C_ST", # status debug register, defaut: 0x00000000
    }
    _REG_DEFAULT={
        "RKI2C_CON": 0x00000000,
        "RKI2C_CLKDIV": 0x00000001,
        "RKI2C_MRXADDR": 0x00000000,
        "RKI2C_MRXRADDR": 0x00000000,
        "RKI2C_MTXCNT": 0x00000000,
        "RKI2C_MRXCNT": 0x00000000,
        "RKI2C_IEN": 0x00000000,
        "RKI2C_IPD": 0x00000000,
        "RKI2C_FCNT": 0x00000000,
        "RKI2C_SCL_OE_DB": 0x00000020,
        "RKI2C_TXDATA0": 0x00000000,
        "RKI2C_TXDATA1": 0x00000000,
        "RKI2C_TXDATA2": 0x00000000,
        "RKI2C_TXDATA3": 0x00000000,
        "RKI2C_TXDATA4": 0x00000000,
        "RKI2C_TXDATA5": 0x00000000,
        "RKI2C_TXDATA6": 0x00000000,
        "RKI2C_TXDATA7": 0x00000000,
        "RKI2C_RXDATA0": 0x00000000,
        "RKI2C_RXDATA1": 0x00000000,
        "RKI2C_RXDATA2": 0x00000000,
        "RKI2C_RXDATA3": 0x00000000,
        "RKI2C_RXDATA4": 0x00000000,
        "RKI2C_RXDATA5": 0x00000000,
        "RKI2C_RXDATA6": 0x00000000,
        "RKI2C_RXDATA7": 0x00000000,
        "RKI2C_ST": 0x00000000,
    }
    def check_interrupt(self):
        ipd=self.regs["RKI2C_IPD"]
        ien=self.regs["RKI2C_IEN"]
        old_ipd=self._old_ipd
        new_ipd=(ipd^old_ipd)&ipd
        if new_ipd&ien>0:
            if not self.isIntActive():
                self.raiseInt()
                self.print(self,"interrupt")
        if old_ipd!=ipd:
            if ipd&ien==0:
                self.clearInt()
    def __init__(self, i2c_slaves=[],**kwargs):
        super(RK_I2C,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._i2c_slaves= i2c_slaves
        self._fake_i2c=[]
        if self.connected():
           self.print(self," i2c slave present:",self._i2c_slaves) 
    def fake_transmit(self,tx_data):
        addr=tx_data[0]>>1
        write=(tx_data[0]&0x1)==0
        if write:
            self._fake_i2c[addr]=sum([(tx_data[i+1]<<(8*i)) for i in range(len(tx_data)-1)])
            self.print(f"fake i2c_w[{addr:x}]={self._fake_i2c[addr]:x}")
    def fake_receive(self,mxaddr,mxraddr,cnt):
        addr=mxaddr[0]>>1
        raddr=mxraddr[0]>>1
        self.print(f"fake i2c_r[{addr:x}]={self._fake_i2c[addr]:x}")
        return list(self._fake_i2c[addr].to_bytes(cnt,"little"))
    def connected(self):
        return len(self._i2c_slaves)>0
    def connect(self,slave):
        self._i2c_slaves.append(slave)
        slave._i2c_host=self
    def i2c_received_byte(self):
        self.regs["RKI2C_IPD"]|=(1<<1)
    def i2c_transmited_byte(self):
        self.regs["RKI2C_IPD"]|=(1<<0)
    def i2c_transmit_finished(self):
        self.regs["RKI2C_IPD"]|=(1<<2)
    def i2c_receive_finished(self):
        self.regs["RKI2C_IPD"]|=(1<<3)  
    def i2c_stop(self):
        self.regs["RKI2C_IPD"]|=(1<<5)
    def i2c_start(self):
        self.regs["RKI2C_IPD"]|=(1<<4)
    def i2c_ack(self):
        pass
    def i2c_nak(self):
        self.regs["RKI2C_IPD"]|=(1<<6)
    def i2c_txdata(self):
        cnt=self.regs["RKI2C_MTXCNT"]
        all_data=sum([list(self.regs[f"RKI2C_TXDATA{i}"].to_bytes(min(cnt-i*4,4),"little")[:(cnt-i*4)]) for i in range(cnt//4+1)],[])
        return all_data
    def i2c_mrxaddr(self):
        addr=self.regs["RKI2C_MRXADDR"]
        if (addr&(1<<24))>0:
            if (addr&(1<<25))>0:
                if (addr&(1<<25))>0:
                    return [addr&0xff,(addr&0xff00)>>8,(addr&0xff0000)>>16]
                else:
                    return [addr&0xff,(addr&0xff00)>>8]
            else:
              return [addr&0xff]
        else:
            return []
    def i2c_mrxraddr(self):
        addr=self.regs["RKI2C_MRXRADDR"]
        if (addr&(1<<24))>0:
            if (addr&(1<<25))>0:
                if (addr&(1<<25))>0:
                    return [addr&0xff,(addr&0xff00)>>8,(addr&0xff0000)>>16]
                else:
                    return [addr&0xff,(addr&0xff00)>>8]
            else:
              return [addr&0xff]
        else:
            return []
    def i2c_rxdata(self,data):
        for i in range(8):
            self.regs[f"RKI2C_RXDATA{i}"]=0
            if i*4 <len(data):#4byte per register
                for k in range(4):
                    if i*4+k<len(data):
                        self.regs[f"RKI2C_RXDATA{i}"]=(data[i*4+k]<<(k*8))
    def i2c_transmit(self):
        txdata=self.i2c_txdata()
        print(self,"sending:",txdata)
        self.regs["RKI2C_MTXCNT"]=0
        self.i2c_transmit_finished()
        self.i2c_transmited_byte()
        if not self.connected():
            self.i2c_nak()
            pass
            #self.fake_transmit(txdata)
        else:
            
            for s in self._i2c_slaves:
                 if s.match(txdata):
                     
                     self.print(self,"match with",s)
                     if not s.transmit(txdata):
                        self.i2c_nak()
                     return
        self.i2c_nak()
        
    def i2c_receive(self):
        addr=self.i2c_mrxaddr()
        r_addr=self.i2c_mrxraddr()
        cnt=self.regs["RKI2C_MRXCNT"]
        self.regs["RKI2C_MRXCNT"]=0
        self.print(self,"sending:",addr,r_addr,cnt)
        self.i2c_receive_finished()
        self.i2c_received_byte()
        if not self.connected():
            self.i2c_nak()
            pass
            #data=self.fake_receive(addr,r_addr,cnt)
            #self.i2c_rxdata(data)
        else:
            
            for s in self._i2c_slaves:
                 if s.match_mrxaddr(addr):
                     
                     self.print(self,"match with",s)
                     data=s.receive(addr,r_addr,cnt)
                     self.i2c_rxdata(data)
                     return
        self.i2c_nak()
    
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            self.print(self,"error unknow register:",hex(p.daddr))
            return False
        #REG name
        self._old_ipd=self.regs["RKI2C_IPD"]
        reg=self._REG_NAMES[p.daddr]
        #reg dispatch
        if reg=="RKI2C_IPD":
            #self.triggerGdb()
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                #write 1 to clear
                self.regs[reg]&=~p.to_int()
        elif reg=="RKI2C_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                self.regs[reg]=val
                if (val&(1<<4))>0:
                    self.i2c_stop()
                elif (val&(1<<3))>0:
                    self.i2c_start()

                    
        elif reg=="RKI2C_MTXCNT":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
                self.i2c_transmit()
        elif reg=="RKI2C_MRXCNT":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
                self.i2c_receive()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.check_interrupt()
        string=f"{reg}:0x{self.regs[reg]:x}-[{p.RorW()}:0x{p.to_int():x}]"
        self.print(f"{string}",output=["gem5","file"])
            