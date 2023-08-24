from .i2c_slave import *
class RK_8XX(I2C_slave):
    ID_MSB=0
    ID_LSB=0
    def __init__(self):
        super().__init__(0x1b)
        self.reg=None
        self.regs={}
    def transmit(self,tx_data):
        self.reg=tx_data[1]
        write=(tx_data[0]&0x1==0)
        if len(tx_data)>2:
            self.regs_write(self.reg,tx_data[2])
        print("updated self.reg=",hex(self.reg))
        return True#AK 
    def regs_write(self,addr,val):
        self.regs[addr]=val
        print(f"regs write[{addr:x}]={self.regs[addr]:x}")
        
    def regs_read(self,addr,cnt):
        if not addr in self.regs.keys():
            self.regs[addr]=0x0
        print(f"regs read[{addr:x}]={self.regs[addr]:x}")
        return [self.regs[addr]]
    def fake_reg(self,cnt):
        return [0x0]*cnt
    def receive(self,mxaddr,raddr,cnt):
        if self.reg==0x17:#id_MSB
            return [self.ID_MSB]
        elif self.reg==0x18:#ID_LSB
            return [self.ID_LSB]
        else:
            return self.regs_read(self.reg,cnt)
class RK_808(RK_8XX):
    ID_MSB=0
    ID_LSB=0
class RK_809(RK_8XX):
    ID_MSB=0x80
    ID_LSB=0x90
    pass
