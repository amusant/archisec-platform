from m5.defines import buildEnv
import m5
import _m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_realview import fakePioDevice
class RK_PMUSGRF(PyAmbaDmaDevice):
    
    _REG_NAMES={
       0x0000:"SGRF_DDRRGN_CON0",
       0x0004:"SGRF_DDRRGN_CON1",
       0x0008:"SGRF_DDRRGN_CON2",
       0x000c:"SGRF_DDRRGN_CON3",
       0x0010:"SGRF_DDRRGN_CON4",
       0x0014:"SGRF_DDRRGN_CON5",
       0x0018:"SGRF_DDRRGN_CON6",
       0x001c:"SGRF_DDRRGN_CON7",
       0x0020:"SGRF_DDRRGN_CON8",
       0x0024:"SGRF_DDRRGN_CON9",
       0x0028:"SGRF_DDRRGN_CON10",
       0x002c:"SGRF_DDRRGN_CON11",
       0x0030:"SGRF_DDRRGN_CON12",
       0x0034:"SGRF_DDRRGN_CON13",
       0x0038:"SGRF_DDRRGN_CON14",
       0x003c:"SGRF_DDRRGN_CON15",
       0x0040:"SGRF_DDRRGN_CON16",
       0x0044:"SGRF_DDRRGN_CON17",
       0x0048:"SGRF_DDRRGN_CON18",
       0x004c:"SGRF_DDRRGN_CON19",
       0x0050:"SGRF_DDRRGN_CON20",
       0x0054:"SGRF_DDRRGN_CON21",
       0x0058:"SGRF_DDRRGN_CON22",
       0x005c:"SGRF_DDRRGN_CON23",
       0x8020:"SGRF_SOC_CON8",
       0x8024:"SGRF_SOC_CON9",
       0x8028:"SGRF_SOC_CON10",
       0x802c:"SGRF_SOC_CON11",
       0x8030:"SGRF_SOC_CON12",
       0x8034:"SGRF_SOC_CON13",
       0x8038:"SGRF_SOC_CON14",
       0x803c:"SGRF_SOC_CON15",
       0x8040:"SGRF_SOC_CON19",
       0x8044:"SGRF_SOC_CON20",
       0x8048:"SGRF_SOC_CON21",
       0x804c:"SGRF_SOC_CON22",
       
       0xc000:"SGRF_SOC_CON0",
       0xc004:"SGRF_SOC_CON1",
       0xc008:"SGRF_SOC_CON2",
       0xc100:"SGRF_PMU_CON0",
       0xc104:"SGRF_PMU_CON1",
       0xc108:"SGRF_PMU_CON2",
       0xc10c:"SGRF_PMU_CON3",
       0xc110:"SGRF_PMU_CON4",
       0xc114:"SGRF_PMU_CON5",
       0xc118:"SGRF_PMU_CON6",
       0xc11c:"SGRF_PMU_CON7",
       0xc120:"SGRF_PMU_CON8",
       
       0xc180:"SGRF_FASTBOOTADDR",

       0xc240:"SGRF_PMU_SLV_CON0",
       0xc244:"SGRF_PMU_SLV_CON1",
       0xe00c:"SGRF_SOC_CON3", 
       0xe010:"SGRF_SOC_CON4", 
       0xe014:"SGRF_SOC_CON5", 
       0xe018:"SGRF_SOC_CON6", 
       0xe01c:"SGRF_SOC_CON7",
       
       0xe040:"SGRF_SOC_CON16", 
       0xe044:"SGRF_SOC_CON17", 
       0xe048:"SGRF_SOC_CON18", 
       
       0xe3c0:"SGRF_SLV_SECURE_CON0",
       0xe3c4:"SGRF_SLV_SECURE_CON1",
       
       0xe3c8:"SGRF_SLV_SECURE_CON2",
       0xe3cc:"SGRF_SLV_SECURE_CON3",
       0xe3d0:"SGRF_SLV_SECURE_CON4",

    }
    _REG_DEFAULT={
       "SGRF_DDRRGN_CON0" : 0x0,
       "SGRF_DDRRGN_CON1" : 0x0,
       "SGRF_DDRRGN_CON2" : 0x0,
       "SGRF_DDRRGN_CON3" : 0x0,
       "SGRF_DDRRGN_CON4" : 0x0,
       "SGRF_DDRRGN_CON5" : 0x0,
       "SGRF_DDRRGN_CON6" : 0x0,
       "SGRF_DDRRGN_CON7" : 0x0,
       "SGRF_DDRRGN_CON8" : 0x0,
       "SGRF_DDRRGN_CON9" : 0x0,
       "SGRF_DDRRGN_CON10" : 0x0,
       "SGRF_DDRRGN_CON11" : 0x0,
       "SGRF_DDRRGN_CON12" : 0x0,
       "SGRF_DDRRGN_CON13" : 0x0,
       "SGRF_DDRRGN_CON14" : 0x0,
       "SGRF_DDRRGN_CON15" : 0x0,
       "SGRF_DDRRGN_CON16" : 0x0,
       "SGRF_DDRRGN_CON17" : 0x0,
       "SGRF_DDRRGN_CON18" : 0x0,
       "SGRF_DDRRGN_CON19" : 0x0,
       "SGRF_DDRRGN_CON20" : 0x0,
       "SGRF_DDRRGN_CON21" : 0x0,
       "SGRF_DDRRGN_CON22" : 0x0,
       "SGRF_DDRRGN_CON23" : 0x0,
       "SGRF_SOC_CON8" : 0x0,
       "SGRF_SOC_CON9" : 0x0,
       "SGRF_SOC_CON10" : 0x0,
       "SGRF_SOC_CON11" : 0x0,
       "SGRF_SOC_CON12" : 0x0,
       "SGRF_SOC_CON13" : 0x0,
       "SGRF_SOC_CON14" : 0x0,
       "SGRF_SOC_CON15" : 0x0,
       "SGRF_SOC_CON19" : 0x0,
       "SGRF_SOC_CON20" : 0x0,
       "SGRF_SOC_CON21" : 0x0,
       "SGRF_SOC_CON22" : 0x0,
       
       "SGRF_SOC_CON0" : 0x0,
       "SGRF_SOC_CON1" : 0x0,
       "SGRF_SOC_CON2" : 0x0,
       "SGRF_PMU_CON0" : 0x0,
       "SGRF_PMU_CON1" : 0x0,
       "SGRF_PMU_CON2" : 0x0,
       "SGRF_PMU_CON3" : 0x0,
       "SGRF_PMU_CON4" : 0x0,
       "SGRF_PMU_CON5" : 0x0,
       "SGRF_PMU_CON6" : 0x0,
       "SGRF_PMU_CON7" : 0x0,
       "SGRF_PMU_CON8" : 0x0,
       
       "SGRF_FASTBOOTADDR" : 0x0,

       "SGRF_PMU_SLV_CON0" : 0x0,
       "SGRF_PMU_SLV_CON1" : 0x0,
       "SGRF_SOC_CON3" : 0x0, 
       "SGRF_SOC_CON4" : 0x0, 
       "SGRF_SOC_CON5" : 0x0, 
       "SGRF_SOC_CON6" : 0x0, 
       "SGRF_SOC_CON7" : 0x0,
       
       "SGRF_SOC_CON16" : 0x0, 
       "SGRF_SOC_CON17" : 0x0, 
       "SGRF_SOC_CON18" : 0x0, 
       
       "SGRF_SLV_SECURE_CON0" : 0x0,
       "SGRF_SLV_SECURE_CON1" : 0x0,
       
       "SGRF_SLV_SECURE_CON2" : 0x0,
       "SGRF_SLV_SECURE_CON3" : 0x0,
       "SGRF_SLV_SECURE_CON4" : 0x0,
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
    def __init__(self, amba_id=0x0,**kwargs):
        self.amba_id =amba_id
        self.regs=self._REG_DEFAULT.copy()
        super(RK_PMUSGRF,self).__init__(**kwargs)
        self._file=None
        self._gdb_enabled=True
    def get_cpu_entry(self):
        pmu_sgrf_con1=self.regs["SGRF_SOC_CON1"]
        return (0xffff&pmu_sgrf_con1)<<16
    def start_sec_cpu(self):
        deadbeef=self.toDataVec(0xdeadbeaf.to_bytes(4,"little"),4)
        self.dmaWrite(0xff8c0004,deadbeef)
        d=self.toDataVec(self.get_cpu_entry().to_bytes(4,"little"),4)
        self.dmaWrite(0xff8c0008,d)
    def set_reset_addr(self):
        self._parent._parent.reset_addr=self.get_cpu_entry()
        self._parent._parent._ccParams.reset_addr=self.get_cpu_entry()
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
    def HandleRegPacket(self,p:fakePioDevice.Packet,reg):
        if p.isRead():
                p.set_int(self.regs[reg])
        else:
                self.regs[reg]=p.to_int()
    def handlePacket(self,p):
        p2=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        p=p2
        #self.triggerGdb()
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="SGRF_SOC_CON1":
            self.HandleRegPacket(p,reg)
            self.set_reset_addr()
        else:
            self.HandleRegPacket(p,reg)
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True
            
            
"""
 * There are 8 + 1 regions for DDR secure control:
 * DDR_RGN_0 ~ DDR_RGN_7: Per DDR_RGNs grain size is 1MB
 * DDR_RGN_X - the memories of exclude DDR_RGN_0 ~ DDR_RGN_7
 *
 * DDR_RGN_0 - start address of the RGN0
 * DDR_RGN_8 - end address of the RGN0
 * DDR_RGN_1 - start address of the RGN1
 * DDR_RGN_9 - end address of the RGN1
 * ...
 * DDR_RGN_7 - start address of the RGN7
 * DDR_RGN_15 - end address of the RGN7
 * DDR_RGN_16 - bit 0 ~ 7 is bitmap for RGN0~7 secure,0: disable, 1: enable
 *              bit 8 is setting for RGNx, the rest of the memory and region
 *                which excludes RGN0~7, 0: disable, 1: enable
 *              bit 9, the global secure configuration via bypass, 0: disable
 *                bypass, 1: enable bypass
 *
 * @rgn - the DDR regions 0 ~ 7 which are can be configured.
 * @st - start address to set as secure
 * @sz - length of area to set as secure
 * The @st_mb and @ed_mb indicate the start and end addresses for which to set
 * the security, and the unit is megabyte. When the st_mb == 0, ed_mb == 0, the
 * address range 0x0 ~ 0xfffff is secure.
 *
 * For example, if we would like to set the range [0, 32MB) is security via
 * DDR_RGN0, then rgn == 0, st_mb == 0, ed_mb == 31.
 */
 
 """