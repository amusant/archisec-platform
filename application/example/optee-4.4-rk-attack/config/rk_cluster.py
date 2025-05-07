import os
import m5
from m5.objects import *
from m5.options import *
import argparse
import sys
m5.util.addToPath('../..')

from common import ObjectList
from m5.util.fdthelper import *
import m5.debug

from common.Caches import *
from common import ObjectList
import rockchip.rk33xx.rk3399.soc as rk3399_soc

class CpuCluster(SubSystem):
    def __init__(self, system, num_cpus,cpu_voltage,cpu_clock):
        super(CpuCluster, self).__init__()
        self._system= system
        self._fast_mode=False
        assert num_cpus > 0
        
        self.voltage_domain = VoltageDomain(voltage=cpu_voltage)
        self.clk_domain = SrcClockDomain(clock=cpu_clock,
                                         voltage_domain=self.voltage_domain)
        self._slow_cpus = [ self._cpu_type(cpu_id= idx,
                                     clk_domain=self.clk_domain)
                      for idx in range(num_cpus) ]
        self._fast_cpus = [ self._fast_cpu_type(cpu_id= idx,
                                     clk_domain=self.clk_domain,switched_out=True)
                      for idx in range(num_cpus) ]
        self.cpus=self._slow_cpus+self._fast_cpus
        self._cpus_set=[]
        
        
        for cpu in self.active_cpus():
            cpu.eventq_index=0#cpu.cpu_id
            cpu.createThreads()
            cpu.createInterruptController()
            cpu.socket_id = system.numCpuClusters()
            cpu._cluster=self
            cpu.mmu=self._mmu_type()
            
        #switched out CPU init
        for idx in range(num_cpus):
            cpu=self.switchedOut_cpus()[idx]
            ocpu=self.active_cpus()[idx]
            cpu.eventq_index=0#cpu.cpu_id
            cpu.createThreads()
            cpu.interrupts=ocpu.interrupts
            cpu.socket_id = system.numCpuClusters()
            #cpu.power_state=ocpu.power_state
            cpu._cluster=self
            cpu.mmu=self._mmu_type()
            cpu._peer_cpu=ocpu
            ocpu._peer_cpu=cpu
        
        #registering system bus
        #self._system_bus=system.membus
        system.addCpuCluster(self, num_cpus)
    def slow_cpus(self):
        return self._slow_cpus
    def fast_cpus(self):
        return self._fast_cpus
    def requireCaches(self):
        return self._cpu_type.require_caches()
    def memoryMode(self):
        return self._cpu_type.memory_mode()
    def active_cpus(self):
        if self._fast_mode:
            return self._fast_cpus
        else:
            return self._slow_cpus
    def cpu_count(self):
        return len(self.active_cpus()) 
        
    def switchedOut_cpus(self):
        if self._fast_mode:
            return self._slow_cpus
        else:
            return self._fast_cpus
        
    def switch_cpus(self):
        old_cpus = self.active_cpus()
        new_cpus=self.switchedOut_cpus()
        cpu_set=[(old_cpus[idx],new_cpus[idx]) for idx in range(len(old_cpus))]
        for ncpu in new_cpus:
            if hasattr(ncpu.isa[0].pmu, "addArchEvents"):
                ncpu.isa[0].pmu.addArchEvents(cpu=ncpu,
                                          itb=ncpu.mmu.itb, 
                                          dtb=ncpu.mmu.dtb)
        m5.switchCpus(self._system,cpu_set)
        self._fast_mode=not self._fast_mode
        
        print("switching to","fast" if self._fast_mode else "slow","mode")
        print("new cpu type:",self._fast_cpu_type if self._fast_mode else self._cpu_type)
        
    def fast(self):
        if not self._fast_mode:
            self.switch_cpus()
    def slow(self):
        if self._fast_mode:
            self.switch_cpus()

    def addL1(self):
        cpus=self.active_cpus()
        for idx in range(len(cpus)):
            l1i = None if self._l1i_type is None else self._l1i_type()
            l1d = None if self._l1d_type is None else self._l1d_type()
            #if(l1i!=None and l1d!=None):
            cpus[idx].addPrivateSplitL1Caches(l1i, l1d)
    
    def addL2(self, clk_domain):
        if self._l2_type is None:
            return
        self.toL2Bus = self._l2_type._L2XBar_type(clk_domain=clk_domain)
        print(str(self),"l2",hasattr(self,"l2"))
        self.l2 = self._l2_type()
        cpus=self.active_cpus()
        for idx in range(len(cpus)):
            print(cpus[idx],cpus[idx]._cached_ports,"->",str(self.l2))
            cpus[idx].connectCachedPorts(self.toL2Bus.cpu_side_ports)
        oth_cpus=self.switchedOut_cpus()
        self.toL2Bus.mem_side_ports = self.l2.cpu_side

    def addPMUs(self, ints, events=[],int_type="IRQ_TYPE_LEVEL_LOW"):
        """
        Instantiates 1 ArmPMU per PE. The method is accepting a list of
        interrupt numbers (ints) used by the PMU and a list of events to
        register in it.

        :param ints: List of interrupt numbers. The code will iterate over
            the cpu list in order and will assign to every cpu in the cluster
            a PMU with the matching interrupt.
        :type ints: List[int]
        :param events: Additional events to be measured by the PMUs
        :type events: List[Union[ProbeEvent, SoftwareIncrement]]
        """
        cpus=self.active_cpus()

        if len(ints)==1:
            ints=ints*len(cpus)
        for idx, pint in zip(range(len(self._slow_cpus)), ints):
            slow_cpu=self._slow_cpus[idx]
            fast_cpu=self._fast_cpus[idx]
            int_cls = ArmPPI if pint < 32 else ArmSPI
            for cpu in [slow_cpu]:
                for isa_id in range(len(cpu.isa)):
                    isa=cpu.isa[isa_id]
                    isa.pmu = self._armpmu_class(interrupt=int_cls(num=pint,int_type=int_type))
                    isa.pmu.eventq_index=0
                    isa.pmu.addArchEvents(cpu=cpu,
                                          itb=cpu.mmu.itb, dtb=cpu.mmu.dtb,
                                          icache=getattr(cpu, 'icache', None),
                                          dcache=getattr(cpu, 'dcache', None),
                                          l2cache=getattr(self, 'l2', None))
                    for ev in events:
                        isa.pmu.addEvent(ev)
                    fast_cpu.isa[isa_id].pmu=isa.pmu
    def connectMemSide(self, bus):
        cpus=self.active_cpus()
        if not hasattr(self,"l2"):
            for idx in range(len(cpus)):
                print("connect",cpus[idx],"->",bus)
                cpus[idx].connectCachedPorts(bus.cpu_side_ports)
        else:
            print("connect",self.l2,"->",bus)
            self.l2.mem_side=bus.cpu_side_ports
    #connecting TLB and arch MMUs
    def connectTLB(self,system_bus):
        if not hasattr(self,"l2"):
            return
        cpus=self.active_cpus()
        for idx in range(len(cpus)):
            for port in cpus[idx].ArchMMU.walkerPorts():
                cpu=cpus[idx]
                bus= system_bus if not hasattr(self,"l2") else self.toL2Bus
                print(str(cpu), "conecting TLB ->", str(bus))
                exec(f"cpu.{port}=bus.cpu_side_ports")#connecting
    #def memInvalidate(self):
    #    for obj in self.descendants():
    #        if obj!= self:
    #            obj.memInvalidate()
    #    
    #def memWriteback(self):
    #    for obj in self.descendants():
    #        if obj!= self:
    #            obj.memWriteback()

