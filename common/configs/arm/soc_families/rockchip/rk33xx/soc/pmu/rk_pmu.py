import m5
import _m5
from m5.params import *
from m5.proxy import *
from m5.objects.Gic import *
from m5.util.fdthelper import *
from ...rk_device import *
from m5.objects.PyPower import PyPowerState
from m5.objects.PyAmbaPower import PyAmbaPowerState
from m5.objects.PowerState import PowerState
from m5.objects.ArmSystem import ArmSystem


UNDEFINED=_m5.enum_PwrState.enum_PwrState.UNDEFINED
ON=_m5.enum_PwrState.enum_PwrState.ON
OFF=_m5.enum_PwrState.enum_PwrState.OFF
FORCE_OFF=_m5.enum_PwrState.enum_PwrState.FORCE_OFF
#FORCE_ON=_m5.enum_PwrState.enum_PwrState.FORCE_ON
from .pmu_dm import *
from .cpu_dm import *
class RK_PMU(RK_Amba):
    #PowerManagementUnit
    _REG_NAMES={
        0x0000:"PMU_WAKEUP_CFG0", # pmu wakeup configure register 0, defaut: 0x00000000
        0x0004:"PMU_WAKEUP_CFG1", # pmu wakeup configure register 1, defaut: 0x00000000
        0x0008:"PMU_WAKEUP_CFG2", # pmu wakeup configure register 2, defaut: 0x00000000
        0x000c:"PMU_WAKEUP_CFG3", # pmu wakeup configure register 3, defaut: 0x00000000
        0x0010:"PMU_WAKEUP_CFG4", # pmu wakeup configure register 4, defaut: 0x00000000
        0x0014:"PMU_PWRDN_CON", # pmu power down configure register, defaut: 0x00000000
        0x0018:"PMU_PWRDN_ST", # pmu power down status register, defaut: 0x00000000
        0x001c:"PMU_PLL_CON", # PLL low power control register, defaut: 0x00000000
        0x0020:"PMU_PWRMODE_CON", # pmu power mode configure register of common resource, defaut: 0x00000000
        0x0024:"PMU_SFT_CON", # pmu software configure register , defaut: 0x00000000
        0x0028:"PMU_INT_CON", # pmu interrupt configure register, defaut: 0x00000000
        0x002c:"PMU_INT_ST", # pmu interrupt status register, defaut: 0x00000000
        0x0030:"PMU_GPIO0_POS_INT_CON", # pmu gpio0 posedge interruptconfigure register, defaut: 0x00000000
        0x0034:"PMU_GPIO0_NEG_INT_CON", # pmu gpio0 negedge interruptconfigure register, defaut: 0x00000000
        0x0038:"PMU_GPIO1_POS_INT_CON", # pmu gpio1 posedge interruptconfigure register, defaut: 0x00000000
        0x003c:"PMU_GPIO1_NEG_INT_CON", # pmu gpio1 negedge interruptconfigure register, defaut: 0x00000000
        0x0040:"PMU_GPIO0_POS_INT_ST", # pmu gpio0 posedge interrupt status register, defaut: 0x00000000
        0x0044:"PMU_GPIO0_NEG_INT_ST", # pmu gpio0 negedge interrupt status register, defaut: 0x00000000
        0x0048:"PMU_GPIO1_POS_INT_ST", # pmu gpio1 posedge interrupt status register, defaut: 0x00000000
        0x004c:"PMU_GPIO1_NEG_INT_ST", # pmu gpio1 negedge interrupt status register, defaut: 0x00000000
        0x0050:"PMU_PWRDN_INTEN", # pmu power down interrupt enable register, defaut: 0x00000000
        0x0054:"PMU_PWRDN_STATUS", # pmu power down interrupt status register, defaut: 0x00000000
        0x0058:"PMU_WAKEUP_STATUS", # pmu interrupt wakeup status register, defaut: 0x00000000
        0x005c:"PMU_BUS_CLR", # pmu bus clear register, defaut: 0x00000000
        0x0060:"PMU_BUS_IDLE_REQ", # pmu bus idle request register, defaut: 0x00000000
        0x0064:"PMU_BUS_IDLE_ST", # pmu bus idle status register, defaut: 0x00000000
        0x0068:"PMU_BUS_IDLE_ACK", # pmu bus idle ack status register , defaut: 0x00000000
        0x006c:"PMU_CCI500_CON", # CCI-500 low power control register, defaut: 0x00000000
        0x0070:"PMU_ADB400_CON", # adb-400 low power control register, defaut: 0x00000000
        0x0074:"PMU_ADB400_ST", # adb-400 low power status register, defaut: 0x00000000
        0x0078:"PMU_POWER_ST", # pmu power status register, defaut: 0x00000000
        0x007c:"PMU_CORE_PWR_ST", # pmu core power status register, defaut: 0x00000000
        0x0080:"PMU_OSC_CNT", # pmu osc count register, defaut: 0x00000000
        0x0084:"PMU_PLLLOCK_CNT", # pmu pll lock count register, defaut: 0x00000000
        0x0088:"PMU_PLLRST_CNT", # pmu pll reset count register, defaut: 0x00000000
        0x008c:"PMU_STABLE_CNT", # pmu power stable count register, defaut: 0x00000000
        0x0090:"PMU_DDRIO_PWRON_CNT", # pmu ddrio power on count register, defaut: 0x00000000
        0x0094:"PMU_WAKEUP_RST_CLR_CNT", # pmu wakeup reset clear count register, defaut: 0x00000000
        0x0098:"PMU_DDR_SREF_ST", # pmu ddr self refresh status register, defaut: 0x00000000
        0x009c:"PMU_SCU_L_PWRDN_CNT", # pmu scu_l power down count register, defaut: 0x00005dc0
        0x00a0:"PMU_SCU_L_PWRUP_CNT", # pmu scu_l power up count register, defaut: 0x00005dc0
        0x00a4:"PMU_SCU_B_PWRDN_CNT", # pmu scu_b power down countregister, defaut: 0x00005dc0
        0x00a8:"PMU_SCU_B_PWRUP_CNT", # pmu scu_b power up count register, defaut: 0x00005dc0
        0x00ac:"PMU_GPU_PWRDN_CNT", # pmu gpu power down count register, defaut: 0x00005dc0
        0x00b0:"PMU_GPU_PWRUP_CNT", # pmu gpu power up count register, defaut: 0x00005dc0
        0x00b4:"PMU_CENTER_PWRDN_CNT", # pmu center power down countregister, defaut: 0x00005dc0
        0x00b8:"PMU_CENTER_PWRUP_CNT", # pmu center power up countregister, defaut: 0x00005dc0
        0x00bc:"PMU_TIMEOUT_CNT", # pmu timeout count register, defaut: 0x00000000
        0x00c0:"PMU_CPU0APM_CON", # pmu cpu0 auto power down control register, defaut: 0x00000000
        0x00c4:"PMU_CPU1APM_CON", # pmu cpu1 auto power down control register, defaut: 0x00000000
        0x00c8:"PMU_CPU2APM_CON", # pmu cpu2 auto power down control register, defaut: 0x00000000
        0x00cc:"PMU_CPU3APM_CON", # pmu cpu3 auto power down control register, defaut: 0x00000000
        0x00d0:"PMU_CPU0BPM_CON", # pmu cluster_b cpu0 auto powerdown control register, defaut: 0x00000000
        0x00d4:"PMU_CPU1BPM_CON", # pmu cluster_b cpu0 auto powerdown control register, defaut: 0x00000000
        0x00d8:"PMU_NOC_AUTO_ENA", # NOC auto domain clock gating disable enable register, defaut: 0x00000000
        0x00dc:"PMU_PWRDN_CON1", # pmu power down configure register1, defaut: 0x00000000
        0x00f0:"PMU_SYS_REG0", # pmu system register 0, defaut: 0x00000000
        0x00f4:"PMU_SYS_REG1", # pmu system register 1, defaut: 0x00000000
        0x00f8:"PMU_SYS_REG2", # pmu system register 2, defaut: 0x00000000
        0x00fc:"PMU_SYS_REG3", # pmu system register 3 , defaut: 0x00000000
    }
    _REG_DEFAULT={
        "PMU_WAKEUP_CFG0": 0x00000000,
        "PMU_WAKEUP_CFG1": 0x00000000,
        "PMU_WAKEUP_CFG2": 0x00000000,
        "PMU_WAKEUP_CFG3": 0x00000000,
        "PMU_WAKEUP_CFG4": 0x00000000,
        "PMU_PWRDN_CON": 0x000000003e,
        "PMU_PWRDN_ST": 0x00000003e,
        "PMU_PLL_CON": 0x00000000,
        "PMU_PWRMODE_CON": 0x00000000,
        "PMU_SFT_CON": 0x00000000,
        "PMU_INT_CON": 0x00000000,
        "PMU_INT_ST": 0x00000000,
        "PMU_GPIO0_POS_INT_CON": 0x00000000,
        "PMU_GPIO0_NEG_INT_CON": 0x00000000,
        "PMU_GPIO1_POS_INT_CON": 0x00000000,
        "PMU_GPIO1_NEG_INT_CON": 0x00000000,
        "PMU_GPIO0_POS_INT_ST": 0x00000000,
        "PMU_GPIO0_NEG_INT_ST": 0x00000000,
        "PMU_GPIO1_POS_INT_ST": 0x00000000,
        "PMU_GPIO1_NEG_INT_ST": 0x00000000,
        "PMU_PWRDN_INTEN": 0x00000000,
        "PMU_PWRDN_STATUS": 0x00000000,
        "PMU_WAKEUP_STATUS": 0x00000000,
        "PMU_BUS_CLR": 0x00000000,
        "PMU_BUS_IDLE_REQ": 0x00000000,
        "PMU_BUS_IDLE_ST": 0x00000000,
        "PMU_BUS_IDLE_ACK": 0x00000000,
        "PMU_CCI500_CON": 0x00000000,
        "PMU_ADB400_CON": 0x00000000,
        "PMU_ADB400_ST": 0x00000000,
        "PMU_POWER_ST": 0x00000000,
        "PMU_CORE_PWR_ST": 0x0000303c,#BIG WFE => [13:12]=0x3000 ; LITTLE WFE => [5:2]=0x3c
        "PMU_OSC_CNT": 0x00000000,
        "PMU_PLLLOCK_CNT": 0x00000000,
        "PMU_PLLRST_CNT": 0x00000000,
        "PMU_STABLE_CNT": 0x00000000,
        "PMU_DDRIO_PWRON_CNT": 0x00000000,
        "PMU_WAKEUP_RST_CLR_CNT": 0x00000000,
        "PMU_DDR_SREF_ST": 0x00000000,
        "PMU_SCU_L_PWRDN_CNT": 0x00005dc0,
        "PMU_SCU_L_PWRUP_CNT": 0x00005dc0,
        "PMU_SCU_B_PWRDN_CNT": 0x00005dc0,
        "PMU_SCU_B_PWRUP_CNT": 0x00005dc0,
        "PMU_GPU_PWRDN_CNT": 0x00005dc0,
        "PMU_GPU_PWRUP_CNT": 0x00005dc0,
        "PMU_CENTER_PWRDN_CNT": 0x00005dc0,
        "PMU_CENTER_PWRUP_CNT": 0x00005dc0,
        "PMU_TIMEOUT_CNT": 0x00000000,
        "PMU_CPU0APM_CON": 0x00000000,
        "PMU_CPU1APM_CON": 0x00000000,
        "PMU_CPU2APM_CON": 0x00000000,
        "PMU_CPU3APM_CON": 0x00000000,
        "PMU_CPU0BPM_CON": 0x00000000,
        "PMU_CPU1BPM_CON": 0x00000000,
        "PMU_NOC_AUTO_ENA": 0x00000000,
        "PMU_PWRDN_CON1": 0x00000000,
        "PMU_SYS_REG0": 0x00000000,
        "PMU_SYS_REG1": 0x00000000,
        "PMU_SYS_REG2": 0x00000000,
        "PMU_SYS_REG3": 0x00000000,
        #SPECIAL VAR
        "PMU_WAKE_REQ":0x0,
        "PMU_IN_WFI":0x0,
        "PMU_ASLEEP":0x0,
    }
    _DM_ID={
        0:"cpu_a0",
        1:"cpu_a1",
        2:"cpu_a2",
        3:"cpu_a3",
        4:"cpu_b0",
        5:"cpu_b1",
    }
    #pd status 3e

    def __init__(self,**kwargs):
        super(RK_PMU,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self.interrupt=ArmSPI(num=86)
    def startup(self):
        #initializing domain states
        for dm in self._domains:
            dm.startup()
        super().startup()
    def setup(self,system):
        self._system=system
        self._power_states=[]
        self._cluster_a53=system.cpu_cluster[0]
        self._cluster_a72=system.cpu_cluster[1]
        self._domains=[
            PMU_CPU_DM(self,"cpu_l0",0,None,None,0,"PMU_CPU0APM_CON"),
            PMU_CPU_DM(self,"cpu_l1",1,None,None,1,"PMU_CPU1APM_CON"),
            PMU_CPU_DM(self,"cpu_l2",2,None,None,2,"PMU_CPU2APM_CON"),
            PMU_CPU_DM(self,"cpu_l3",3,None,None,3,"PMU_CPU3APM_CON"),
            PMU_CPU_DM(self,"cpu_b0",4,None,None,4,"PMU_CPU0BPM_CON"),
            PMU_CPU_DM(self,"cpu_b1",5,None,None,5,"PMU_CPU1BPM_CON"),
            PMU_DM(self,"scu_l",6,None,True,None),
            PMU_DM(self,"scu_b",7,None,True,None),
            PMU_DM(self,"tcpd0",8,None,True,None),
            PMU_DM(self,"tcpd1",9,None,True,None),
            PMU_DM(self,"cci",10,None,True,None),
            PMU_DM(self,"perilp",11,1,True,None),
            PMU_DM(self,"perihp",12,2,True,None),
            PMU_DM(self,"center",13,14,True,None),
            PMU_DM(self,"vio",14,17,True,None),
            PMU_DM(self,"gpu",15,0,True,None),
            PMU_DM(self,"vcodec",16,3,True,None),#in pd_center
            PMU_DM(self,"vdu",17,4,True,None),#in pd_center
            PMU_DM(self,"rga",18,5,True,None),#in pd_center
            PMU_DM(self,"iep",19,6,True,None),#in pd_center
            PMU_DM(self,"vo",20,[7,8],True,None),#in pd_vio contains vopb and vopl
            PMU_DM(self,"isp0",22,9,True,None),#in pd_vio
            PMU_DM(self,"isp1",23,10,True,None),#in pd_vio
            PMU_DM(self,"hdcp",24,11,True,None),#in pd_vio
            PMU_DM(self,"gmac",25,23,True,None),
            PMU_DM(self,"emmc",26,24,True,None),
            PMU_DM(self,"usb3",27,12,True,None),
            PMU_DM(self,"edp",28,22,True,None),
            PMU_DM(self,"gic",29,27,True,None),
            PMU_DM(self,"sd",30,28,True,None),
            PMU_DM(self,"sdioaudio",31,29,True,None),
            
            PMU_DM(self,"pmum0",None,26,False,None),
            PMU_DM(self,"center1",None,25,True,None),
            PMU_DM(self,"pmu",None,21,False,None),
            PMU_DM(self,"alive",None,20,True,None),
            PMU_DM(self,"msch1",None,19,True,None),#in pd_center
            PMU_DM(self,"msch0",None,18,True,None),#in pd_center
            PMU_DM(self,"ccim1",None,16,False,None),
            PMU_DM(self,"ccim0",None,15,False,None),
            PMU_DM(self,"perilpm0",None,13,False,None),
        ]
    def active_cpus(self,n):
        l=self._cluster_a53.active_cpus()+self._cluster_a72.active_cpus()
        return l[n]
    def resume_cpu(self,n):
        self._domains[n].resume_cpu()
    def suspend_cpu(self,n):
        self._domains[n].resume_cpu()
    def switchedOut_cpus(self,n):
        l=self._cluster_a53.switchedOut_cpus()+self._cluster_a72.switchedOut_cpus()
        if n<len(l):
            return l[n]
        else:
            return None
    def cpus_context_update(self):
        cpus=self._cluster_a53.active_cpus()+self._cluster_a72.active_cpus()
            
        for i in range(len(cpus)):
            cpu=cpus[i]
            cpu.power_state.updateCallback()
            if cpu.power_state.get!=FORCE_OFF:
                self.resume_cpu(i)
    def pwrdn_domain(self,id): #return a list of power domain that correspond to an id
        for dm in self._domains:
            if id==dm.pwrdn_id():
                return dm
    def bus_domain(self,id):
        for dm in self._domains:
            if id in dm.bus_ids():
                return dm
    def handlePacket(self,p:RK_Packet):
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="":
            pass
        elif reg=="PMU_PWRDN_ST":
            if p.isRead():
                p.set_int(self.regs["PMU_PWRDN_ST"])
            #self.triggerGdb()
        elif reg=="PMU_BUS_IDLE_REQ":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                #self.regs[reg]=p.to_int()
                val=p.to_int()
                #oldval=self.regs[reg]
                #self.regs[reg]=val
                for id in range(30):#6CPU
                    mask=(1<<id)
                    if self.bus_domain(id)==None:
                        continue
                    if (val&mask)>0:#doing req
                        self.bus_domain(id).bus_req(id)
                    else:
                        self.bus_domain(id).bus_clr_req(id)
                        #self.triggerGdb()
                #self.triggerGdb()
        elif reg=="PMU_BUS_CLR":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
                #self.triggerGdb()
        elif reg=="PMU_CORE_PWR_ST":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
            #self.triggerGdb()
        elif reg=="PMU_BUS_IDLE_ST":
            if p.isRead():
                p.set_int(self.regs[reg])
                #self.triggerGdb()
            #self.triggerGdb()
        elif reg=="PMU_PWRDN_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                oldval=self.regs[reg]
                self.regs[reg]=val
                for id in range(32):
                    mask=(1<<id)
                    if self.pwrdn_domain(id)==None:
                        continue
                    if (val&mask)!=(oldval&mask):
                        if (val&mask)>0:#switching off
                            self.pwrdn_domain(id).pwrdn()
                            #self.triggerGdb()
                        else:
                            self.pwrdn_domain(id).pwrup()
                
        elif reg=="PMU_CPU0APM_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                self.regs[reg]=3&val
                id=0
                if (val&0x4)>1:
                    self.domains(id).force_wake()
                if (val&0x1)>1:
                    self.domains(id).update_power_state()
        elif reg=="PMU_CPU1APM_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                self.regs[reg]=3&val
                id=1
                if (val&0x4)>1:
                    self.domains(id).force_wake()
                if (val&0x1)>1:
                    self.domains(id).update_power_state()
        elif reg=="PMU_CPU2APM_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                self.regs[reg]=3&val
                id=2
                if (val&0x4)>1:
                    self.domains(id).force_wake()
                if (val&0x1)>1:
                    self.domains(id).update_power_state()
        elif reg=="PMU_CPU3APM_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                self.regs[reg]=3&val
                id=3
                if (val&0x4)>1:
                    self.domains(id).force_wake()
                if (val&0x1)>1:
                    self.domains(id).update_power_state()
        elif reg=="PMU_CPU0BPM_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                self.regs[reg]=3&val
                id=4
                if (val&0x4)>1:
                    self.domains(id).force_wake()
                if (val&0x1)>1:
                    self.domains(id).update_power_state()
        elif reg=="PMU_CPU1BPM_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                self.regs[reg]=3&val
                id=5
                if (val&0x4)>1:
                    self.domains(id).force_wake()
                if (val&0x1)>1:
                    self.domains(id).update_power_state()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        self.print(f"{reg}:0x{self.regs[reg]:x}-{p.RorW()}{p.size()}:0x{p.to_int():x}",output=["file"])
        return True
            
            
    def power_state_verify(self):
        one_active=False
        for i in range(0,6):#CPUS:
             if self._domains[i].isActive():
                  one_active=True
        if not one_active:
            self.print("All CPU are inactive",output=["file"])
            #self.triggerGdb()