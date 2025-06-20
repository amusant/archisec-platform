import os
import m5
from m5.objects import *
from m5.options import *
import argparse
import sys
import math
m5.util.addToPath('../..')

from common import ObjectList
from m5.util.fdthelper import *
import m5.debug

from common.Caches import *
from common import ObjectList
import rockchip.rk33xx.rk3399.soc as rk3399_soc
from abstract.soc_configs import SoCCluster_Config

class CpuCluster(SubSystem):
    def __init__(self, system, cluster_config:SoCCluster_Config):
        super(CpuCluster, self).__init__()
        self._system= system
        self._fast_mode=False
        num_cpus=cluster_config.cpu_count
        self._cluster_config=cluster_config
        self._cpu_type=cluster_config.slow_cpu_type
        self._fast_cpu_type=cluster_config.fast_cpu_type
        self._mmu_type=cluster_config.mmu_type


        self.voltage_domain = VoltageDomain(voltage=cluster_config.cpu_voltage)
        self.clk_domain = SrcClockDomain(clock=cluster_config.cpu_clock,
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
    #connecting TLB and arch MMUs
    def connectTLB(self,system_bus):
        #adding walker cache
        tlbd_cache_type=self._cluster_config.tlbd_cache_type
        tlbi_cache_type=self._cluster_config.tlbi_cache_type
        cpus=self.active_cpus()
        for idx in range(len(cpus)):
            tlbi_cache = None if tlbi_cache_type is None else tlbi_cache_type()
            tlbd_cache  = None if tlbd_cache_type is None else tlbd_cache_type()
            if tlbd_cache is not None and tlbi_cache is not None:
                cpu.itb_walker_cache = tlbi_cache
                cpu.dtb_walker_cache = tlbd_cache
                cpu.mmu.connectWalkerPorts(tlbi_cache.cpu_side, tlbd_cache.cpu_side)
                self._tlb_port=["itb_walker_cache.mem_side",
                                "dtb_walker_cache.mem_side"]
            else:
                self._tlb_port=cpus[idx].mmu.walkerPorts()
        cpus=self.active_cpus()
        for idx in range(len(cpus)):
            for port in self._tlb_port:
                cpu=cpus[idx]
                bus= system_bus if not hasattr(self,"l2") else self.toL2Bus
                print(str(cpu), "conecting TLB ->", str(bus))
                exec(f"cpu.{port}=bus.cpu_side_ports")#connecting
    def addL1(self):
        cpus=self.active_cpus()
        l1d_type=self._cluster_config.l1d_type
        l1i_type=self._cluster_config.l1i_type
        for idx in range(len(cpus)):
            l1i = None if l1i_type is None else l1i_type()
            l1d = None if l1d_type is None else l1d_type()
            #tlbi_cache = None if tlbi_cache_type is None else tlbi_cache_type()
            #tlbd_cache  = None if tlbd_cache_type is None else tlbd_cache_type()
            #if(l1i!=None and l1d!=None):
            if l1i is not None and l1d is not None:
                cpus[idx].addPrivateSplitL1Caches(l1i, l1d)
                cpus[idx]._cached_ports=["icache.mem_side", "dcache.mem_side"]
            else:
                cpus[idx]._cached_ports=["icache_port", "dcache_port"]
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
            cpus[idx]._peer_l2=self.l2
        oth_cpus=self.switchedOut_cpus()
        self.toL2Bus.mem_side_ports = self.l2.cpu_side
    def _add_tag_tracker(self,cache):
        if type(cache.tags)!=TagTracker:
                cache.tags=TagTracker(tags=cache.tags)
    def add_cache_tracker(self,):
        if hasattr(self,"l2"):
            self._add_tag_tracker(self.l2)
        cpus=self.active_cpus()
        for idx in range(len(cpus)):
            cpu=cpus[idx]
            if hasattr(cpu,"icache"):
                self._add_tag_tracker(cpu.icache)
            if hasattr(cpu,"dcache"):
                self._add_tag_tracker(cpu.dcache)
            if hasattr(cpu,"itb_walker_cache"):
                self._add_tag_tracker(cpu.itb_walker_cache)
            if hasattr(cpu,"dtb_walker_cache"):
                self._add_tag_tracker(cpu.dtb_walker_cache)
    def ccsidr(self,cache):
        ccsidr=0x0
        #CCSIDR
        #NumSets, bits [27:13]
        #   (Number of sets in cache) - 1,  
        #   therefore a value of 0 indicates 1 set in the cache.
        #   The number of sets does not have to be a power of 2.
        ccsidr|=((int(cache.size)//int(cache.assoc)//64)-1)<<13
        #Associativity, bits [12:3]
        #   (Associativity of cache) - 1, 
        #   therefore a value of 0 indicates an associativity of 1. 
        #   The associativity does not have to be a power of 2.
        ccsidr|=(int(cache.assoc-1))<<3
        #LineSize, bits [2:0]
        #   (Log2(Number of bytes in cache line)) - 4. For example:
        #   
        #   For a line length of 16 bytes: Log2(16) = 4, LineSize entry = 0. This is the minimum line length.
        #   For a line length of 32 bytes: Log2(32) = 5, LineSize entry = 1.
        #64 byte line
        ccsidr|=(int(math.log2(64))-4)<<(0)
    def clidr(self,cpu):
        clidr=0x0
        #Ctype<n>, bits [3(n-1)+2:3(n-1)], for n = 7 to 1
        #0b000 : no cache
        #0b001 : instruction
        #0b010 : data
        #0b011: separate instruction and data
        #0b100: Unified cache.
        dcache=hasattr(cpu,"dcache")
        icache=hasattr(cpu,"icache")
        if dcache:
            clidr|=(0b010)<<(0*3)
        if icache:
            clidr|=(0b001)<<(0*3)
        if hasattr(self,"l2"):
            clidr|=(0b100)<<(1*3)
        #ICB, bits [32:30]
        #0b000 -> 0b111 (number of the Inner cache boundary)
        clidr|=(0)<<30
        #LoC, bits [26:24]
        clidr|=(2)<<24
        #LoUIS, bits [23:21]
        #Level of Unification Inner Shareable for the cache hierarchy.
        clidr|=(1)<<21#LoUIS field of 0b001 to match current ARM implementations
        #LoUU, bits [29:27]
        #Level of Unification Uniprocessor for the cache hierarchy.
        clidr|=(1)<<27
        return clidr
    def ccsidr_map(self,cpu):
        #CSSELR_EL1, Cache Size Selection Register
        #Level, bits [3:1]
        #InD, bit [0]
        #   0b0 Data or unified cache
        #   0b1 Instruction
        
        ccsidr_map={}
        if hasattr(cpu,"dcache"):
            ccsidr_map[0]=cpu.dcache.ccsidr()
        if hasattr(cpu,"icache"):
            ccsidr_map[1]=cpu.icache.ccsidr()
        if hasattr(self,"l2"):
            ccsidr_map[2]=self.l2.ccsidr()
        return ccsidr_map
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
    def init_isa_config(self,):
            for cpu in self.active_cpus():
                
                for i in range(len(cpu.isa)):
                    isa=cpu.isa[i]
                    #cpu is the main CPU (secondary is provided
                    # as an atttribute "_peer_cpu")
                    if hasattr(cpu,"midr"):
                        isa.midr=cpu.midr()
                    isa.clidr=self.clidr(cpu)
                    isa.ccsidr=self.ccsidr_map(cpu)
                
                    isa.dcaches=[]
                    if hasattr(cpu,"icache"):
                        print(cpu,"icache:",type(cpu.icache))
                        isa.icache=cpu.icache
                    else:
                        isa.icache=m5.objects.NULL
                    if hasattr(cpu,"dcache"):
                        print(cpu,"dcache:",type(cpu.dcache))
                        isa.dcaches.append(cpu.dcache)
                    else:
                        isa.dcaches.append(m5.objects.NULL)
                    if hasattr(self,"l2"):
                        print(cpu,"L2 cache:",type(self.l2))
                        isa.dcaches.append(self.l2)
                    else:
                        cpu.isa.dcaches.append(cpu.dcache)
                    #setting peer cpu ISA
                    if hasattr(cpu,"_peer_cpu"):
                        cpu._peer_cpu.isa[i].midr=cpu.isa[i].midr
                        cpu._peer_cpu.isa[i].clidr=cpu.isa[i].clidr
                        cpu._peer_cpu.isa[i].ccsidr=cpu.isa[i].ccsidr
                        cpu._peer_cpu.isa[i].icache=cpu.isa[i].icache
                        cpu._peer_cpu.isa[i].dcaches=cpu.isa[i].dcaches

    def init_autolock(self):
        l2=self.l2
        if not self._cluster_config.autolock_enabled:
            return
        if l2.has_autolock():
            print("AUTOLOCK INITED for",str(self))
            l2.autolock_policy()
            l2.autolock_tags()
            for cpu in self.cpus:
                if hasattr(cpu,"dcache"):
                    cpu.dcache.autolock_policy(l2)
                    cpu.dcache.autolock_tags()
                if hasattr(cpu,"icache"):
                    cpu.icache.autolock_policy(l2)
                    cpu.icache.autolock_tags()
    #def memInvalidate(self):
    #    for obj in self.descendants():
    #        if obj!= self:
    #            obj.memInvalidate()
    #    
    #def memWriteback(self):
    #    for obj in self.descendants():
    #        if obj!= self:
    #            obj.memWriteback()
