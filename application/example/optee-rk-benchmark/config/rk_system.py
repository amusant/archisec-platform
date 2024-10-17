import os
import m5
import _m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import shutil
import argparse
import sys
m5.util.addToPath('../..')
from rockchip.rk33xx.rk3399 import soc_conf

from common import ObjectList
from m5.util.fdthelper import *
import m5.debug
from rockchip.rockpi4.rk3399_workloads import RkPi4FsWorkload

from common.Caches import *
from common import ObjectList
from rk_cluster import *
import rockchip.rockpi4 as pi4
from rockchip.rk33xx.rk_system import RkSystemBase
import rockchip.rockpi4.pi4_ddr4 as pi4_ddr4
import rockchip.rk33xx.rk3399 as rk3399

from optee_m5env import m5env


class ClusterBasedSystem(RkSystemBase):
    _is_fullsystem=True
    def is_fullsystem(self):
        return self._fullsystem
    def set_caches(self,want_caches):
        self._caches = want_caches
    def connect(self):
        if self.is_fullsystem():
            #if self._caches:
            #    self.dmacache =IOCache()
            #    self.dmacache.mem_side = self.membus.cpu_side_ports
            #    self.dmacache.cpu_side = self.dmabus.mem_side_ports
            #else:
            self.dmabridge=Bridge(delay='50ns')
            self.dmabridge.mem_side_port = self.membus.cpu_side_ports
            self.dmabridge.cpu_side_port = self.dmabus.mem_side_ports
            #self.iobridge.mem_side_port = self.iobus.cpu_side_ports
            #self.iobridge.cpu_side_port = self.membus.mem_side_ports

            if hasattr(self.platform.gics500, 'cpu_addr'):
                self.gic_cpu_addr = self.platform.gics500.cpu_addr
            self.platform.attachDevices(self.membus,self.dmabus)

        self.system_port = self.membus.cpu_side_ports
    def numCpuClusters(self):
        return len(self._clusters)
    def addCpuCluster(self, cpu_cluster, num_cpus):
        assert cpu_cluster not in self._clusters
        assert num_cpus > 0
        self._clusters.append(cpu_cluster)
        self._num_cpus += num_cpus
    #def disk_img(self):
    #    if not hasattr(self, "_disk_img"):
    #        orig="system/mmc/rockpi4.img"
    #        self._disk_img=m5.options.outdir+"/rockpi4.img"
    #        shutil.copy(orig,self._disk_img)
    #    return self._disk_img
    def numCpus(self):
        return self._num_cpus
    def addCaches(self, need_caches, args):
        if not need_caches:
            # connect each cluster to the memory hierarchy
            for cluster in self._clusters:
                cluster.connectMemSide(self.membus)
                #cluster.connectTLB(self.membus)
            return
        cluster_mem_bus = self.membus
        if args.add_l1:
            for cluster in self._clusters:
                cluster.addL1()
    
        if args.add_l2:
            for cluster in self._clusters:
                cluster.addL2(cluster.clk_domain)
        if args.add_l2 and args.add_l1:
            for cluster in self._clusters:
                l2=cluster.l2
                if args.autolock_cache and l2.has_autolock() and soc_conf[args.cpu].autolock_enabled:
                    print("AUTOLOCK INITED for",str(cluster))
                    l2.autolock_policy()
                    l2.autolock_tags()
                    for cpu in cluster.cpus:
                        if hasattr(cpu,"dcache"):
                            cpu.dcache.autolock_policy(l2)
                            cpu.dcache.autolock_tags()
                        if hasattr(cpu,"icache"):
                            cpu.icache.autolock_policy(l2)
                            cpu.icache.autolock_tags()
        #Finishing tag setting
        if args.add_l2:
            for cluster in self._clusters:
                l2=cluster.l2
                l2.tag_tracker()
        #Configuring ISA cache proxies
        for cluster in self._clusters:
            for cpu in cluster.active_cpus():
                cpu.isa[0].dcaches=[]
                if hasattr(cpu,"icache"):
                    print(cpu,"icache:",type(cpu.icache))
                    cpu.isa[0].icache=cpu.icache
                else:
                    cpu.isa[0].icache=m5.objects.NULL
                if hasattr(cpu,"dcache"):
                    print(cpu,"dcache:",type(cpu.dcache))
                    cpu.isa[0].dcaches.append(cpu.dcache)
                else:
                    cpu.isa[0].dcaches.append(m5.objects.NULL)
                if hasattr(cluster,"l2"):
                    print(cpu,"L2 cache:",type(cluster.l2))
                    cpu.isa[0].dcaches.append(cluster.l2)
                else:
                    cpu.isa[0].dcaches.append(cpu.dcache)
                cpu._peer_cpu.isa[0].icache=cpu.isa[0].icache
                cpu._peer_cpu.isa[0].dcaches=cpu.isa[0].dcaches
        #if args.add_l3:
        #    max_clock_cluster = max(self._clusters,
        #                            key=lambda c: c.clk_domain.clock[0])
        #    self.l3 = L3(clk_domain=max_clock_cluster.clk_domain)
        #    self.toL3Bus = L2XBar(width=64)
        #    self.toL3Bus.mem_side_ports = self.l3.cpu_side
        #    self.l3.mem_side = self.membus.cpu_side_ports
        #    cluster_mem_bus = self.toL3Bus
        # connect each cluster to the memory hierarchy
        for cluster in self._clusters:
            cluster.connectMemSide(cluster_mem_bus)
            cluster.connectTLB(self.membus)
            
    def switch_cpu(self):
        for c in self._clusters:
            c.switch_cpus()
        #self.platform.pmu.cpus_context_update()
    def slow(self):
        for c in self._clusters:
            c.slow()
        #self.platform.pmu.cpus_context_update()

    def fast(self):
        for c in self._clusters:
            c.fast()
        #self.platform.pmu.cpus_context_update()
    def m5env_dict_set(self,dic):
        for key,value in dic.items():
            self.setM5env(key,str(value))
    def post_instantiation_init(self):
        self.m5env_dict_set(m5env)
        #tests
        #self.platform.sdmmc.tryHandlePacket(0,bytes(8),8,True)

    def create_mitigiation(self,mitigation_cls,args):
        mitigation=None
        if mitigation_cls is not None :
            mitigation_cls = ObjectList.rh_mitigation_list.get(
                mitigation_cls)
            if issubclass(mitigation_cls, m5.objects.PARA):
                mitigation = mitigation_cls(
                    probability = args.rowhammer_para_probability
                )
            elif issubclass(mitigation_cls, m5.objects.CBFBased):
                mitigation = mitigation_cls(
                    nb_counters = args.rowhammer_cbf_nb_counters,
                    counter_limit = args.rowhammer_cbf_count_limit,
                    threshold = args.rowhammer_cbf_threshold,
                    nb_hashes = args.rowhammer_cbf_nb_hashes,
                    multipliers = args.rowhammer_cbf_multipliers,
                    threshold_incr = args.rowhammer_cbf_threshold_incr,
                    level = args.rowhammer_cbf_level
                )
        else :
            mitigation = m5.objects.NULL
        return mitigation
            
    def cpu_init(self,args):
        self._clusters = []
        self._num_cpus = 0
        if args.cpu=="debug":
            self.cpu_cluster = [
                A53Cluster(self,
                               soc_conf[args.cpu],
                               ),
            ]
            self.cpu_cluster[0].addPMUs([23])#A53
        else:
            self.cpu_cluster = [
                A53Cluster(self,
                               soc_conf[args.cpu],
                               ),
                A72Cluster(self,
                               soc_conf[args.cpu],
                               ),
                
                
            ]
            self.cpu_cluster[0].addPMUs([23])#A53
            self.cpu_cluster[1].addPMUs([23])#A72
    def fs_init(self,args, **kwargs):

        mem_mode = soc_conf[args.cpu].memory_mode()
        mem_size="4GB"
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        want_caches = True if mem_mode == "timing" else False
        self.voltage_domain = VoltageDomain(voltage="1.0V")
        self.clk_domain = SrcClockDomain(
            clock="1GHz",
            voltage_domain=Parent.voltage_domain)
        self.membus = rk3399.MemBus()
        
        self.cpu_init(args)
        
        #initiating GEM5 foundation platform

        self.platform = soc_conf[args.cpu].platform_class(self)
        if hasattr(self.platform.gics500, 'cpu_addr'):
            self.gic_cpu_addr = self.platform.gic500.cpu_addr
        

        
        self.terminal = Terminal()
        self.vncserver = VncServer()
        # CPUs->PIO
        self.dmabus = IOXBar()
        # Device DMA -> MEM
        #self.dmabridge = Bridge(delay='50ns')
        
        #handling MEMory regions 
        self.mem_ranges = []
        print("MEMSIZE=",hex(Addr(mem_size)))
        remaining_size=int(Addr(mem_size))
        for region in self.platform._mem_regions:
                if region.size()>=remaining_size:
                    self.mem_ranges.append(
                        AddrRange(start= region.start,size=remaining_size)
                        )
                else:
                    self.mem_ranges.append(region)
                    remaining_size-=region.size()
        print("MEM RANGES:")
        for r in self.mem_ranges:
            print(hex(r.start),hex(r.size()))
            
        self.set_caches(want_caches)
        
        
        
        ''' Create and configure the system object. '''
        #system = SimpleSystem(want_caches,platform=platform(),mem_mode=mem_mode,r)
        #MemConfig.config_mem(args, self)
        pi4_ddr4.config_rkpi4_dram(args,self)

        if args.semi_enable:
            self.semihosting = ArmSemihosting(
            stdin=args.semi_stdin,
            stdout=args.semi_stdout,
            stderr=args.semi_stderr,
            files_root_dir=args.semi_path,
            cmd_line = " ".join([ "object_file" ] + [])
        )
        

        #self.trusted_memory_init(args)
        # Wire up the system's memory system
        self.connect()
                # Add CPU clusters to the system

       

        # Create a cache hierarchy for the cluster. We are assuming that
        # clusters have core-private L1 caches and an L2 that's shared
        # within the cluster.

        self.addCaches(want_caches, args)

         # Setup gem5's minimal Linux boot loader.
        self.auto_reset_addr = False
        
        # Using GICv3
        self.platform.gics500.gicv4 = False
        self.highest_el_is_64 = True
        self.release=Armv8()
        self.release.add(ArmExtension('SECURITY'))
        self.release.add(ArmExtension('VIRTUALIZATION'))
        
        #workload is necessarily a Arm trysted firmware
        self.workload = RkPi4FsWorkload(
            args, self)
        self.workload.wait_for_remote_gdb = args.wait_for_gdb
        for cluster in self.cpu_cluster:
            for cpu in cluster.slow_cpus():
                for isa in cpu.isa:
                    self.init_isa_for_cpu(cpu,isa)


class RkSystem(ArmSystem,ClusterBasedSystem):
    cache_line_size = 64
    ###*****************************************************
    ##INIT HERE
    ###*****************************************************
    def __init__(self, args, **kwargs):
        self._fullsystem=True
        cpu_class = soc_conf[args.cpu]
        mem_mode = cpu_class.A72_slowCPU_type.memory_mode()
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        if args.readfile and not os.path.isfile(args.readfile):
                print("Error: m5 script %s does not exist" % args.readfile)
                sys.exit(1)
        super(RkSystem, self).__init__(**kwargs,readfile=args.readfile,mem_mode=mem_mode)
        
        self.fs_init(args)

