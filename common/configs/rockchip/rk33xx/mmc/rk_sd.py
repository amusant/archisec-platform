from m5.params import *
from m5.proxy import *
import _m5
import m5
import os
from m5.util.fdthelper import *
from ...rk33xx.rk_device  import *
import queue

class RK_SD(RK_Amba):
    #REGS:
    # "SDCARD_BLOCKLEN"
    # "SDCARD_STATUS"
    #-0:ACMD
    #-1:readingMultipleBlock
    #-2:writingMultipleBlock
    _readingMultipleBlock=False
    _writingMultipleBlock=False
    def getReadingMultipleBlock(self):
        return self.regs["SDCARD_STATUS"]&(0x1<<1)>0
    def getWritingMultipleBlock(self):
        return self.regs["SDCARD_STATUS"]&(0x1<<2)>0
    def setReadingMultipleBlock(self,val):
        if val:
            self.regSetBit("SDCARD_STATUS",1)
        else:
            self.regResetBit("SDCARD_STATUS",1)
    def setWritingMultipleBlock(self,val):
        if val:
            self.regSetBit("SDCARD_STATUS",2)
        else:
            self.regResetBit("SDCARD_STATUS",2)
    def setACMD(self,val:bool):
        if val:
            self.regSetBit("SDCARD_STATUS",0)
        else:
            self.regResetBit("SDCARD_STATUS",0)
    def getACMD(self):
        return self.regs["SDCARD_STATUS"]&0x1>0
    def getSD_BlockUnit(self):
        ccs=(self.getSD_OCR()&0x40000000)>0
        #SDSC Card (CCS=0) uses byte unit address and SDHC 
        #SDXC Cards (CCS=1) use block unit address (512 Bytes unit)
        if ccs:
            return 512
        else:
            return 1
    def SD_readBlock(self,k,blklen=None,unitblk=None):
        if blklen==None:
            blklen=self.getSD_BlockLen()
        if unitblk==None:
            unitblk=self.getSD_BlockUnit()
        d=None
        offset=k*unitblk
        #d=self.SD_readBlock_IMG(offset,blklen)
        d=self.img().read(offset,blklen)
        self.print(f"IMG read@0x{k:x}={offset} blklen:{blklen},unitblk:{unitblk}",output=["gem5","file"])
        return list(d)
    def SD_writeBlock(self,k,data,blklen=None,unitblk=None):
        if blklen==None:
            blklen=self.getSD_BlockLen()
        if unitblk==None:
            unitblk=self.getSD_BlockUnit()
        offset=k*unitblk
        self.img().write(offset,data)
        self.print(f"IMG write@0x{k:x}={offset} blklen:{len(data)},unitblk:{unitblk}",output=["gem5","file"])
    
    def SD_writeBlock_IMG(self,offset,data):
        #with open(self.img(), 'rb+') as f:
        #    offset=f.seek(offset)
        #    f.write(bytes(data))
        #    f.flush()
        #return offset
        return self.img().write(offset,data)
    def SD_readBlock_IMG(self,offset,lenbytes):
        d=None
        with open(self.img(), 'rb') as f:
            offset=f.seek(offset,0)
            d=f.read(lenbytes)
        return d
    def crc7(self,val):
        poly=0x89
        bit_lenght=1
        while((poly<<bit_lenght)<val):
            bit_lenght+=1
        for i in range(bit_lenght-1,-1,-1):
            if (val>>i)&0x80>0:
                val^=(poly<<i)
        return val
    def getSD_BlockLen(self):
        return self.regs["SDCARD_BLOCKLEN"]
    def getSD_Size(self):
        return self.img().size()
    def getSD_StatusRegister(self):#/sys/block/mmcblk0/device/ssr
        ssr=0x0000000000000028000090000b050900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
        #ssr=ssr&~(0x3<<510)|(0x0<<510)#modding bus width => 1bit
        ssr=ssr.to_bytes(512,"little")
        ssr_out=[]
        for i in range(0,512,4):
             ssr_out+=[ssr[i+3],ssr[i+2],ssr[i+1],ssr[i]]
        return ssr_out
    def getSD_SCR(self):#/sys/block/mmcblk0/device/scr
        scr=0x0225800000000000
        #scr=scr&~(0xf<<56)|(0x0<<56)#Modding SD version (spec 1.0)
        #scr=scr&~(0x1<<47)|(0x0<<47)#removing spec3 bit
        #scr=scr&~(0xf<<48)|(0x0<<48)#Modding Bus width 1 bit
        #scr=scr&~(0x7<<54)|(0x0<<54)#Modding Security => no security
        msb_scr=(scr>>32)&0xffffffff
        
        #msb_scr=0x00258000#Modding SD version (spec 1.0)
        lsb_scr=0x00000000
        msb=list(msb_scr.to_bytes(4,"big"))
        lsb=list(lsb_scr.to_bytes(4,"big"))
        return msb+lsb
    def getSD_CSD(self):#/sys/block/mmcblk0/device/csd
        csd=0x002600325f5a83aefefbcfff928040df
        READ_BL_LEN=(csd>>80)&(0xf) #83:80 (4bit)
        #Three autorized value 
        # 9 , 10,11
        BL_LEN=2**READ_BL_LEN
        C_SIZE_MULT=(csd>>47)&0x7 #(bit)
        C_SIZE=(csd>>62)&0xfff#device sise => 73:62 (12 bit)
        #memory=(C_SIZE+1)*(2**(C_SIZE_MULT+2))*BL_LEN
        memory=self.getSD_Size()
        #modding everything for a size in MB
        READ_BL_LEN=9 #512 bit => 0.5Kib
        C_SIZE_MULT=0#2**(2+8)
        C_SIZE=0x8000
        while(C_SIZE>0xfff):
            if READ_BL_LEN==11:    
                C_SIZE_MULT+=1
                READ_BL_LEN=9
            else:
                READ_BL_LEN+=1
            C_SIZE=((memory//(2**READ_BL_LEN))//((2**(C_SIZE_MULT+2))))-1
        self.print("CSD size:",hex(C_SIZE),hex(READ_BL_LEN),hex(C_SIZE_MULT),hex((C_SIZE+1)*(2**(C_SIZE_MULT+2))*(2**READ_BL_LEN)))
        csd=(csd&~(0xf<<80))|((READ_BL_LEN)<<80)
        csd=(csd&~(0x7<<47))|((C_SIZE_MULT)<<47)
        csd=(csd&~(0xfff<<62))|((C_SIZE)<<62)
        
        csd=csd&~(0x1<<12)#Disabling TMP_WRITE_PROTECT
        
        #FIXING CRC7
        csd^=((self.crc7(csd>>1)&0x3f)<<1)
        m=0xffffffff
        self.print("CSD=",csd,self.crc7(csd>>1))
        return [(csd>>0)&m,(csd>>32)&m,(csd>>64)&m,(csd>>96)&m]
    def getSD_CID(self):
        cid=0x035344535530324780073e139800c87d
        m=0xffffffff
        return [(cid>>0)&m,(cid>>32)&m,(cid>>64)&m,(cid>>96)&m]
    def getSD_OCR(self):
        #CCS=30
        
        ocr=0x80ff8000
        #ocr=0x00ff8000 
        return ocr
    def getSD_SwitchFunctionStatus(self):
        sfs=0x0
        sfs|=(1&0xffff)<<496#Maxium current consumption (1mA)
        sfs|=(0x0&0xffff)<<480#function group 6
        sfs|=(0x0&0xffff)<<464#function group 5
        sfs|=(0x0&0xffff)<<448#function group 4
        sfs|=(0x0&0xffff)<<432#function group 3
        sfs|=(0x0&0xffff)<<416#function group 2
        sfs|=(0x0&0xffff)<<400#function group 1
        sfs|=(0x0&0xf)<<396#function group 6 info
        sfs|=(0x0&0xf)<<392#function group 5 info
        sfs|=(0x0&0xf)<<388#function group 4 info
        sfs|=(0x0&0xf)<<384#function group 3 info
        sfs|=(0x0&0xf)<<380#function group 2 info
        sfs|=(0x0&0xf)<<376#function group 1 info
        sfs|=(0x0&0xff)<<368#data structure 
        #following bit only exit if data structure is 0x1
        sfs|=(0x0&0xffff)<<352#busy status for function group 6
        sfs|=(0x0&0xffff)<<336#busy status for function group 5
        sfs|=(0x0&0xffff)<<320#busy status for function group 4
        sfs|=(0x0&0xffff)<<304#busy status for function group 3
        sfs|=(0x0&0xffff)<<288#busy status for function group 2
        sfs|=(0x0&0xffff)<<272#busy status for function group 1
        sfs=sfs.to_bytes(512,"little")
        return list(sfs)