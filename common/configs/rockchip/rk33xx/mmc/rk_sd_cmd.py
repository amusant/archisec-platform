from m5.params import *
from m5.proxy import *
import _m5
import m5
import os
from m5.util.fdthelper import *
from ...rk33xx.rk_device  import *
import queue
from .rk_sd import RK_SD

class RK_SD_cmdHandler(RK_SD):
    
    def commandDone(self):
        self.regSetBit("SDMMC_RINTSTS",2)#CommandDone
        #self.regResetBit("SDMMC_RINTSTS",1)
        self.regResetBit("SDMMC_CMD",31)
    def dataTransferOver(self):
        self.regSetBit("SDMMC_RINTSTS",3)
    def commandFailure(self):
        self.regSetBit("SDMMC_RINTSTS",2)#CommandDone
        self.regSetBit("SDMMC_RINTSTS",1)#Err
        self.regResetBit("SDMMC_CMD",31)
    def commandTimeout(self):
        self.regSetBit("SDMMC_RINTSTS",8)#Tiemout
        self.regSetBit("SDMMC_RINTSTS",2)#CommandDone
        self.regResetBit("SDMMC_CMD",31)

    #CMD
    def illegalCmdR1(self):
        self.regs["SDMMC_RESP0"]=0x5
    def idleR1(self):
        self.regs["SDMMC_RESP0"]=0x1
    def idleR1b(self):
        self.regs["SDMMC_RESP0"]=0xff01
    def idleR2(self):
        self.regs["SDMMC_RESP0"]=0x0901
    def HandleCmd(self):
        raw_cmd=self.regs["SDMMC_CMD"]&0xffffffff
        arg=self.regs["SDMMC_CMDARG"]
        cmd=raw_cmd&0x03f
        response_length=(raw_cmd&(1<<7))>0 #True if a long response
        ccs_expected=(raw_cmd&(1<<23))>0 #DTO expected
        start_cmd=(raw_cmd&(1<<31))>0
        use_hold_reg=(raw_cmd&(1<<29))>0
        volt_switch=(raw_cmd&(1<<28))>0
        stop_abort_cmd=(raw_cmd&(1<<14))>0
        wait_prvdata_complete=(raw_cmd&(1<<13))>0
        send_initialization=(raw_cmd&(1<<15))>0
        send_auto_stop=(raw_cmd&(1<<12))>0
        update_clock_registers_only=(raw_cmd&(1<<21))>0
        self.regs["SDMMC_RESP0"]=0x1
        self.regs["SDMMC_RESP1"]=0x0
        self.regs["SDMMC_RESP2"]=0x0
        self.regs["SDMMC_RESP3"]=0x0
        
        cmd_name_code=f"{'A' if self.getACMD() else ''}CMD{cmd}"
        
        if volt_switch:
            self.regSetBit("SDMMC_RINTSTS",10)#Volt_switch_int
        if update_clock_registers_only:
            #When bit is set, there are no Command Done interrupts because no command is sent to SD_MMC_CEATA
            self.regResetBit("SDMMC_CMD",31)
            #self.triggerGdb()
            self.print(f"0x{raw_cmd:x}:{cmd_name_code}):",hex(arg),"updating clock register",output=["gem5","file"])
            return
        #if not self.sdClockOn() or not self.sdPowerOn():
        #    self.print(f"clock_on:{self.sdClockOn()} power_on{self.sdPowerOn()}",output=["gem5","file"])
        #    self.commandTimeout()
        #    return
        
        
        self.print(str(self),": process ",f"0x{raw_cmd:x}:{cmd_name_code}:",hex(arg),output=("gem5","file"))
        
        if cmd==0:
            if send_initialization:
                #self.triggerGdb()
                self.commandDone()
            else:
                self.regs["SDMMC_RESP0"]=0x1
                self.commandDone()
            #self.triggerGdb()
        elif cmd==1:#SEND_OP_COND => OCR
            self.regs["SDMMC_RESP0"]= self.getSD_OCR()
            self.commandDone()
        elif cmd==2:#ALL_SEND_CID
            format_cid=self.getSD_CID()
            self.regs["SDMMC_RESP3"]=format_cid[3]  
            self.regs["SDMMC_RESP2"]=format_cid[2]
            self.regs["SDMMC_RESP1"]=format_cid[1]
            self.regs["SDMMC_RESP0"]=format_cid[0]
            self.commandDone()
        elif cmd==3:
            self.idleR1()
            if not(hasattr(self,"_old_rca")):
                self._old_rca=0xe624
            self.regs["SDMMC_RESP0"]=0x520+(self._old_rca<<16)
            #self._old_rca
            self.commandDone()
        elif cmd==5:
            self.regs["SDMMC_RESP0"]= 0x88ffff01
            #self.illegalCmdR1()
            self.commandDone()
        elif cmd==6: #ACMD6 and CMD6
            if self.getACMD():
                self.regs["SDMMC_RESP0"]=1
                self.commandDone()
            else:#CMD6=Switch Function Status
                #fifo=[i+1 for i in range((0x40))]
                #fifo[49]=0x2 # (local_2e >> 1 & 1) != 0
                #fifo[44]=0x1# (local_31 & 0xf) == 1) 
                #fifo[50]=0x0 #(local_2f & 0xf) && ((local_2f & 0xf0) != 0xf0
                #fifo[51]=0x0 # (local_30 & 0xf) != 0xf) (local_30 & 0xf0) != 0xf0
                #fifo[32]=0x1# || (local_31 == 1 && ((local_3d >> 1 & 1) == 0)), (local_31 & 0xf0) != 0xf0)
                sfs=self.getSD_SwitchFunctionStatus()
                #self.triggerGdb()
                if self.dmaEnabled():
                    self.IDMAC_pushdata(sfs)
                else:
                    self.pushFifo(sfs)
                    self.fifoRXDR()
                self.commandDone()
                self.dataTransferOver()
        elif cmd==7:#r1B
            self.idleR1b()
            self.commandDone()
        elif cmd==8:#SEND_IF_COND
            self.regs["SDMMC_RESP0"]=0x000001aa
            #self.regs["SDMMC_RESP0"]=0x000001AA
            self.commandDone()
        elif cmd==9:#SEND_CSD:/sys/block/device/mmcblk1/csd
            format_csd=self.getSD_CSD()
            self.regs["SDMMC_RESP3"]=format_csd[3]
            self.regs["SDMMC_RESP2"]=format_csd[2]
            self.regs["SDMMC_RESP1"]=format_csd[1]
            self.regs["SDMMC_RESP0"]=format_csd[0]
            self.commandDone()
            #self.triggerGdb()
        elif cmd==12:#Interupt multiple block OP
            self.dataTransferOver()
            self.regs["SDMMC_RESP0"]= 0x1
            self.setReadingMultipleBlock(False)
            self.setWritingMultipleBlock(False)
            self.commandDone()
        elif cmd==13:
            if self.getACMD():#acmd13
                ssr=self.getSD_StatusRegister()
                #self.regs["SDMMC_RINTSTS"]=0x002c
                if self.dmaEnabled():
                    self.IDMAC_pushdata(ssr)
                else:
                    self.pushFifo(ssr)
                    self.fifoRXDR()
                self.idleR1()
                self.dataTransferOver()
                self.commandDone()
            else:#cmd13 don't use data path
                #self.triggerGdb()
                self.idleR2()
                self.commandDone()
        elif cmd==16:#blockLen
            self.regs["SDCARD_BLOCKLEN"]=arg
            self.idleR1()
            self.commandDone()
        elif cmd==17:#READ_SINGLE_BLOCK
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_readSingleBlock(arg)
            else:
                self.FIFO_readSingleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==18:#READ_MULTIPLE_BLOCK
            if arg==0x4000:
                #self.triggerGdb()
                pass
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_readMultipleBlock(arg)
            else:
                self.FIFO_readMultipleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==23:#SET_BLOCK_COUNT
            #optional
            self.idleR1()
            self.commandDone()
            #self.triggerGdb()
        elif cmd==24:#WRITE_SINGLE_BLOCK
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_writeSingleBlock(arg)
            else:
                self.FIFO_writeSingleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==25:#WRITE_MULTIPLE_BLOCK
            #self.triggerGdb()
            self.idleR1()
            if self.dmaEnabled():
                self.IDMAC_writeMultipleBlock(arg)
            else:
                self.FIFO_writeMultipleBlock(arg)
            self.dataTransferOver()
            self.commandDone()
        elif cmd==55:
            self.setACMD(True)
            self.regs["SDMMC_CMD"]
            self.regs["SDMMC_RESP0"]=0x7F#why does this work ?
            self.commandDone()
        elif cmd==41:#send OCR
            if self.getACMD():
                self.regs["SDMMC_RESP0"]= self.getSD_OCR()
                #self.regs["SDMMC_RESP0"]=int(input("input RESP0:"),16)
                self.commandDone()
        elif cmd==51:
            blk_count=self.regs["SDMMC_BYTCNT"]
            blk_size=self.regs["SDMMC_BLKSIZ"]
            #self.triggerGdb()
            scr=self.getSD_SCR()
            if self.dmaEnabled():
                self.IDMAC_pushdata(scr)
            else:
                self.pushFifo(scr)
                self.fifoRXDR()
            self.dataTransferOver()
            self.commandDone()
        elif cmd==52:
            self.illegalCmdR1()
            self.commandFailure()
            self.triggerGdb()
        else:
            self.illegalCmdR1()
            self.commandDone()
            pass
        if cmd!=55:
            self.setACMD(False)
        #if stop_abort_cmd:
        #    self.regSetBit("SDMMC_RINTSTS",14)
        #self.triggerGdb()
        if ccs_expected:
            self.dataTransferOver()
        resp=f'{self.regs["SDMMC_RESP0"]:x}'
        if response_length:
            resp0=self.regs["SDMMC_RESP0"]
            resp1=self.regs["SDMMC_RESP1"]
            resp2=self.regs["SDMMC_RESP2"]
            resp3=self.regs["SDMMC_RESP3"]
            resp=f'{resp0:x},{resp1:x},{resp2:x},{resp3:x}'
        self.print(f"0x{raw_cmd:x}:{cmd_name_code}:{arg:x}->{resp}",output=["gem5","file"])
        