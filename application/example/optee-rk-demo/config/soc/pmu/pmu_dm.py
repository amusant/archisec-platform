#PMU_PWRDN_ST 

#PMU_PWRDN_CON -> PMU_PWRDN_STATUS 
#PMU_BUS_IDLE_ACK 
#PMU_BUS_IDLE_ST 
#PMU_BUS_IDLE_REQ 
#31 RW 0x0
#pd_sdioaudio_pwrdwn_en
#pd_sdioaudio power down enable
#0: disable
#1: enable

#30 RW 0x0
#pd_sd_pwrdwn_en
#pd_sd power down enable
#0: disable
#1: enable

#29 RW 0x0
#pd_gic_pwrdwn_en
#pd_gic power down enable
#0: disable
#1: enable

#28 RW 0x0
#pd_edp_pwrdwn_en
#pd_edp power down enable
#0: disable
#1: enable

#27 RW 0x0
#pd_usb3_pwrdwn_en
#pd_usb3 power down enable
#0: disable
#1: enable

#26 RW 0x0
#pd_emmc_pwrdwn_en
#pd_emmc power down enable
#0: disable
#1: enable

#25 RW 0x0
#pd_gmac_pwrdwn_en
#pd_gmac power down enable
#0: disable
#1: enable

#24 RW 0x0
#pd_hdcp_pwrdwn_en
#pd_hdcp power down enable
#0: disable
#1: enable 

#23 RW 0x0
#pd_isp1_pwrdwn_en
#pd_isp1 power down enable
#0: disable
#1: enable

#22 RW 0x0
#pd_isp0_pwrdwn_en
#pd_isp0 power down enable
#0: disable
#1: enable

#21 RO 0x0 reserved

#20 RW 0x0
#pd_vo_pwrdwn_en
#pd_vo power down enable
#0: disable
#1: enable

#19 RW 0x0
#pd_iep_pwrdwn_en
#pd_perihp power down enable
#0: disable
#1: enable

#18 RW 0x0
#pd_rga_pwrdwn_en
#pd_rga power down enable
#0: disable
#1: enable

#17 RW 0x0
#pd_vdu_pwrdwn_en
#pd_vdu power down enable
#0: disable
#1: enable

#16 RW 0x0
#pd_vcodec_pwrdwn_en
#pd_perihp power down enable
#0: disable
#1: enable

#15 RW 0x0
#pd_gpu_pwrdwn_en
#pd_gpu power down enable
#0: disable
#1: enable

#14 RW 0x0
#pd_vio_pwrdwn_en
#pd_vio power down enable
#0: disable
#1: enable

#13 RW 0x0
#pd_center_pwrdwn_en
#pd_center power down enable
#0: disable
#1: enable

#12 RW 0x0
#pd_perihp_pwrdwn_en
#pd_perihp power down enable
#0: disable
#1: enable 

#11 RW 0x0
#pd_perilp_pwrdwn_en
#pd_perilp power down enable
#0: disable
#1: enable

#10 RW 0x0
#pd_cci_pwrdwn_en
#pd_cci power down enable
#0: disable
#1: enable

#9 RW 0x0
#pd_tcpd1_pwrdwn_en
#pd_tcpd1 power down enable
#0: disable
#1: enable

#8 RW 0x0
#pd_tcpd0_pwrdwn_en
#pd_tcpd0 power down enable
#0: disable
#1: enable

#7 RW 0x0
#pd_scu_b_pwrdwn_en
#pd_scu_b power down enable
#0: disable
#1: enable

#6 RW 0x0
#pd_scu_l_pwrdwn_en
#pd_scu_l power down enable
#0: disable
#1: enable

#5 RW 0x0
#pd_a72_b1_pwrdwn_en
#pd_a72_b0 power down enable
#0: disable
#1: enable

#4 RW 0x0
#pd_a72_b0_pwrdwn_en
#pd_a72_b0 power down enable
#0: disable
#1: enable

#3 RW 0x0
#pd_a53_l3_pwrdwn
#pd_a53_l3 power down enable
#0: disable
#1: enable

#2 RW 0x0
#pd_a53_l2_pwrdwn
#pd_a53_l2 power down enable
#0: disable
#1: enable

#1 RW 0x0
#pd_a53_l1_pwrdwn
#pd_a53_l1 power down enable
#0: disable
#1: enable 

#0 RW 0x0
#pd_a53_l0_pwrdwn_en
#pd_a53_l0 power down enable
#0: disable
#1: enable 
#"cpu_a0":"PMU_CPU0APM_CON",
#"cpu_a1":"PMU_CPU1APM_CON",
#"cpu_a2":"PMU_CPU2APM_CON",
#"cpu_a3":"PMU_CPU3APM_CON",
#"cpu_b0":"PMU_CPU0BPM_CON",
#"cpu_b1":"PMU_CPU1BPM_CON",
import _m5
from m5.objects.PyPower import PyPowerState
from m5.objects.PyAmbaPower import PyAmbaPowerState
from m5.objects.PowerState import PowerState
from rk_device import *
UNDEFINED=_m5.enum_PwrState.enum_PwrState.UNDEFINED
ON=_m5.enum_PwrState.enum_PwrState.ON
OFF=_m5.enum_PwrState.enum_PwrState.OFF
FORCE_OFF=_m5.enum_PwrState.enum_PwrState.FORCE_OFF
FORCE_ON=_m5.enum_PwrState.enum_PwrState.FORCE_ON

        
            
