from m5.params import *
from m5.proxy import *
import _m5
import m5
import os
from m5.util.fdthelper import *
from ...rk33xx.rk_device  import *
#from .rk_sdmmc import RK_sdMMC
class IDMAC_desc:
    def __init__(self,addr,dev:RK_Amba) -> None:
        self.addr=addr
        self.dev=dev
        DES0=self.DES(0)
        self.DES0=DES0
        DES1=self.DES(1)
        DES2=self.DES(2)
        DES3=self.DES(3)
        self.dev.print("new IDMAC:",hex(addr),DES0,DES1,DES2,DES3,output=["gem5","file"])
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
        self.dev.print(f"decoded {self.about()}",output=["gem5","file"])
    def about(self):
        out=f"{self}:start:{self.firstDesc},end:{self.lastDesc},c:{self.chain},EoR:{self.EndOfRing},"
        out+=f"b1@{self.buffer1Addr:x}:0x{self.buffer1Size:x},"
        if not self.chain:
            out+=f"b2@{self.buffer2Addr:x}:0X{self.buffer2Size:x},"
        else:
            out+=f"nx@{self.nextChain:x},b2s:0x{self.buffer2Size:x},"
        return out
    def pushAll(self,data):
        next=self
        remainingData=data
        while(next!=None and len(remainingData)>0):
            next_next=next.next()
            string=f"{next}:push {next.total_size()}/{len(data)} ,nx={next_next}"
            self.dev.print(string,output=["gem5","file"])
            byte_len=next.pushToBuffers(remainingData)
            remainingData=remainingData[byte_len:]
            next.clearOwn()
            next=next_next
            
    def total_size(self):
        if self.chain:
            return self.buffer1Size
        else:
            return self.buffer1Size + self.buffer2Size
                
    def pushToBuffers(self,data:list):
        #return accessed sized
        if len(data)==0:
            return 0
        data_1=data[0:self.buffer1Size]
        if len(data_1)>0:
            string=f"IDMAC {len(data_1)} to buff1@{self.buffer1Addr:x},bsize={self.buffer1Size}"
            self.dev.print(string,output=["gem5","file"])
            tmpdata=self.toPyData(data_1,len(data_1))
            self.dev.dmaWrite(self.buffer1Addr,tmpdata,False)
            self.setIDSTS(False)
        if self.chain or len(data_1)>=len(data):
            return len(data_1)
        data_2=data[self.buffer1Size:self.buffer1Size+self.buffer2Size]
        if len(data_2)>0:
            string=f"IDMAC {len(data_2)} to buff2@{self.buffer2Addr:x},bsize={self.buffer2Size}"
            self.dev.print(string,output=["gem5","file"])
            tmpdata=self.toPyData(data_2,len(data_2))
            self.dev.dmaWrite(self.buffer2Addr,tmpdata,False)
            self.setIDSTS(False)
        return len(data_2)+len(data_1)
    def pullFromBuffers(self):
        #return data
        data=[]
        data_1=self.newPyData(self.buffer1Size)
        
        string=f"IDMAC {len(data_1)} from buff1@{self.buffer1Addr:x},bsize={self.buffer1Size}"
        self.dev.print(string,output=["gem5","file"])
        if len(data_1)>0:
            self.dev.dmaRead(self.buffer1Addr,data_1,False)
            self.setIDSTS(True)
            data+=self.toList(data_1)
        if self.chain:
            return data
        data_2=self.newPyData(self.buffer2Size)
        string=f"IDMAC {len(data_2)} from buff2@{self.buffer2Addr:x},bsize={self.buffer2Size}"
        self.dev.print(string,output=["gem5","file"])
        if len(data_2)>0:
            self.dev.dmaRead(self.buffer2Addr,data_2,False)
            self.setIDSTS(True)
            data+=self.toList(data_2)
        return data    
    def readToBuffers(self,offset,max_byte_len=None):
        #return next and data_len
        byte_len=self.total_size()
        if max_byte_len!=None:
            byte_len=min(max_byte_len,byte_len)
        data=self.dev.SD_readBlock(offset,byte_len)
        next=self.next()
        self.dev.print(f"{self}: read@{offset}->d[{len(data)}] nx={next}",output=["gem5","file"])
        data_len=self.pushToBuffers(data)
        
        self.clearOwn()
        if next!=None:
            return next,data_len
        else:
            return None,data_len
    def writeFromBuffers(self,offset,max_byte_len=None):
        byte_len=self.total_size()
        if max_byte_len!=None:
            byte_len=min(max_byte_len,byte_len)
        next=self.next()
        data=self.pullFromBuffers()
        self.dev.print(f"{self}: writed@{offset}->d[{len(data)}  nx={next}",output=["gem5","file"])
        
        tmpdata=data[:byte_len]
        self.dev.SD_writeBlock(offset,tmpdata)
        
        self.clearOwn()
        if next!=None:
            return next,len(tmpdata)
        else:
            return None,len(tmpdata)
        
            #
    def readAll(self,base_offset,max_block_cnt=None):
        blk_len=self.dev.getSD_BlockLen()
        next=self
        max_len=None
        if max_block_cnt!=None:
            max_len=max_block_cnt*blk_len
        offset=base_offset
        while(next!=None and (max_len==None or max_len>0)):
            next,byte_len=next.readToBuffers(offset,max_len)
            if max_len!=None:
                max_len-=byte_len
            offset+=byte_len//self.dev.getSD_BlockUnit()
    def writeAll(self,base_offset,max_block_cnt=None):
        blk_len=self.dev.getSD_BlockLen()
        next=self
        max_len=None
        if max_block_cnt!=None:
            max_len=max_block_cnt*blk_len
        offset=base_offset
        while(next!=None and (max_len==None or max_len>0)):
            next,byte_len=next.writeFromBuffers(offset,max_len)
            if max_len!=None:
                max_len-=byte_len
            offset+=byte_len//self.dev.getSD_BlockUnit()
    
    def setIDSTS(self,transmit=True):
        #False for receive
        if not self.disableInteruptOnComplete:
            if transmit:
                self.dev.regSetBit("SDMMC_IDSTS",0)
            else:
                self.dev.regSetBit("SDMMC_IDSTS",1)
            
    def next(self):
            if self.EndOfRing:
                return None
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
                DSL=(self.dev.regs["SDMMC_BMOD"]&0x7c)>>2
                DSL=DSL*4
                return IDMAC_desc(self.addr+DSL,self.dev)
    def DES(self,i):
        DES=_m5.PyData(4)
        self.dev.dmaRead(self.addr+i*4,DES,False)
        return DES
    def setOwn(self):
        DES0=self.DES(0)
        DES0[3]=0x80|DES0[3]
        self.dev.dmaWrite(self.addr,DES0,False)
    def clearOwn(self):
        #The IDMAC clears this bit when it completes the data
        #transfer.
        DES0=self.DES(0)
        DES0[3]=0x7f&DES0[3]
        self.dev.dmaWrite(self.addr,DES0,False)
    def datahex(self,d):
        out=""
        for a in d:
            out+=f"{a:x}, "
        return out
    def __str__(self):
        return f"IDMAC_desc@0x{self.addr:x}"
    def newPyData(self,veclen):
        return _m5.PyData(veclen)
    def toPyData(self,data,veclen):
        veclen=min(len(data),veclen)
        if type(data)!=_m5.PyData:
            tmpdata=self.newPyData(veclen)
            for i in range(veclen):
                tmpdata[i]=data[i]
            return tmpdata
        else:
            return data
    def toList(self,data_vec):
        return [data_vec[i] for i in range(len(data_vec))]