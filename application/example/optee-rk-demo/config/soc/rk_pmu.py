from m5.defines import buildEnv
import m5
import _m5
from m5.params import *
from m5.proxy import *
from m5.objects.Gic import *
from m5.util.fdthelper import *
from m5.objects.PyPio import *
from m5.objects.PyAmba import *#PyAmbaPioDevice,PyAmbaDevice,PyAmbaIntDevice
from rk_realview import fakePioDevice
from m5.objects.PyPower import PyPowerState
from m5.objects.PyAmbaPower import PyAmbaPowerState
from m5.objects.PowerState import PowerState
class RK_PMU(PyAmbaDevice):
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
        "PMU_PWRDN_CON": 0x000000000,
        "PMU_PWRDN_ST": 0x00000000,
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
    }
    class PMU_PowerState(PyAmbaPowerState):
        def __init__(self,**kwargs):
            super().__init__(**kwargs)
        def updateCallback(self):
            print(f"power {self._dm_id} updated to {self.get()}")
    def __init__(self,**kwargs):
        super(RK_PMU,self).__init__(**kwargs)
        self.regs=self._REG_DEFAULT.copy()
        self._file=None
        self.interrupt=ArmSPI(num=86)
        self._gdb_enabled=True
    def setup(self,system):
        self._power_states=[]
        self._cluster_a53=system.cpu_cluster[0]
        self._cluster_a72=system.cpu_cluster[1]
        dm_id=["cpu_a0","cpu_a1","cpu_a2","cpu_a3","cpu_b0","cpu_b1"]
        for cpu in self._cluster_a53.active_cpus():
            possible_states=cpu.power_state.possible_states
            cpu.power_gating_on_idle=True
            cpu.power_state=RK_PMU.PMU_PowerState(possible_states=possible_states)
            self._power_states.append(cpu.power_state)
        for cpu in self._cluster_a72.active_cpus():
            possible_states=cpu.power_state.possible_states
            cpu.power_state=RK_PMU.PMU_PowerState(possible_states=possible_states)
            cpu.power_gating_on_idle=True
            self._power_states.append(cpu.power_state)
        for i in range(1,len(self._power_states)):
            self._power_states[i]._dm_id=dm_id[i]
            self._power_states[i].default_state="FORCE_OFF"
    
    def set_cpu_power_off(self,id):
        print(f"Switching cpu {id} off")
        cpus=self._cluster_a53.active_cpus()+self._cluster_a72.active_cpus()
        FORCE_OFF=_m5.enum_PwrState.enum_PwrState(5)
        cpus[id].power_state.set(FORCE_OFF)
    def set_cpu_power_on(self,id):
        print(f"Switching cpu {id} on")
        cpus=self._cluster_a53.active_cpus()+self._cluster_a72.active_cpus()
        ON=_m5.enum_PwrState.enum_PwrState(1)
        cpus[id].power_state.set(ON)
        self._parent.pmusgrf.start_sec_cpu()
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
        if not p.daddr in self._REG_NAMES.keys():
            print(self,"error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="":
            pass
        elif reg=="PMU_PWRDN_ST":
            if p.isRead():
                p.set_int(self.regs["PMU_PWRDN_ST"])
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
                self.regs[reg]=self.regs[reg]^(0xc0000)
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
            #self.triggerGdb()
        elif reg=="PMU_PWRDN_CON":
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                val=p.to_int()
                for id in range(6):#6CPU
                    mask=(1<<id)
                    if (val&mask)!=(self.regs[reg]&mask):
                        if (val&mask)>0:#switing off
                            self.set_cpu_power_off(id)
                            #self.triggerGdb()
                        else:
                            self.set_cpu_power_on(id)
                self.regs[reg]=val
                self.regs["PMU_PWRDN_ST"]=val
        elif reg=="PMU_CPU0APM_CON":
            self.HandleRegPacket(p,reg)
            self.triggerGdb()
        elif reg=="PMU_CPU1APM_CON":
            self.HandleRegPacket(p,reg)
            self.triggerGdb()
        elif reg=="PMU_CPU2APM_CON":
            self.HandleRegPacket(p,reg)
            self.triggerGdb()
        elif reg=="PMU_CPU3APM_CON":
            self.HandleRegPacket(p,reg)
            self.triggerGdb()
        elif reg=="PMU_CPU0BPM_CON":
            self.HandleRegPacket(p,reg)
            self.triggerGdb()
        elif reg=="PMU_CPU1BPM_CON":
            self.HandleRegPacket(p,reg)
            self.triggerGdb()
        else:
            if p.isRead():
                p.set_int(self.regs[reg])
            else:
                self.regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self.regs[reg]:x}-0x{p.to_int():x}")
        return True
            