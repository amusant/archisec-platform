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
from common.configs.arm_main.cluster import CpuCluster
from .abstract.soc_configs import SoC_Config

from m5env import m5env

class ClusterBasedSystem(ArmSystem):
    _is_fullsystem=True
    def soc_conf_resolver(self,args)->SoC_Config:
        return SoC_Config(args)
    def is_fullsystem(self):
        return self._fullsystem
    def set_caches(self,want_caches):
        self._caches = want_caches
    def connect_clusters(self):
        #we call connectMemSide and connectTLB with the correct XBAR
        self.platform.attach_interconnect(self._clusters)
        self.system_port = self.membus.cpu_side_ports
    def numCpuClusters(self):
        return len(self._clusters)
    def addCpuCluster(self, cpu_cluster, num_cpus):
        assert cpu_cluster not in self._clusters
        assert num_cpus > 0
        self._clusters.append(cpu_cluster)
        self._num_cpus += num_cpus

    def numCpus(self):
        return self._num_cpus
    def addCaches(self, need_caches, args):
        if args.add_l1:
            for cluster in self._clusters:
                cluster.addL1()
    
        if args.add_l2:
            for cluster in self._clusters:
                cluster.addL2(cluster.clk_domain)
        
        if args.add_l2 and args.add_l1:
            if args.autolock_cache:
                for cluster in self._clusters:
                    cluster.init_autolock()
        #Finishing tag setting
        for cluster in self._clusters:
            cluster.add_cache_tracker()

        #if args.add_l3:
        #    max_clock_cluster = max(self._clusters,
        #                            key=lambda c: c.clk_domain.clock[0])
        #    self.l3 = L3(clk_domain=max_clock_cluster.clk_domain)
        #    self.toL3Bus = L2XBar(width=64)
        #    self.toL3Bus.mem_side_ports = self.l3.cpu_side
        #    self.l3.mem_side = self.membus.cpu_side_ports
        #    cluster_mem_bus = self.toL3Bus
        # connect each cluster to the memory hierarchy

    def active_cpus(self):
        out=[]
        for c in self._clusters:
            out+=c.active_cpus()
        return out
    def switchedOut_cpus(self):
        out=[]
        for c in self._clusters:
            out+=c.switchedOut_cpus()
        return out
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
            
    def cluster_init(self,soc_conf:SoC_Config):
        self._clusters = []
        self._num_cpus = 0
        self.cpu_cluster = []
        for cluster_conf in soc_conf.clusters:
            self.cpu_cluster.append(CpuCluster(self,cluster_conf))
            self.cpu_cluster[-1].addPMUs(cluster_conf.pmu_ints)#last appened cpu cluster
    def system_init(self,args, **kwargs):
        soc_conf=self.soc_conf_resolver(args)
        self.cache_line_size = soc_conf.cache_line_size
        mem_mode = soc_conf.memory_mode
        mem_size=soc_conf.mem_config.mem_size(args)
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        want_caches = True if mem_mode == "timing" else False

        
        
        self.cluster_init(soc_conf)
        #initialize platform and bus architecture
        self.platform = soc_conf.platform_class(args,self)

        self.platform.config_system()
        self.membus = self.platform.build_interconnect()
        
        self.terminal = Terminal()
        self.vncserver = VncServer()
        
        #handling Memory regions 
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
        
        
        
        '''adding the dram controller'''
        soc_conf.mem_config.config_mem(args,self,self.platform.get_dram_xbar())

        #Adding ARM semihosting for u-boot if enabled
        if args.semi_enable:
            self.semihosting = ArmSemihosting(
            stdin=args.semi_stdin,
            stdout=args.semi_stdout,
            stderr=args.semi_stderr,
            files_root_dir=args.semi_path,
            cmd_line = " ".join([ "object_file" ] + [])
        )
        # Create a cache hierarchy for the cluster. We are assuming that
        # clusters have core-private L1 caches and an L2 that's shared
        # within the cluster.
        self.addCaches(want_caches, args)


        #self.trusted_memory_init(args)
        # Wire up the system's memory system
        self.connect_clusters()

        #setup workload (which is in charged of configuring system extension ELs, and system disks)
        if self.is_fullsystem():
            self.workload = soc_conf.fs_workload(args, self)
        else:
            self.workload = soc_conf.se_workload(args, self)
        
        self.workload.wait_for_remote_gdb = args.wait_for_gdb
        #Configuring ISA cache proxies and system registers
        for cluster in self.cpu_cluster:
            cluster.init_isa_config()
    def __init__(self, root,args, **kwargs):
        """
        Minimal system init you must call "system_init(args) after that to finish initialization"
        Args:
            root (Root): _description_
            args (Args): _description_
        """
        self._fullsystem=root.full_system
        
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        if args.readfile and not os.path.isfile(args.readfile):
                print("Error: m5 script %s does not exist" % args.readfile)
                sys.exit(1)
        super().__init__(**kwargs,readfile=args.readfile,mem_mode=mem_mode)





