from .i2c_slave import *
class RK_8XX_BASE(I2C_slave):
    ID_MSB=0
    ID_LSB=0
    _default_regs={}
    def __init__(self):
        super().__init__(0x1b)
        self.reg=None
        self.regs=self._default_regs
    def transmit(self,tx_data):
        reg=tx_data[1]
        write=(tx_data[0]&0x1==0)
        if len(tx_data)>2:
            self.regs_write(reg,tx_data[2])
        else:#preparing for next device
            self.reg=reg
            self.print("updated self.reg=",hex(self.reg))
        return True#AK 
    def regs_write(self,addr,val):
        self.regs[addr]=val
        self.print(f"regs write[{addr:x}]={self.regs[addr]:x}")
        
    def regs_read(self,addr,cnt):
        if not addr in self.regs.keys():
            self.regs[addr]=0x0
        self.print(f"regs read[{addr:x}]={self.regs[addr]:x}")
        return [self.regs[addr]]
    def fake_reg(self,cnt):
        return [0x0]*cnt
    def receive(self,mxaddr,mxraddr,cnt):
        raddr=0
        if self.reg!=None:
            raddr=self.reg
            self.reg=None
        else:
            raddr=mxraddr[0]
        if raddr==0x17:#id_MSB
            return [self.ID_MSB]
        elif raddr==0x18:#ID_LSB
            return [self.ID_LSB]
        else:
            return self.regs_read(raddr,cnt)

class RK_8XX(RK_8XX_BASE):
    def __init__(self,ID_MSB,ID_LSB):
        self.ID_LSB=ID_LSB
        self.ID_MSB=ID_MSB
        super().__init__()
    def transmit(self,tx_data):
        reg=tx_data[1]
        write=(tx_data[0]&0x1==0)
        if len(tx_data)>2:
            self.regs_write(reg,tx_data[2])
        else:#preparing for next device
           self.reg=reg
           if reg==0x17 or reg==0x16:
             return False#NAK 
        return True#AK 
    def receive(self,mxaddr,mxraddr,cnt):
        raddr=0
        if self.reg!=None:
            raddr=self.reg
            self.reg=None
        else:
            raddr=mxraddr[0]
        if raddr==0x17:#id_MSB
            return [self.ID_MSB]
        elif raddr==0x18:#ID_LSB
            return [self.ID_LSB]
        elif raddr==0xed:#id_MSB CHIP NAME
            return [self.ID_MSB]
        elif raddr==0xee:#ID_LSB CHIP VER
            return [self.ID_LSB]
        else:
            return self.regs_read(raddr,cnt)

class RK_808(RK_8XX_BASE):
    ID_MSB=0
    ID_LSB=0
class RK_809(RK_8XX_BASE):
    ID_MSB=0x80
    ID_LSB=0x92
    _default_regs={0x17:0x06,0x18:0xc8}
    def transmit(self,tx_data):
        reg=tx_data[1]
        write=(tx_data[0]&0x1==0)
        if len(tx_data)>2:
            self.regs_write(reg,tx_data[2])
        else:#preparing for next device
           self.reg=reg
           if reg==0x17 or reg==0x16:
             return False#NAK 
        return True#AK 
    def receive(self,mxaddr,mxraddr,cnt):
        raddr=0
        if self.reg!=None:
            raddr=self.reg
            self.reg=None
        else:
            raddr=mxraddr[0]
        if raddr==0xed:#id_MSB CHIP NAME
            return [self.ID_MSB]
        elif raddr==0xee:#ID_LSB CHIP VER
            return [self.ID_LSB]
        else:
            return self.regs_read(raddr,cnt)
