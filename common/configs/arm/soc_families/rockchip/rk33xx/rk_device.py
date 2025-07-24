
from .rk_platform import *
import code
import time
import m5
import os
import _m5
import sys
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice

def ensure_attr(dev,name,default):
    if not hasattr(dev,name):
        setattr(dev,name,default)
def set_data(p,i):
    """set data to int"""
    by=i.to_bytes(len(p.data),"little")
    for j in range(len(p.data)):
        p.data[j]=by[j]

def data_to_int(p):
    """set data to int"""
    out=0
    for j in range(len(p.data)):
        out+=p.data[0]*1<<(j*8)
    return out

class BaseRKDevice():
    platform=Param.Platform(Parent.any)
    class Packet:
        def __init__(self,addr,data,write,secure):
            self.daddr=addr
            self.data=data
            self.write=write
            self.secure=secure
        def isRead(self):
            return not self.write
        def size(self):
            return len(self.data)
        def isWrite(self):
            return self.write
        def isSecure(self):
            return self.secure
        def RorW(self):
            return 'W'if self.write else 'R'
        def to_int(self):
            """return int"""
            out=0
            for j in range(self.size()):
                out+=self.data[j]*1<<(j*8)
            return out
        def to_list(self):
            return [self.data[i] for i in range(self.size())]
        def set_int(self,i):
            """set data to int"""
            m_i=i&((1<<(self.size()*8))-1)
            by=m_i.to_bytes(self.size(),"little")
            for j in range(self.size()):
                self.data[j]=by[j]
        def __str__(self):
            return f" {'W'if self.write else 'R'}@:{hex(self.daddr)}, d:{[hex(d) for d in self.to_list()]}, s:{hex(self.size)}"
    def toDataVec(self,data,veclen):
        veclen=min(len(data),veclen)
        if type(data)!=_m5.PyData:
            tmpdata=_m5.PyData(veclen)
            for i in range(veclen):
                tmpdata[i]=data[i]
            return tmpdata
        else:
            return data
    def __init__(self,):
        self._files={}
        self._gdb_enabled=True
    def sendToGdb(self,msg): 
        if self._parent!=None:
                if self._parent._parent!=None:    
                    root=self._parent._parent._parent
                    if root!=None:
                        root.system.workload.sendToGdb(msg)
    def printToGem5(self,msg):
        print(f"{str(self)}:{msg}",end='')
    def triggerGdb(self,msg=""): 
        if self._gdb_enabled:
            if self._parent!=None:
                if self._parent._parent!=None:    
                    root=self._parent._parent._parent
                    if root!=None:
                        self.sendToGdb(f"Triggered from {self} with {msg}")
                        root.system.workload.triggerGDB(7,0,"",0)
                        
    def print(self,*args,sep=" ",end="\n",output=["gdb","gem5","file"],file_ext=""):
        """
        3 output possible:
        * gem5: automatically add device name
        * gdb: automatically add device name
        * file: automatillcally add current tick
        """
        slienced_output=[]
        if hasattr(self.platform,"_slienced_output"):
            slienced_output=self.platform._slienced_output
        str_arg=[]
        for a in args:
            if type(a)==str:
                str_arg.append(a)
            elif hasattr(a,"__str__"):
                str_arg.append(str(a))
            elif hasattr(a,"__repr__"):
                str_arg.append(a.__repr__())
            else:
                pass
        real_msg=sep.join(str_arg)+end
        for o in output:
            if o not in["gdb","gem5","file"]:
                print("unknow output:",o)
        if "gdb" in output and not "gdb" in slienced_output:
            gdb_msg=f"{self}: {real_msg}"
            self.sendToGdb(gdb_msg)
        if "gem5" in output and not "gem5" in slienced_output:
            gem_msg=f"{self}: {real_msg}"
            print(gem_msg,end="")
        if "file" in output and not "file" in slienced_output:
            file_msg=f"{m5.curTick()}: {real_msg}"
            self.writeToFile(file_msg,file_ext)
    def writeToFile(self, string,file_ext=""):
        if not "system" in self.path_list():
            return
        if file_ext not in self._files:
            file_name=str(self)+file_ext
            self._files[file_ext]=open(os.path.join(m5.options.outdir,file_name),"w")
        self._files[file_ext].write(string)
        self._files[file_ext].flush()
    def handlePacket(self,p):
        print("default function")
        return
    def read(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,False,secure)
        return self.handlePacket(p)
    def write(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,True,secure)
        return self.handlePacket(p)
    def handleRegPacket(self,reg,p:Packet):
        if p.isRead():
            p.set_int(self.regs[reg])
        else:
            self.regs[reg]=p.to_int()
    def regSet(self,reg,mask):
        self.regs[reg]=self.regs[reg]|mask
    def regReset(self,reg,mask):
        self.regs[reg]=self.regs[reg]&~mask
    def regSetBit(self,reg,bit):
         self.regSet(reg,(1<<bit))
    def regResetBit(self,reg,bit):
        self.regReset(reg,(1<<bit))
    
    def print_dbg_reg(self,p,reg,output=["file","gem5","gdb"]):
        self.print(f"{reg}:{self.regs[reg]:x}-{p.RorW()}{p.size()}:0x{p.to_int():x}",output=output)
    def print_dbg_unknown(self,p,output=["file"]):
        self.print(f"UNKNOWN_REG[{p.daddr:x}]-{p.RorW()}{p.size()}:0x{p.to_int():x}",output=output)
    def refresh_module(instance):
        cls=instance.__class__
        modname=cls.__module__
        del sys.modules[modname]
        module=__import__(modname)
        instance.__class__=getattr(module,cls.__name__)
    def runHandlePacket(self,p):
        while True:
            try:
                code.interact(local=locals())
            except SystemExit:
                break
            except:
                print(traceback.format_exc())
        pdb.run("self.handlePacket(self,p2)",globals=globals(),locals=locals())
