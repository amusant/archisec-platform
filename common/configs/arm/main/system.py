import os
import m5
import _m5
import m5.options
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import sys
import socket
m5.util.addToPath('../..')

from common import ObjectList
from m5.util.fdthelper import *
import m5.debug

from arm.main.cluster import CpuCluster
from .abstract.soc_configs import SoC_Config

from m5env import m5env
import arm.main.soc_families as soc_families
class ClusterBasedSystem(ArmSystem):
    _is_fullsystem=True
    def get_soc_config_str(self):
        return f"{self._soc_family},{self._soc_config_name}"
    def soc_conf_resolver(self,args)->SoC_Config:
        self._soc_family=args.soc_family
        self._soc_config_name=args.soc_config
        return soc_families.soc_conf_resolver(args)(self,args)
    def getCCParams(self):
        #print("getCCParams:",self)
        return super().getCCParams()
    def is_fullsystem(self):
        return self._fullsystem
    def set_caches(self,want_caches):
        self._caches = want_caches
    def want_caches(self):
        return self._caches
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
        """Call after instantiation
        """
        self.m5env_dict_set(m5env)

            
    def cluster_init(self,soc_conf:SoC_Config):
        self._clusters = []
        self._num_cpus = 0
        cpu_cluster = []
        for cluster_conf in soc_conf.clusters:
            cpu_cluster.append(CpuCluster(self,cluster_conf))
            cpu_cluster[-1].addPMUs(cluster_conf.pmu_ints)#last appened cpu cluster
        self.cpu_cluster=cpu_cluster
    def system_init(self,args, **kwargs):
        soc_conf=self._soc_conf
        self.cache_line_size = soc_conf.cache_line_size
        self.mem_mode = soc_conf.memory_mode
        mem_size=soc_conf.mem_config.mem_size(args)

        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        want_caches = True if self.mem_mode == "timing" else False
        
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
        m5.debug.setRemoteGDBPort(7000)
        self.workload.wait_for_remote_gdb = args.wait_for_gdb
        #Configuring ISA cache proxies and system registers
        for cluster in self.cpu_cluster:
            cluster.init_isa_config()

        #readfile
        self.readfile=args.readfile
        if args.build_bootpoint:
            self.workload.bootpoint_specific(self)

        if self.readfile and not os.path.isfile(self.readfile):
                print("Error: m5 script %s does not exist" % self.readfile)
                sys.exit(1)

    def __init__(self, root,args, **kwargs):
        """
        Minimal system init you must call "system_init(args) after that to finish initialization"
        Args:
            root (Root): Root
            args (Args): Argparser
        """
        self._fullsystem=root.full_system
        self._soc_conf=self.soc_conf_resolver(args)
        mem_mode = self._soc_conf.memory_mode
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        
        #preparing param for auto gdb
        self._auto_gdb=[
            args.auto_gdb_binary,
            args.auto_gdb_source,
            args.auto_gdb_cmd, 
            args.auto_gdb_name,
        ]
        
        super().__init__(**kwargs)

    def auto_gdb(self):
        """prepare and automatically start GDB in an adjacent screen
        """
        port=self.workload.getRemoteGdbPort()
        self._gdb_screen_name=None
        print("Future GDD port:",port)
        print("Auto GDB conf:",self._auto_gdb)
        if self._auto_gdb[0] is None:
            return
        if self._auto_gdb[1] is None or self._auto_gdb[1]=="":
            return
        gdb_binary=self._auto_gdb[0]
        gdb_source=self._auto_gdb[1]
        screen_name=self._auto_gdb[3]
        print("Auto GDB conf:",gdb_binary,gdb_source,screen_name)
        cmd=self._auto_gdb[2]
        if cmd is None:
            cmd=""
        if screen_name is None or screen_name=="":
            screen_name=f"gdb-{m5.options.outdir}"
        self._gdb_screen_name=screen_name
        self._gdb_screen_name=self._gdb_screen_name.replace("/","__")
        print("Screen Name:",self._gdb_screen_name,"PATH:",os.environ["PATH"])
        env=os.environ.copy()
        env["PYTHONPATH"]="gdb/:./"
        env["GDB_PORT"]=str(port)
        import subprocess
        #subprocess.run([gdb_binary,"-ex",f"source {gdb_source}"],
        #               env=env)
        #screen exixst ? the following command fails if the screen doesn't exist
        res= subprocess.run(["screen" ,"-S",self._gdb_screen_name, "-X","select ."], env=env)
        print(screen_name,"res:",res.returncode)
        if res.returncode==0:
            return #don't open screen, it is already opened
        #Opening screen with GDB inside
        subprocess.run(["screen" ,"-dmS",self._gdb_screen_name, gdb_binary,"-ex",f"source {gdb_source}"],
                       env=env)
        
    def clean_gdb(self):
        if self._gdb_screen_name is None:
            return
        import subprocess
        subprocess.run(["screen","-XS",self._gdb_screen_name,"quit"])
        pass
    def restart_gem5(self):
        #cleaning screen name
        self._gdb_screen_name =None