class PMU_DM():
    class DM_PowerState(PyAmbaPowerState):
        #cpuResume(self):
        #cpuSuspend(self):
        #cpuReset(self):
    
        def __init__(self,pmu_dm,**kwargs):
            self.possible_states=["ON", "CLK_GATED", "OFF","FORCE_OFF","FORCE_ON"]
            super().__init__(**kwargs)
            self._pmu_dm=pmu_dm
    
        def updateCallback(self):
            self._pmu_dm.update_power_state()
        def setStandByWfi(self):
            self._pmu_dm._in_wfi=True


        
        def clearStandByWfi(self):
            self._pmu_dm._in_wfi=False
            #print(self._pmu_dm, "Left WFI")

        def setWakeRequest(self):
            return self._pmu_dm.setWakeRequest()
            

        def clearWakeRequest(self):
            self._pmu_dm.clearWakeRequest()
            

            
    def __init__(self,pmu:RK_Amba,name,pwrdn_id,bus_id=None,default_on=False,sim_o=None):
        self._pmu=pmu
        self.name=name
        self._pwrdn_id=pwrdn_id
        if bus_id==None:
            self._bus_ids=[]
        else:
            if type(bus_id)!=list:
                bus_id=[bus_id]
            self._bus_ids=bus_id
        self._sim_o=sim_o
        #init power_state
        pstate=self.power_state()
        self._wake_request=False
        self._in_wfi=False
        if default_on:
            self.pwrup()
        else:
            self.pwrdn()
   
    def setWakeRequest(self):
        self.pmu().print(self, "Wakeup by GIC"  
            ,self.power_state().get(),
            f"active:{self.isActive()} sleepy:{self.sleepy()}",
            f"wake:{self._wake_request} asleep:{self.asleep()}",
            f"wfi:{self.inWfi()}"
            ,output=["file"])
        #preventing from falling asleep
        if self.sleepy()or self.asleep():
            self.power_set(ON)
            self.wake()
            self._wake_request=True
            #self.pmu().triggerGdb()
            return True#return True to reset
        else:
            #wake ignored
            return False
    def clearWakeRequest(self):
        self.pmu().print(self,"Wakeup cleared by GIC",output=["file"])
        #self.pmu().triggerGdb()
        self._wake_request=False
    def __str__(self):
        return self.name
    def sleepy(self):
        return not self._wake_request
    def inWfi(self):
            return self._in_wfi
    def power_state(self):
        if self._sim_o!=None:
            if type(self._sim_o.power_state)!=PMU_DM.DM_PowerState:
                self._sim_o.power_state=PMU_DM.DM_PowerState(self)
                print(self._sim_o.power_state,"inited in",self)
            return self._sim_o.power_state
        else:
            return None
    def pmu(self):
        return self._pmu
    def pwrdn_id(self):
        return self._pwrdn_id
    def bus_ids(self):
        return self._bus_ids
    def pwrdn_mask(self):
        if self.pwrdn_id()==None:
            return None
        return (1<<self.pwrdn_id())
    def bus_masks(self):
        if self._bus_ids==None:
            return []
        if type(self._bus_ids) ==list:
            return [(1<<id)for id in self._bus_ids]
        else:
            return [(1<<self._bus_ids)]
    def isActive(self):
        if self.pwrdn_mask()==None:
            return True
        return not((self.pmu().regs["PMU_PWRDN_ST"]&self.pwrdn_mask())>0)
    def asleep(self):
        return not self.isActive() and not self.isPwrdn()
    def isPwrdn(self):
        if self.pwrdn_mask()==None:
            return False
        return (self.pmu().regs["PMU_PWRDN_CON"]&self.pwrdn_mask())>0
    def pwrdn(self):
        self.pmu().print("power down ",self.name,output=["gem5","file"])
        mask=self.pwrdn_mask()
        if mask!=None:
            self.pmu().regs["PMU_PWRDN_CON"]|=mask
        self.sleep()
        self.update_power_state()
    def pwrup(self):
        self.pmu().print("power up ",self.name,output=["gem5","file"])
        #self.pmu().triggerGdb()
        mask=self.pwrdn_mask()
        if mask!=None:
            self.pmu().regs["PMU_PWRDN_CON"]&=~mask
        self.wake()
        self.update_power_state()
    def poweron(self):
        return self.pwrup()
    def poweroff(self):
        return self.pwrdn()
    def bus_wake(self):
            for bus_mask in self.bus_masks():
                self.pmu().regs["PMU_BUS_IDLE_ST"]&=~bus_mask
                self.pmu().regs["PMU_BUS_IDLE_REQ"]&=~bus_mask
                self.pmu().regs["PMU_BUS_IDLE_ACK"]&=~bus_mask
    def bus_req(self,id): #"PMU_BUS_IDLE_REQ"
        if id not in self._bus_ids:
            return
        bus_mask=(1<<id)
        self.pmu().regs["PMU_BUS_IDLE_ACK"]|=bus_mask
        self.pmu().regs["PMU_BUS_IDLE_ST"]|=bus_mask
    def bus_clr_req(self,id):#"PMU_BUS_IDLE_REQ"
        if id not in self._bus_ids:
            return
        bus_mask=(1<<id)
        self.pmu().regs["PMU_BUS_IDLE_ACK"]&=~bus_mask
        self.pmu().regs["PMU_BUS_IDLE_ST"]&=~bus_mask
    def bus_sleep(self):
        for bus_mask in self.bus_masks():
                  self.pmu().regs["PMU_BUS_IDLE_ST"]&=~bus_mask
                  self.pmu().regs["PMU_BUS_IDLE_ACK"]&=~bus_mask
    def cpuWake(self):
        pstate=self.power_state()
        if pstate:
            if pstate._ccObject!=None:
                pstate.cpuReset()
                pstate.cpuResume()
    def cpuSleep(self):
        pstate=self.power_state()
        if pstate:
            if pstate._ccObject!=None:
                pstate.cpuSuspend()
    def wake(self):
        #doesn't update automatically power state
        #CPU command only apply if the state 
        self.cpuWake()
        mask=self.pwrdn_mask()
        if mask!=None:
            self.pmu().regs["PMU_PWRDN_STATUS"]&=~mask
            self.pmu().regs["PMU_PWRDN_ST"]&=~mask
        self.bus_wake()
        
    def sleep(self):
        self.cpuSleep()
        #doesn't update automatically power state
        mask=self.pwrdn_mask()
        if mask!=None:
            self.pmu().regs["PMU_PWRDN_STATUS"]|=mask
            self.pmu().regs["PMU_PWRDN_ST"]|=mask
        self.bus_sleep()
    def power_set(self,val):
        pstate=self.power_state()
        if pstate!=None:
            if pstate._ccObject!=None:
                pstate.set(val)
            else:
                pstate.default_state=val
    def update_power_state(self):
        pstate=self.power_state()
        if pstate!=None:
            if pstate._ccObject!=None:
                pwrState=pstate.get()
                if self.isPwrdn():
                    self.pmu().print(self, "is FORCE_OFF ")
                    pstate.set(FORCE_OFF)
                elif not self.isActive():#We are not forced off but happened to be off
                    if pwrState in [FORCE_ON , ON]:
                        self.pmu().print(self, "awake alone:",pwrState,"wfi:",self.inWfi())
                        self.wake()
                    else:#go back to sleep
                        pstate.set(FORCE_OFF)
                elif self.sleepy():#Domain is about to fell asleep
                    if pwrState==FORCE_ON:
                        pstate.set(ON)
                    elif pwrState !=ON:
                        self.pmu().print(self,"fell asleep :",pwrState,"wfi:",self.inWfi())
                        self.sleep()
                        pstate.set(FORCE_OFF)
                elif pwrState==FORCE_OFF:
                    #We can be in FORCE_OFF only if PWRDNed
                    pstate.set(ON)
                else:
                    pass
                self.pmu().power_state_verify()  
            else:
                #simulation is not launched
                if self.isPwrdn():
                    pstate.default_state="FORCE_OFF"
                else:
                    pstate.default_state="ON"
                    