class RK_Packet(BaseRKDevice.Packet):
    pass
class BaseRKDeviceDma(BaseRKDevice):
    def __init__(self,**kwargs):
        super(BaseRKDeviceDma,self).__init__(**kwargs)
    def dmaWrite(self,daddr,vec,secure):
        pass
    def dmaRead(self,daddr,vec,secure):
        pass
class BaseRKDeviceInt(BaseRKDevice):
    def __init__(self,**kwargs):
        super(BaseRKDeviceInt,self).__init__(**kwargs)
    def clearInt():
        pass
    def raiseInt():
        pass
    def isIntActive(self)->bool:
        return False
    
class BaseRKDeviceAmba(BaseRKDevice):
    def __init__(self,**kwargs):
        super(BaseRKDeviceAmba,self).__init__(**kwargs)
    def dmaWrite(self,daddr,vec,secure):
        pass
    def dmaRead(self,daddr,vec,secure):
        pass
    def clearInt():
        print("ILLEGAL FUN")
        pass
    def raiseInt():
        print("ILLEGAL FUN")
        pass
    def isIntActive(self)->bool:
        print("ILLEGAL FUN")
        pass


class RK_Pio(PyAmbaPioDevice,BaseRKDevice):
    def getCCParams(self):
        #print("getCCParams:",self)
        return super().getCCParams()
    def read(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,False,secure)
        return self.handlePacket(p)
    def write(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,True,secure)
        return self.handlePacket(p)
    def __init__(self,**kwargs):
         super(RK_Pio,self).__init__(**kwargs)
         BaseRKDevice.__init__(self)
         
class RK_PioInt(PyAmbaIntDevice,BaseRKDeviceInt):
    def getCCParams(self):
        #print("getCCParams:",self)
        return super().getCCParams()
    def read(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,False,secure)
        return self.handlePacket(p)
    def write(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,True,secure)
        return self.handlePacket(p)
    def __init__(self,**kwargs):
         super(RK_PioInt,self).__init__(**kwargs)
         BaseRKDeviceInt.__init__(self)
         
class RK_Amba(PyAmbaDevice,BaseRKDeviceAmba):
    def getCCParams(self):
        #print("getCCParams:",self)
        return super().getCCParams()
    def read(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,False,secure)
        return self.handlePacket(p)
    def write(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,True,secure)
        return self.handlePacket(p)
    def __init__(self,**kwargs):
         super(RK_Amba,self).__init__(**kwargs)
         BaseRKDeviceAmba.__init__(self)
         
class RK_PioDma(PyAmbaDmaDevice,BaseRKDeviceDma):
    def getCCParams(self):
        #print("getCCParams:",self)
        return super().getCCParams()
    def read(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,False,secure)
        return self.handlePacket(p)
    def write(self,daddr,data,secure):
        p=BaseRKDevice.Packet(daddr,data,True,secure)
        return self.handlePacket(p)
    def __init__(self,**kwargs):
        super(RK_PioDma,self).__init__(**kwargs)
        BaseRKDeviceDma.__init__(self)
class RK_FakePio(RK_Pio):
    def __init__(self, **kwargs):
        self.amba_id=0
        self.regs={}
        self.saved={}
        super().__init__(**kwargs)
        self._fake_regs=False
        self._trigger_gdb=False
    def handlePacket(self,p:BaseRKDevice.Packet):
        if self._trigger_gdb:
            self.triggerGdb()
        if self._fake_regs:
            if p.isWrite():
                val=p.to_int()
                self.regs[hex(p.daddr)]=val
            else:
                if hex(p.daddr) not in self.regs.keys():
                    self.regs[hex(p.daddr)]=0x0
                    p.set_int(p.daddr)
            self.print(f"0x{p.daddr:x}:{self.regs[p.daddr]:x}-{p.RorW()}{p.size()}:0x{p.to_int():x}",output=["file","gem5"])
        else:
            self.print(f"0x{p.daddr:x}-{p.RorW()}{p.size()}:0x{p.to_int():x}",output=["file","gem5"])
#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice