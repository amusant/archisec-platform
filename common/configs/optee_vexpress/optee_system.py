import os
import m5
import _m5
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
import optee_workloads
from common.Caches import *
from common import ObjectList
from optee_misc import *
from optee_cluster import *
from contextlib import redirect_stderr
from optee_cpu import *
from optee_m5env import m5env
from optee_platform import SEPlatform
have_kvm = "ArmV8KvmCPU" in ObjectList.cpu_list.get_names()
have_fastmodel = "FastModelCortexA76" in ObjectList.cpu_list.get_names()


class ClusterBasedSystem():
    def is_fullsystem(self):
        return self._fullsystem
    def num_cores(self):
        return self._num_needed_core
    def set_caches(self,want_caches):
        self._caches = want_caches
        if self.is_fullsystem():
            if self._caches:
                self.iocache = IOCache(addr_ranges=[self.mem_ranges[0]])
            else:
                self.dmabridge = Bridge(delay='50ns',
                                        ranges=[self.mem_ranges[0]])
    def attach_pci(self, dev):
        if hasattr(self,"iobus"):
            self.realview.attachPciDevice(dev, self.iobus)
    def connect(self):
        if self.is_fullsystem():
            self.iobridge.mem_side_port = self.iobus.cpu_side_ports
            self.iobridge.cpu_side_port = self.membus.mem_side_ports

            if self._caches:
                self.iocache.mem_side = self.membus.cpu_side_ports
                self.iocache.cpu_side = self.iobus.mem_side_ports
            else:
                self.dmabridge.mem_side_port = self.membus.cpu_side_ports
                self.dmabridge.cpu_side_port = self.iobus.mem_side_ports
            if hasattr(self.realview.gic, 'cpu_addr'):
                self.gic_cpu_addr = self.realview.gic.cpu_addr
            self.realview.attachOnChipIO(self.membus, self.iobridge)
            self.realview.attachIO(self.iobus)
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
        if not need_caches:
            # connect each cluster to the memory hierarchy
            for cluster in self._clusters:
                cluster.connectMemSide(self.membus)
            return
        cluster_mem_bus = self.membus
        if args.add_l1:
            for cluster in self._clusters:
                cluster.addL1()
        if args.add_l2:
            for cluster in self._clusters:
                cluster.addL2(cluster.clk_domain)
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
            
    def switch_cpu(self):
        for c in self._clusters:
            c.switch_cpus()
    def slow(self):
        for c in self._clusters:
            c.slow()
    def fast(self):
        for c in self._clusters:
            c.fast()
    def m5env_dict_set(self,dic):
        for key,value in dic.items():
            self.setM5env(key,str(value))
    def post_instantiation_init(self):
        self.m5env_dict_set(m5env)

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

    def trusted_memory_init(self,args):

        #biggest memesize possible: 32MB

        layout_config = [] if args.dram_layout is None \
                            else extract_dram_layout(args.dram_layout)
        #Only init for Ramulator for the moment
        if args.trusted_mem_type=="Ramulator":
            self.realview.trusted_dram=Ramulator(
            ramulatorConfigFile=args.ramulator_config,
            num_cpus=self.num_cores(),
            secure=True,
            range=AddrRange(0x6000000, size='32MB')
            )
            self.realview.trusted_dram.memory_corruption=MemoryCorruption(
                hammer_threshold = args.rowhammer_threshold,
                rand_seed = args.rowhammer_rand_seed,
                enable_corruption = args.rowhammer_trusted_corruption,
                layout_config = layout_config,
                flip_polynomial = tuple(float(x) for x in args.rowhammer_polynomial.split(',')),
                mitigation = m5.objects.NULL
            )
            
    def fs_init(self,args):
        # Setup gem5's minimal Linux boot loader.
        self.auto_reset_addr = True
        # Using GICv3
        self.realview.gic.gicv4 = False
        self.highest_el_is_64 = True
        self.release.add(ArmExtension('SECURITY'))
        self.release.add(ArmExtension('VIRTUALIZATION'))
        
        #workload is necessarily a Arm trysted firmware
        self.workload = optee_workloads.ArmTrustedFirmware(
            None, self)
        self.workload.wait_for_remote_gdb = args.wait_for_gdb
        
    def se_init(self,args):
        _m5.loader.setInterpDir(args.se_ld_root)
        #os.environ["LD_LIBRARY_PATH"]=f"{args.se_ld_root}/lib:{args.se_ld_root}/usr/lib"
        print("SE_BINARIES:",args.se_binary)
        print("SE_ARGS:",args.se_args)
        self.redirect_paths=[]
        for p in ["/lib64/","/etc/","/usr/"]:
            r_p=RedirectPath()
            r_p.app_path=p
            r_p.host_paths=[args.se_ld_root+p]
            self.redirect_paths.append(r_p)
        cmds=zip(args.se_binary,args.se_args)
        processes = []
        i=0
        for b,a in cmds:
            p=optee_workloads.init_process(b,a,100+i)
            processes.append(p)
            i+=1
        
            
        self.workload = ArmEmuLinux.init_compatible(processes[0].executable)
        print("SE_WORKLOAD:",str(type(self.workload)))
        self.workload.wait_for_remote_gdb = args.wait_for_gdb
        print("CPU_COUNT:",len(self.cpu_cluster[0].active_cpus()))
        print("CPU_COUNT:",len(self.cpu_cluster[0].switchedOut_cpus()))
        print("TASK_COUNT:",len(processes))
        for cpu, workload in zip(self.cpu_cluster[0].active_cpus(), processes):
            cpu.workload = workload
        for cpu, workload in zip(self.cpu_cluster[0].switchedOut_cpus(), processes):
            cpu.workload = workload
    
    def generic_init(self,args, **kwargs):
        cpu_class = cpu_types[args.cpu]
        mem_mode = cpu_class.memory_mode()
        mem_size=args.mem_size
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        want_caches = True if mem_mode == "timing" else False
        self.voltage_domain = VoltageDomain(voltage="1.0V")
        self.clk_domain = SrcClockDomain(
            clock="1GHz",
            voltage_domain=Parent.voltage_domain)
        #initiating GEM5 foundation platform
        if self.is_fullsystem():
            self.realview = VExpress_GEM5_Foundation()
            if hasattr(self.realview.gic, 'cpu_addr'):
                self.gic_cpu_addr = self.realview.gic.cpu_addr
            self.optee=OPTEE_firmware()
        else:
            self.platform=SEPlatform(self)
        self.membus = MemBus()

        
        if self.is_fullsystem():
            self.terminal = Terminal()
            self.vncserver = VncServer()
            # CPUs->PIO
            self.iobus = IOXBar()
            # Device DMA -> MEM
            self.iobridge = Bridge(delay='50ns')
        else:
            self.terminal = Terminal()
        
        #handling MEMory regions 
        self.mem_ranges = []
        remaining_size=int(Addr(mem_size))
        if self.is_fullsystem():
            for region in self.realview._mem_regions:
                if region.size()>=remaining_size:
                    self.mem_ranges.append(
                        AddrRange(start= region.start,size=remaining_size)
                        )
                else:
                    self.mem_ranges.append(region)
                    remaining_size-=region.size()
        else:
            self.mem_ranges = [AddrRange(start=0, size=remaining_size)]
        print("MEM RANGES:")
        for r in self.mem_ranges:
            print(hex(r.start),r.size())
            
        self.set_caches(want_caches)
        
        self._clusters = []
        self._num_cpus = 0
        ''' Create and configure the system object. '''
        #system = SimpleSystem(want_caches,platform=platform(),mem_mode=mem_mode,r)
        MemConfig.config_mem(args, self)

        if self.is_fullsystem():
            if args.semi_enable:
                self.semihosting = ArmSemihosting(
                stdin=args.semi_stdin,
                stdout=args.semi_stdout,
                stderr=args.semi_stderr,
                files_root_dir=args.semi_path,
                cmd_line = " ".join([ "object_file" ] + [])
            )

            if args.disk_image:
                # Create a VirtIO block device for the system's boot
                # disk. Attach the disk image using gem5's Copy-on-Write
                # functionality to avoid writing changes to the stored copy of
                # the disk image.
                self.realview.vio[0].vio = VirtIOBlock(
                    image=create_cow_image(args.disk_image))
            if not args.dtb_gen:
                if args.secondary_disk:
                    self.realview.vio[1].vio = VirtIOBlock(
                        image=RawDiskImage(image_file=args.secondary_disk))
        self.trusted_memory_init(args)
        # Wire up the system's memory system
        self.connect()
                # Add CPU clusters to the system
        print("NUM_CORES=",self.num_cores())
        self.cpu_cluster = [
            CpuCluster(self,
                           self.num_cores(),
                           args.cpu_freq, "1.0V",
                           cpu_types[args.cpu],
                           ),
        ]
        if self.is_fullsystem():
            interupts=[i for i in range(92,92+self.num_cores())]
            for c in self.cpu_cluster:
                c.addPMUs(interupts)
        else:
            interupts=[i for i in range(92,92+self.num_cores())]
            for c in self.cpu_cluster:
                c.addPMUs(None)
        # Create a cache hierarchy for the cluster. We are assuming that
        # clusters have core-private L1 caches and an L2 that's shared
        # within the cluster.
        self.addCaches(want_caches, args)

