from .i2c_slave import *
class AN_SYR83X(I2C_slave):
    ID1=0b10001000
    ID2=0b00000001
    def __init__(self,addr=0x40):#0x40 and 0x41
        super().__init__(addr)
        self.reg=None
        self.regs={}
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
    def receive(self,mxaddr:list,mxraddr:list,cnt):
        raddr=0
        if self.reg!=None:
            raddr=self.reg
            self.reg=None
        else:
            raddr=mxraddr[0]
        if raddr==0x03:#id1 register: 0b10001000
            return [self.ID1]
        elif raddr==0x04:#id2 register 0b00000001
            return [self.ID2]
        elif raddr==0x05:#PGOOD 
            return [0x80]
        else:
            return self.regs_read(raddr,cnt)