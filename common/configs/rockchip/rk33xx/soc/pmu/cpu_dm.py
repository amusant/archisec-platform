from .pmu_dm import *
class PMU_CPU_DM(PMU_DM):
    def __init__(self,pmu,name,id,bus_id=None,default_on=False,cpu_n=0,CPU_PM_REGS="PMU_CPU0APM_CON"):
        self._cpu_n=cpu_n
        self.CPU_PM_REGS=CPU_PM_REGS
        self._in_startup=False
        #init power_state
        super().__init__(pmu,name,id,bus_id,default_on,None)
        #initing switched out cpus
        cpu_2=self.proxySimObject()
        if cpu_2:
            cpu_2.power_state=PMU_DM.DM_ProxyPowerState(self.power_state())
            print("created proxy for",cpu_2)
    def startup(self):
        #if not self.isPwrdn() and not self.asleep():
        #    self.resume_cpu()
        #else:
        #    self.suspend_cpu()
        self._in_startup=True
        self.print(self,f"is pwrdn:{self.isPwrdn()}", 
            f"asleep:{self.asleep()} inwfi:{self.inWfi()}",
            f"power:{self.power_state(True).get()}",output=["gem5","file"])
        #super(PMU_CPU_DM,self).startup()
        self._in_startup=False
        
    def simObject(self):
        return self._pmu.active_cpus(self._cpu_n)
    def proxySimObject(self):
        return self._pmu.switchedOut_cpus(self._cpu_n)
    def reset_cpu(self):
        if self._in_startup:
            return
        self.simObject().isa[0].reset()
    def resume_cpu(self):
        if self._in_startup:
            return
        self.simObject().resume(0)
    def suspend_cpu(self):
        if self._in_startup:
            return
        self.simObject().suspend(0)
    def sleepy(self):
        #we can fall asleep
        #If the good register is set
        return (((self.pmu().regs[self.CPU_PM_REGS]&0x1)>0))
    def sleep(self):
        super(PMU_CPU_DM,self).sleep()
        pstate=self.power_state(True)
        
        if pstate:
            pwrstate=pstate.get()
            self.print(self,"fell asleep :",pwrstate,"wfi:",self.inWfi(),output=["gem5","file"])
            self.suspend_cpu()
            pstate.set(FORCE_OFF)
    def trySleep(self):
        #Trying to fall asleep
        if self.pendingWakeRequest():
            #we can't fall asleep like that
            self.print(self,"trying to sleep with wake pending",output=["gem5","file"])
            #self.force_wake()
            #return
        #we can sleep
        #Don't sleep multiple time if the CPU spams entering in WFI
        if not self.asleep():
            self.sleep()
    def wake(self,no_reset=False):
        super(PMU_CPU_DM,self).wake()
        pstate=self.power_state(True)
        if pstate:
            pwrstate=pstate.get()
            self.print(self,"woke up :",pwrstate,"wfi:",self.inWfi(),output=["gem5","file"])
            if not no_reset:
                self.print(self,"manually reset",output=["gem5","file"])
                #self.pmu().triggerGdb()
                self.reset_cpu()
                self.resume_cpu()
            else:
                #self.resume_cpu()#In certain case the cpu mightbe asleep
                self.leave_wfi()
        else:
            self.print(self, "wake up without PowerState")
    def force_wake(self):
        pwrstate=self.power_state(True)
        if pwrstate!=None:
                #reset
                self.print(self,"is forced awake",output=["gem5","file"])
                pwrstate.set(ON)
        self.wake()
                
    def enter_wfi(self):
        #self.print(self, "Enter WFI",
        #    f"sleepy:{self.sleepy()}",
        #    f"wake:{self.pendingWakeRequest()} asleep:{self.asleep()}",
        #    output=["file"])
        self.set_in_wfi()
        if self.sleepy():
            self.trySleep()
        
    
    def leave_wfi(self):
        #self.print(self, "Leave WFI",output=["file"])
        self.clear_in_wfi()
        
        

    def setWakeRequest(self):
        self.print(self, "Wakeup by GIC"  
            ,self.power_state().get(),
            f"sleepy:{self.sleepy()}",
            f"wake:{self.pendingWakeRequest()} asleep:{self.asleep()}",
            f"wfi:{self.inWfi()}"
            ,output=["file"])
        if self.isPwrdn():
            #We ignore Wake request if we are powered down
            return False
        self.set_wake_request()
        #(self.sleepy()and self.inWfi()) or
        if self.asleep() :
            self.clear_in_wfi()
            self.power_set(ON)
            self.wake(True)#No reset
            #self.pmu().triggerGdb()
            self.print("Reseting with GIC",self,output=["file"])
            return True#return True to reset
        else:
            #wake ignored
            return False
    def pendingWakeRequest(self):
        return self.wake_request()
    def clearWakeRequest(self):
        self.print(self,"Wakeup cleared by GIC",output=["file"])
        #self.pmu().triggerGdb()
        self.clear_wake_request()
        
    def update_power_state(self):
        pstate=self.power_state(True)
        if pstate!=None:
            pwrState=pstate.get()
            if self.isPwrdn():
                self.pmu().print(self, "is FORCE_OFF ",output=["file"])
                self.suspend_cpu()
                pstate.set(FORCE_OFF)
            elif self.asleep():
                #Waking un on our own is not possible
                pstate.set(FORCE_OFF)
                self.suspend_cpu()
            elif pwrState==FORCE_OFF:
                self.print(self, "is forced back on",output=["gem5","file"])
                #We can be in FORCE_OFF only if PWRDNed (or asleep)
                pstate.set(ON)
                self.resume_cpu()
                
            else:
                pass
            #self.pmu().power_state_verify()  
            return
        else:
            #If simulation has not started we can use the default behavior
            return super().update_power_state()