class SESystem(System,ClusterBasedSystem):
    cache_line_size = 64
    def __init__(self, args, **kwargs):
        self._fullsystem=False
                
        cpu_class = cpu_types[args.cpu]
        mem_mode = cpu_class.memory_mode()
        mem_size=args.mem_size
        self._num_needed_core=min(len(args.se_binary),args.num_cores)
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        want_caches = True if mem_mode == "timing" else False
        if args.readfile and not os.path.isfile(args.readfile):
                print("Error: m5 script %s does not exist" % args.readfile)
                sys.exit(1)
        super(SESystem, self).__init__(**kwargs,readfile=args.readfile,mem_mode=mem_mode)
            
        self.generic_init(args)

        #MODE SPECIFIC INIT
        self.se_init(args)


class OpteeSystem(ArmSystem,ClusterBasedSystem):
    cache_line_size = 64
    ###*****************************************************
    ##INIT HERE
    ###*****************************************************
    def __init__(self, args, **kwargs):
        self._fullsystem=True
        self._num_needed_core=args.num_cores 
        cpu_class = cpu_types[args.cpu]
        mem_mode = cpu_class.memory_mode()
        # Only simulate caches when using a timing CPU (e.g., the HPI model)
        if args.readfile and not os.path.isfile(args.readfile):
                print("Error: m5 script %s does not exist" % args.readfile)
                sys.exit(1)
        super(OpteeSystem, self).__init__(**kwargs,readfile=args.readfile,mem_mode=mem_mode)
        
        self.generic_init(args)
        #MODE SPECIFIC INIT
        self.fs_init(args)



def create_cow_image(name):
    """Helper function to create a Copy-on-Write disk image"""
    image = CowDiskImage()
    image.child.image_file = name
    return image;

def system_accelerate(system):
    cpu_class = cpu_types["atomic"]
    mem_mode = cpu_class.memory_mode()
    system.cpu_cluster=FastCpuCluster()