class PMU_CPU_DM(PMU_DM):
    def __init__(self,pmu,name,id,bus_id=None,default_on=False,cpu_n=0,CPU_PM_REGS="PMU_CPU0APM_CON"):
        self._cpu_n=cpu_n
        self.CPU_PM_REGS=CPU_PM_REGS
        #init power_state
        super().__init__(pmu,name,id,bus_id,default_on,None)
    def power_state(self):
        sim_o=self._pmu.active_cpus(self._cpu_n)
        #sim_o=self._pmu.active_cpus(cpu_n)
        if sim_o!=None:
            if type(sim_o.power_state)!=PMU_DM.DM_PowerState:
                sim_o.power_state=PMU_DM.DM_PowerState(self)
                print(sim_o.power_state,"inited in",self)
            return sim_o.power_state
        else:
            return None
    def sleepy(self):
        #we can fall asleep
        #If the good register is set
        #And if we don't have a pending wake request
        return (
            ((self.pmu().regs[self.CPU_PM_REGS]&0x1)>0) and 
            not self._wake_request
            and self.inWfi())
    
    def force_wake(self):
        self.wake()
        pwrstate=self.power_state()
        if pwrstate!=None:
            #reset
            self.pmu().print(self,"forced awake")
            pwrstate.cpuReset()
            pwrstate.set(ON)
