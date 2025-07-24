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
from ...rk_device import *
import traceback
UNDEFINED=_m5.enum_PwrState.enum_PwrState.UNDEFINED
ON=_m5.enum_PwrState.enum_PwrState.ON
OFF=_m5.enum_PwrState.enum_PwrState.OFF
FORCE_OFF=_m5.enum_PwrState.enum_PwrState.FORCE_OFF
#FORCE_ON=_m5.enum_PwrState.enum_PwrState.FORCE_ON
CLK_GATED=_m5.enum_PwrState.enum_PwrState.CLK_GATED
        
            
class PMU_DM():
    class DM_PowerState(PyAmbaPowerState):
        #FROM PYPowerState
        #def pySet()
        #def set(self,pwrState):
        #def updateCallback()
        #def get()
        def set(self,pwrState):
            self.pySet(pwrState)
            for p in self._proxy:
                p.pySet(pwrState)

        def __init__(self,pmu_dm,**kwargs):
            self.possible_states=["ON", "CLK_GATED", "OFF","FORCE_OFF"]
            super().__init__(**kwargs)
            self._proxy=[]
            self._pmu_dm=pmu_dm
        def register_proxy(self,p):
            self._proxy.append(p)
        def updateCallback(self):
            self._pmu_dm.update_power_state()
            #for p in self._proxy:
            #    p.pySet(self.get())
        def setStandByWfi(self):
            self._pmu_dm.enter_wfi()
        def clearStandByWfi(self):
            self._pmu_dm.leave_wfi()
        def setWakeRequest(self):
            return self._pmu_dm.setWakeRequest()
        def clearWakeRequest(self):
            self._pmu_dm.clearWakeRequest()
    class DM_ProxyPowerState(PyAmbaPowerState):
        def __init__(self,main_dmps,**kwargs):
            self.possible_states=main_dmps.possible_states
            super().__init__(**kwargs)
            self._main_dmps=main_dmps
            self._main_dmps.register_proxy(self)
            print(self,"initied tracking", main_dmps)
        def set(self,v):
            self._main_dmps.set(v)
            #self._main_dmps._pmu_dm.print(f"Not doing anything for {self}.set")
            #self._main_dmps._pmu_dm.print(traceback.format_stack(None,3))
            return None
        def updateCallback(self):
            #CC object exist if this is called
            self._main_dmps.updateCallback()
            #pstate=self._main_dmps.get()
            #self.pySet(pstate)
        def get(self):
            #self._main_dmps._pmu_dm.print("getting for a ProxyPower State is bad")
            return super().get()
        def setStandByWfi(self):
            self._main_dmps.setStandByWfi()
        def clearStandByWfi(self):
            self._main_dmps.clearStandByWfi()
        def setWakeRequest(self):
            return self._main_dmps.setWakeRequest()
        def clearWakeRequest(self):
            self._main_dmps.clearWakeRequest()

    def print(self,*args, **kwargs):
        return self.pmu().print(*args, **kwargs)
            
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
        #self._wake_request=False
        #self._in_wfi=False
        self._default_on=default_on
        if self._default_on==None:
            #restoring from PWRDN_CON
            if self.isPwrdn():
                self.pwrdn()
            else:
                self.pwrup()
        else:
            if self._default_on:
                self.pwrup()
            else:
                self.pwrdn()
    def startup(self):
        #update according to restored register
        pstate=self.power_state()
        #restoring from PWRDN_CON
        if self.isPwrdn():
            self.pwrdn()
        else:
            self.pwrup()
    #ASLEEP
    def set_asleep(self):
        mask=self.pwrdn_mask()
        if mask:
            self.pmu().regs["PMU_ASLEEP"]|=mask
    def reset_asleep(self):
        mask=self.pwrdn_mask()
        if mask:
            self.pmu().regs["PMU_ASLEEP"]&=~mask
    def asleep(self):
        mask=self.pwrdn_mask()
        if mask==None:
            return False
        return (self.pmu().regs["PMU_ASLEEP"]&mask)>0
    #WAKE REQUEST
    def wake_request(self):
        return (self.pmu().regs["PMU_WAKE_REQ"]&self.pwrdn_mask())>0
    def set_wake_request(self):
        self.pmu().regs["PMU_WAKE_REQ"]|=self.pwrdn_mask()
    def clear_wake_request(self):
         self.pmu().regs["PMU_WAKE_REQ"]&=~self.pwrdn_mask()
    #IN WFI
    def set_in_wfi(self):
        self.pmu().regs["PMU_IN_WFI"]|=self.pwrdn_mask()
    def clear_in_wfi(self):
        self.pmu().regs["PMU_IN_WFI"]&=~self.pwrdn_mask() 
    def in_wfi(self):
        return (self.pmu().regs["PMU_IN_WFI"]&self.pwrdn_mask())>0
    
    def simObject(self):
        return self._sim_o

    def __str__(self):
        return self.name
    def sleepy(self):
        return not self.wake_request()
    def inWfi(self):
            return self.in_wfi()
    def power_state(self,hasCCObject=False):
        #hasCCObject only return if it possible to call CxxMethod
        sim_o=self.simObject()
        if sim_o!=None:
            t=type(sim_o.power_state)
            if t not in [PMU_DM.DM_PowerState,PMU_DM.DM_ProxyPowerState]:
                sim_o.power_state=PMU_DM.DM_PowerState(self)
                print(sim_o.power_state,"inited in",self)
            if sim_o.power_state._ccObject or not hasCCObject:
                return sim_o.power_state
            else:
                return None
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

    def isPwrdn(self):
        if self.pwrdn_mask()==None:
            return False
        return (self.pmu().regs["PMU_PWRDN_CON"]&self.pwrdn_mask())>0
    def pwrdn(self):
        self.print("power down ",self.name,output=["gem5","file"])
        mask=self.pwrdn_mask()
        if mask!=None:
            self.pmu().regs["PMU_PWRDN_CON"]|=mask
            #self.pmu().regs["PMU_PWRDN_STATUS"]|=mask
            self.pmu().regs["PMU_PWRDN_ST"]|=mask
        self.sleep()
        self.update_power_state()
    def pwrup(self):
        self.print("power up ",self.name,output=["gem5","file"])
        #self.pmu().triggerGdb()
        mask=self.pwrdn_mask()
        if mask!=None:
            self.pmu().regs["PMU_PWRDN_CON"]&=~mask
            #self.pmu().regs["PMU_PWRDN_STATUS"]&=~mask
            self.pmu().regs["PMU_PWRDN_ST"]&=~mask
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

    def wake(self):
        #doesn't update automatically power state
        self.bus_wake()
        self.reset_asleep()
    def sleep(self):
        #doesn't update automatically power state
        self.bus_sleep()
        self.set_asleep()
    def power_set(self,val):
        pstate=self.power_state(True)
        if pstate!=None:
            self.print(self,"power set:",val,output=["file"])
            pstate.set(val)
            return
        #Simulation hasn't start ?
        pstate=self.power_state(False)
        if pstate!=None:
            self.print(self,"power pre-set:",val,output=["file"])
            pstate.default_state=val
            return
        raise Exception("power set failed")
    def update_power_state(self):
        pstate=self.power_state(True)
        if pstate!=None:
            pwrState=pstate.get()
            if self.isPwrdn():
                self.print(self, "is FORCE_OFF ")
                pstate.set(FORCE_OFF)
            elif pwrState==FORCE_OFF:
                pstate.set(OFF)
        pstate=self.power_state(False)
        if pstate!=None:
            #simulation is not launched
            if self.isPwrdn():
                pstate.default_state="FORCE_OFF"
            else:
                pstate.default_state="ON"
                    