class A72Cluster(CpuCluster):
    def __init__(self,system,cpuclass:rk3399_soc.RK3399_SocClass):
        self._cpu_type = cpuclass.A72_slowCPU_type
        self._fast_cpu_type=cpuclass.fastCPU_type
        self._l1i_type = cpuclass.A72_icache_type
        self._mmu_type=cpuclass.A72_MMU
        self._l1d_type = cpuclass.A72_dcache_type
        self._l2_type = cpuclass.A72_l2cache_type
        self._armpmu_class=cpuclass.A72_PMU_type
        super().__init__(system, cpuclass.A72_cpu_count, 
                         cpuclass.A72_cpu_voltage, cpuclass.A72_cpu_clock)

class A53Cluster(CpuCluster):
    def __init__(self,system,cpuclass:rk3399_soc.RK3399_SocClass):
        self._cpu_type = cpuclass.A53_slowCPU_type
        self._fast_cpu_type=cpuclass.fastCPU_type
        self._mmu_type=cpuclass.A53_MMU
        self._l1i_type = cpuclass.A53_icache_type
        self._l1d_type = cpuclass.A53_dcache_type
        self._l2_type = cpuclass.A53_l2cache_type
        self._armpmu_class=cpuclass.A53_PMU_type
        super().__init__(system, cpuclass.A53_cpu_count, 
                         cpuclass.A53_cpu_voltage, cpuclass.A53_cpu_clock)
