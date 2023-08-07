from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *

from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_realview import fakePioDevice
class RK_PMUGRF(PyAmbaPioDevice):
    
    _REG_NAMES={
        0x00000:"PMUGRF_GPIO0A_IOMUX", # GPIO0A iomux control, defaut: 0x00000000
        0x00004:"PMUGRF_GPIO0B_IOMUX", # GPIO0B iomux control, defaut: 0x00000014
        0x00010:"PMUGRF_GPIO1A_IOMUX", # GPIO1A iomux control, defaut: 0x00000000
        0x00014:"PMUGRF_GPIO1B_IOMUX", # GPIO1B iomux control, defaut: 0x00000000
        0x00018:"PMUGRF_GPIO1C_IOMUX", # GPIO1C iomux control, defaut: 0x00000000
        0x0001c:"PMUGRF_GPIO1D_IOMUX", # GPIO1D iomux control, defaut: 0x00000000
        0x00040:"PMUGRF_GPIO0A_P", # GPIO0A PU/PD control, defaut: 0x0000dd5f
        0x00044:"PMUGRF_GPIO0B_P", # GPIO0B PU/PD control, defaut: 0x00000557
        0x00050:"PMUGRF_GPIO1A_P", # GPIO1A PU/PD control, defaut: 0x00006aaa
        0x00054:"PMUGRF_GPIO1B_P", # GPIO1B PU/PD control, defaut: 0x00006955
        0x00058:"PMUGRF_GPIO1C_P", # GPIO1C PU/PD control, defaut: 0x0000a599
        0x0005c:"PMUGRF_GPIO1D_P", # GPIO0D PU/PD control, defaut: 0x00000002
        0x00080:"PMUGRF_GPIO0A_E", # GPIO0A drive strengthcontrol, defaut: 0x00000000
        0x00088:"PMUGRF_GPIO0B_E", # GPIO0D drive strengthcontrol, defaut: 0x00000000
        0x000a0:"PMUGRF_GPIO1A_E", # GPIO1A drive strengthcontrol, defaut: 0x00004000
        0x000a8:"PMUGRF_GPIO1B_E", # GPIO1D drive strengthcontrol, defaut: 0x00000015
        0x000b0:"PMUGRF_GPIO1C_E", # GPIO1C drive strengthcontrol, defaut: 0x00005000
        0x000b8:"PMUGRF_GPIO1D_E", # GPIO1D drive strengthcontrol, defaut: 0x00000001
        0x00100:"PMUGRF_GPIO0L_SR", # GPIO0 A/B SR control, defaut: 0x00000000
        0x00108:"PMUGRF_GPIO1L_SR", # GPIO1 A/B SR control, defaut: 0x00000000
        0x0010c:"PMUGRF_GPIO1H_SR", # GPIO1C/D SR control, defaut: 0x0000000f
        0x00120:"PMUGRF_GPIO0A_SMT", # GPIO0A smit control, defaut: 0x00000000
        0x00124:"PMUGRF_GPIO0B_SMT", # GPIO0B smit control, defaut: 0x00000000
        0x00130:"PMUGRF_GPIO1A_SMT", # GPIO1A smit control, defaut: 0x00000000
        0x00134:"PMUGRF_GPIO1B_SMT", # GPIO1B smit control, defaut: 0x00000000
        0x00138:"PMUGRF_GPIO1C_SMT", # GPIO1C smit control, defaut: 0x00000000
        0x0013c:"PMUGRF_GPIO1D_SMT", # GPIO1D smit control, defaut: 0x00000000
        0x00160:"PMUGRF_GPIO0L_HE", # GPIO0 A/B HE control, defaut: 0x00000000
        0x00180:"PMUGRF_SOC_CON0", # SoC control register 0, defaut: 0x00000320
        0x001a8:"PMUGRF_SOC_CON10", # SoC control register 10, defaut: 0x000061a8
        0x001ac:"PMUGRF_SOC_CON11", # SoC control register 11, defaut: 0x00000000
        0x00240:"PMUGRF_PMUPVTM_CON0", # pmu pvtm configurationregister0, defaut: 0x00000000
        0x00244:"PMUGRF_PMUPVTM_CON1", # pmu pvtm configurationregister1, defaut: 0x00000000
        0x00248:"PMUGRF_PMUPVTM_STATUS0", # pmu pvtm status register, defaut: 0x00000000
        0x0024c:"PMUGRF_PMUPVTM_STATUS1", # pmu pvtm status register, defaut: 0x00000000
        0x00250:"PMUGRF_OSC_E", # OSC control register, defaut: 0x00000006
        0x00300:"PMUGRF_OS_REG0", # os register, defaut: 0x00000000
        0x00304:"PMUGRF_OS_REG1", # os register, defaut: 0x00000000
        0x00308:"PMUGRF_OS_REG2", # os register, defaut: 0x00000000
        0x0030c:"PMUGRF_OS_REG3", # os register, defaut: 0x00000000
    }
    _REG_DEFAULT={
        "PMUGRF_GPIO0A_IOMUX": 0x00000000,
        "PMUGRF_GPIO0B_IOMUX": 0x00000014,
        "PMUGRF_GPIO1A_IOMUX": 0x00000000,
        "PMUGRF_GPIO1B_IOMUX": 0x00000000,
        "PMUGRF_GPIO1C_IOMUX": 0x00000000,
        "PMUGRF_GPIO1D_IOMUX": 0x00000000,
        "PMUGRF_GPIO0A_P": 0x0000dd5f,
        "PMUGRF_GPIO0B_P": 0x00000557,
        "PMUGRF_GPIO1A_P": 0x00006aaa,
        "PMUGRF_GPIO1B_P": 0x00006955,
        "PMUGRF_GPIO1C_P": 0x0000a599,
        "PMUGRF_GPIO1D_P": 0x00000002,
        "PMUGRF_GPIO0A_E": 0x00000000,
        "PMUGRF_GPIO0B_E": 0x00000000,
        "PMUGRF_GPIO1A_E": 0x00004000,
        "PMUGRF_GPIO1B_E": 0x00000015,
        "PMUGRF_GPIO1C_E": 0x00005000,
        "PMUGRF_GPIO1D_E": 0x00000001,
        "PMUGRF_GPIO0L_SR": 0x00000000,
        "PMUGRF_GPIO1L_SR": 0x00000000,
        "PMUGRF_GPIO1H_SR": 0x0000000f,
        "PMUGRF_GPIO0A_SMT": 0x00000000,
        "PMUGRF_GPIO0B_SMT": 0x00000000,
        "PMUGRF_GPIO1A_SMT": 0x00000000,
        "PMUGRF_GPIO1B_SMT": 0x00000000,
        "PMUGRF_GPIO1C_SMT": 0x00000000,
        "PMUGRF_GPIO1D_SMT": 0x00000000,
        "PMUGRF_GPIO0L_HE": 0x00000000,
        "PMUGRF_SOC_CON0": 0x00000320,
        "PMUGRF_SOC_CON10": 0x000061a8,
        "PMUGRF_SOC_CON11": 0x00000000,
        "PMUGRF_PMUPVTM_CON0": 0x00000000,
        "PMUGRF_PMUPVTM_CON1": 0x00000000,
        "PMUGRF_PMUPVTM_STATUS0": 0x00000000,
        "PMUGRF_PMUPVTM_STATUS1": 0x00000000,
        "PMUGRF_OSC_E": 0x00000006,
        "PMUGRF_OS_REG0": 0x00000000,
        "PMUGRF_OS_REG1": 0x00000000,
        "PMUGRF_OS_REG2": 0x32C1F2C1,
        "PMUGRF_OS_REG3": 0x20000005,
    }
    def toDataVec(self,data,veclen):
        veclen=min(len(data),veclen)
        if type(data)!=_m5.DataVec:
            tmpdata=_m5.DataVec(veclen)
            for i in range(veclen):
                tmpdata[i]=data[i]
            return tmpdata
        else:
            return data
    def __init__(self, **kwargs):
        super(RK_PMUGRF,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._file=None
        self._gdb_enabled=True
    def sendToGdb(self,msg): 
        root=self._parent._parent._parent
        root.system.workload.sendToGdb(msg)
    def triggerGdb(self): 
        if self._gdb_enabled:
            root=self._parent._parent._parent
            root.system.workload.triggerGDB(7,0,"",0)
    def writeToFile(self, string):
        if self._file==None:
            self._file=open(os.path.join(m5.options.outdir,str(self)),"w")
        self._file.write(string)
        self._file.flush()
    def handlePacket(self,p):
        p2=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        p=p2
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="PMUGRF_OS_REG2":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
            #self.triggerGdb()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True