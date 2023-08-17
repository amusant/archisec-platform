class I2C_slave():
    def __init__(self,addr):
        self.addr=addr
    def match(self,tx_data):
        return (tx_data[0]>>1)==self.addr
    def match_mxaddr(self,mxaddr):
        return (mxaddr[0]>>1)==self.addr
    def transmit(self,tx_data):
        print("default transmit")
        return False#NAK
    def receive(self,mxaddr,addr):
        print("default receive")
        return []