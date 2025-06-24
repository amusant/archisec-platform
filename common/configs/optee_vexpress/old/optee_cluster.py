import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import argparse
import sys
m5.util.addToPath('../..')

from common import SysPaths
from common import MemConfig
from common import ObjectList
from common.cores.arm import HPI
from m5.util.fdthelper import *
import m5.debug
import workloads
from common.Caches import *
from common import ObjectList
from optee_misc import *
from contextlib import redirect_stderr
import optee_cpu
have_kvm = "ArmV8KvmCPU" in ObjectList.cpu_list.get_names()
have_fastmodel = "FastModelCortexA76" in ObjectList.cpu_list.get_names()
class CpuCluster(SubSystem):
    def __init__(self, system,  num_cpus, cpu_clock, cpu_voltage,
                 cpu_config:optee_cpu.Vexpress_cpu_config):
        super(CpuCluster, self).__init__()
        self._cpu_type = cpu_config.slow_cpu_type
        self._fast_cpu_type=cpu_config.fast_cpu_type
        self._l1i_type = cpu_config.l1i_type
        self._l1d_type = cpu_config.l1d_type
        self._wcacheI_type = cpu_config.tlbi_type
        self._wcacheD_type = cpu_config.tlbd_type
        self._l2_type = cpu_config.l2_type
        self._system= system
        self._fast_mode=False
        
        assert num_cpus > 0
        
        self.voltage_domain = VoltageDomain(voltage=cpu_voltage)
        self.clk_domain = SrcClockDomain(clock=cpu_clock,
                                         voltage_domain=self.voltage_domain)
        self._slow_cpus = [ self._cpu_type(cpu_id=system.numCpus() + idx,
                                     clk_domain=self.clk_domain)
                      for idx in range(num_cpus) ]
        self._fast_cpus = [ self._fast_cpu_type(cpu_id=system.numCpus() + idx,
                                     clk_domain=self.clk_domain,switched_out=True)
                      for idx in range(num_cpus) ]
        self.cpus=self._slow_cpus+self._fast_cpus
        self._cpus_set=[]
        
        
        for cpu in self.active_cpus():
            cpu.eventq_index=0#cpu.cpu_id
            cpu.createThreads()
            cpu.createInterruptController()
            cpu.socket_id = system.numCpuClusters()
        for idx in range(num_cpus):
            cpu=self.switchedOut_cpus()[idx]
            ocpu=self.active_cpus()[idx]
            cpu.eventq_index=0#cpu.cpu_id
            cpu.createThreads()
            cpu.interrupts=ocpu.interrupts
            cpu.socket_id = system.numCpuClusters()
        
        #registering system bus
        self._system_bus=system.membus
        system.addCpuCluster(self, num_cpus)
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
            iwc = None if self._wcacheI_type is None else self._wcacheI_type()
            dwc = None if self._wcacheD_type is None else self._wcacheD_type()
            cpus[idx].addPrivateSplitL1Caches(l1i, l1d)
            #self._fast_cpus[idx].addPrivateSplitL1Caches(l1i, l1d)
            #cpu.addPrivateSplitL1Caches(None,None,None,None)
        
    def addL2(self, clk_domain):
        if self._l2_type is None:
            return
        self.toL2Bus = L2XBar(width=64, clk_domain=clk_domain)
        self.l2 = self._l2_type()
        #self.l2.tag_state_file="tag_state_file"
        cpus=self.active_cpus()
        for idx in range(len(cpus)):
            cpus[idx].connectCachedPorts(self.toL2Bus.cpu_side_ports)
            #self._fast_cpus[idx].connectCachedPorts(self.toL2Bus.cpu_side_ports)
        oth_cpus=self.switchedOut_cpus()
        #for idx in range(len(oth_cpus)):
            #oth_cpus[idx].mmu.connectWalkerPorts(self.toL2Bus.cpu_side_ports,self.toL2Bus.cpu_side_ports)
        self.toL2Bus.mem_side_ports = self.l2.cpu_side
        self.l2.tags=TagTracker(tags=self.l2.tags)

    def addPMUs(self, ints, events=[]):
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
        if ints!=None:
        
            assert len(ints) == len(cpus)
            for idx, pint in zip(range(len(self._slow_cpus)), ints):
                slow_cpu=self._slow_cpus[idx]
                fast_cpu=self._fast_cpus[idx]
                int_cls = ArmPPI if pint < 32 else ArmSPI
                for cpu in [slow_cpu]:
                    for isa_id in range(len(cpu.isa)):
                        isa=cpu.isa[isa_id]
                        isa.pmu = ArmPMU(interrupt=int_cls(num=pint))
                        isa.pmu.eventq_index=0
                        isa.pmu.addArchEvents(cpu=cpu,
                                              itb=cpu.mmu.itb, dtb=cpu.mmu.dtb,
                                              icache=getattr(cpu, 'icache', None),
                                              dcache=getattr(cpu, 'dcache', None),
                                              l2cache=getattr(self, 'l2', None))
                        for ev in events:
                            isa.pmu.addEvent(ev)
                        fast_cpu.isa[isa_id].pmu=isa.pmu

        else:
            for idx in range(len(cpus)):
                slow_cpu=self._slow_cpus[idx]
                fast_cpu=self._fast_cpus[idx]
                for cpu in [slow_cpu]:
                    for isa_id in range(len(cpu.isa)):
                        isa=cpu.isa[isa_id]
                        isa.pmu = ArmPMU(interrupt=NULL)
                        isa.pmu.eventq_index=0
                        isa.pmu.addArchEvents(cpu=cpu,
                                              itb=cpu.mmu.itb, dtb=cpu.mmu.dtb,
                                              icache=getattr(cpu, 'icache', None),
                                              dcache=getattr(cpu, 'dcache', None),
                                              l2cache=getattr(self, 'l2', None))
                        fast_cpu.isa[isa_id].pmu=isa.pmu
    def connectMemSide(self, bus):
        try:
                self.l2.mem_side = bus.cpu_side_ports
        except AttributeError:
            cpus=self.active_cpus()
            for idx in range(len(cpus)):
                cpus[idx].connectCachedPorts(bus.cpu_side_ports)
                