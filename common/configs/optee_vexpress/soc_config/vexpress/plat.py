from m5.params import *
from m5.proxy import *
from m5.objects.RealView import RealView
from arm_main.system import ClusterBasedSystem
class OPTEE_firmware(SubSystem):
    def __init__(self, *args, **kwargs):
        super(OPTEE_firmware, self).__init__(*args,**kwargs)
        pass

    def generateDeviceTree(self, state):
        node = FdtNode("firmware")
        node_subnode = FdtNode("optee")
        node_subnode.appendCompatible("linaro,optee-tz")
        node_subnode.append(FdtPropertyStrings("method",["smc"]))
        node.append(node_subnode)

        yield node
class MemBus(SystemXBar):
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
class VExpress_GEM5_Foundation_Platform(VExpress_GEM5_Foundation):
    #MemRegion for RAM

    def __init__(self,args,system:ClusterBasedSystem, **kwargs):
        self._args=args
        self.system=system
        super().__init__(**kwargs)
    def config_system(self):
        """Configure the SimObjects under the system SimObject
        but not the interconnect
        """
        system=self.system
        if hasattr(self.realview.gic, 'cpu_addr'):
                self.gic_cpu_addr = self.realview.gic.cpu_addr
        system.optee=OPTEE_firmware()
        self.trusted_memory_init(self._args)
    def generateDeviceTree(self, state):
        node = FdtNode("/")  # Things in this module need to end up in the root
        node.append(
            FdtPropertyWords("interrupt-parent", state.phandle(self.gic))
        )

        for subnode in self.recurseDeviceTree(state):
            node.append(subnode)

        yield node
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
    def attach_interconnect(self,cpu_clusters):
        """Atatch the already built interconnect to the cpu clusters
        """
        system=self._system
        #attach all the cluster to the SoC interconnects
        for cluster in cpu_clusters:
                print("connecting cluster to interconnect:",cluster)
                cluster.connectMemSide(system.membus)
                cluster.connectTLB(system.membus)
        system.iobridge.mem_side_port = system.iobus.cpu_side_ports
        system.iobridge.cpu_side_port = system.membus.mem_side_ports
        if system._caches:
            system.iocache.mem_side = system.membus.cpu_side_ports
            system.iocache.cpu_side = system.iobus.mem_side_ports
        else:
            system.dmabridge.mem_side_port = system.membus.cpu_side_ports
            system.dmabridge.cpu_side_port = system.iobus.mem_side_ports
        system.realview.attachOnChipIO(system.membus, system.iobridge)
        system.realview.attachIO(system.iobus)
        return
    def build_interconnect(self,):
        """build the interconnect and return the main system bus
            This bus is used for GDB access, and other system wide memory backdoor
        Returns:
            Membus: Main system bus
        """
        self.system.iobus = IOXBar()
            # Device DMA -> MEM
        self.system.iobridge = Bridge(delay='50ns')
        self.system.membus = MemBus()

        self
        self.dmabridge = Bridge(delay='50ns',
                                        ranges=[self.mem_ranges[0]])
        
        self.iocache = IOCache(addr_ranges=[self.mem_ranges[0]])
        return self._system.membus
    def get_dram_xbar(self):
        return #can return a different membus
    def attachSmmu(self, devices, bus):
        """
        Instantiate a single SMMU and attach a group of client devices to it.
        The devices' dma port is wired to the SMMU and the SMMU's dma port
        is attached to the bus. In order to make it work, the list of clients
        shouldn't contain any device part of the _off_chip_devices or
        _on_chip_devices.
        This method should be called only once.

        Parameters:
            devices (list): List of devices which will be using the SMMU
            bus (Bus): The bus downstream of the SMMU. Its response port will
                       receive memory requests from the SMMU, and its request
                       port will forward accesses to the memory mapped devices
        """
        if hasattr(self, "smmu"):
            m5.fatal("A SMMU has already been instantiated\n")

        self.smmu = SMMUv3(reg_map=AddrRange(0x2B400000, size=0x00020000))

        self.smmu.request = bus.cpu_side_ports
        self.smmu.control = bus.mem_side_ports

        dma_ports = []
        for dev in devices:
            self._attach_device(dev, bus, dma_ports)
            self.smmu.connect(dev)
        
    def setupBootLoader(self, cur_sys, boot_loader, dtb_addr, load_offset):
        cur_sys.workload.boot_loader = boot_loader
        cur_sys.workload.load_addr_offset = load_offset
        cur_sys.workload.dtb_addr = load_offset + dtb_addr
        # Use 0x200000 as this is the maximum size allowed for a DTB
        cur_sys.workload.initrd_addr = cur_sys.workload.dtb_addr + 0x200000
        cur_sys.workload.cpu_release_addr = cur_sys.workload.dtb_addr - 8

    def annotateCpuDeviceNode(self, cpu, state):
        system = self.system.unproxy(self)
        if system._have_psci:
            cpu.append(FdtPropertyStrings("enable-method", "psci"))
        else:
            cpu.append(FdtPropertyStrings("enable-method", "spin-table"))
            # The kernel writes the entry addres of secondary CPUs to this
            # address before waking up secondary CPUs.
            # The gem5 bootloader then makes secondary CPUs jump to it.
            cpu.append(
                FdtPropertyWords(
                    "cpu-release-addr",
                    state.addrCells(system.workload.cpu_release_addr),
                )
            )
