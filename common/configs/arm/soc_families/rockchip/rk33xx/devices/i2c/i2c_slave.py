class I2C_slave():
    #self.._i2c_host
    def __init__(self,addr):
        self.addr=addr
        self.reg=None
    def i2c_host(self):
        return self._i2c_host
    def match(self,tx_data):
        return (tx_data[0]>>1)==self.addr
    def print(self,*args, **kwargs):
        if hasattr(self,"_i2c_host"):
            return self._i2c_host.print(*args, **kwargs)
        else:
            print(*args, **kwargs)
    def match_mrxaddr(self,mrxaddr):
        return (mrxaddr[0]>>1)==self.addr
    def transmit(self,tx_data):
        self.print("default transmit")
        return False#NAK
    def receive(self,mxaddr,addr,cnt):
        self.print("default receive")
        return []