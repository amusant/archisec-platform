import m5
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
from m5.params import NULL
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big
class RK3399_CPUHelper():
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        self._cached_ports=["icache_port", "dcache_port"]
        if ic is not None:
            self.icache = ic
            self.icache_port = ic.cpu_side
            self._cached_ports.remove("icache_port")
            self._cached_ports.append("icache.mem_side")
        if dc is not None:  
            self.dcache = dc
            self.dcache_port = dc.cpu_side
            self._cached_ports.remove("dcache_port")
            self._cached_ports.append("dcache.mem_side")
        #if iwc and dwc:
        #    self.itb_walker_cache = iwc
        #    self.dtb_walker_cache = dwc
        #    self.mmu.connectWalkerPorts(iwc.cpu_side, dwc.cpu_side)
        #    self._cached_ports += [
        #        "itb_walker_cache.mem_side",
        #        "dtb_walker_cache.mem_side",
        #    ]
        #else:
        #    self._cached_ports += self.ArchMMU.walkerPorts()

        # Checker doesn't need its own tlb caches because it does
        # functional accesses only
        if self.checker != NULL:
            self._cached_ports += [
                "checker." + port for port in self.ArchMMU.walkerPorts()
            ]

class RK3399_AXX_Timing(ArmTimingSimpleCPU,RK3399_CPUHelper):
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)
class RK3399_AXX_Atomic(ArmAtomicSimpleCPU,RK3399_CPUHelper):
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)

