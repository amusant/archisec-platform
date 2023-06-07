from Rk_RealView import *
"""
From TRM V1.3 part1
Memory map:
    -RAM:
    0x0000_0000-0xF800_0000: DDR(4G-128M)
    
        0xF800_0000-0xFE00_0000: PCIe (96M)
        0xFE30_0000-0xFE31_0000: Reserved (3M)
        0xFE30_0000-0xFE31_0000: GMAC (64k)
        0xFE32_0000-0xFE33_0000: SDMMC (64k)
        0xFE33_0000-0xFE34_0000: eMMC (64k)
        0xFE34_0000-0xFE37_0000: HSIC (192k)
        0xFE37_0000-0xFE38_0000: HSIC PHY (64k)
        0xFE38_0000-0xFE3C_0000: USB2.0_HOST0 (256K)
        0xFE3C_0000-0xFE40_0000: USB2.0_HOST1 (256K)
        0xFE40_0000-0xFE80_0000: DEBUG (4MB)
        0xFE80_0000-0xFE90_0000: USB3.0/2.0_OTG0 (1M)
        0xFE90_0000-0xFEA0_0000: USB3.0/2.0_OTG1 (1M)
        0xFEA0_0000-0xFEC0_0000: Reserved (2M)
        0xFEC0_0000-0xFED0_0000: DP (1M)
        0xFED0_0000-0xFEE0_0000: Reserved (1M)
        0xFEE0_0000-0xFF00_0000: GICS500 (2M)
    
        0xFF00_0000-0xFF10_0000: Reserved(1M)

        0xFF10_0000-0xFF11_0000: SAR-ADC (64K)
        0xFF11_0000-0xFF12_0000: I2C1 (64K)
        0xFF12_0000-0xFF13_0000: I2C2 (64K)
        0xFF13_0000-0xFF14_0000: I2C3 (64K)
        0xFF14_0000-0xFF15_0000: I2C5 (64K)
        0xFF15_0000-0xFF16_0000: I2C6 (64K)
        0xFF16_0000-0xFF17_0000: I2C7 (64K)
        0xFF17_0000-0xFF18_0000: Reserved (64K)
        0xFF18_0000-0xFF19_0000: UART0 (64K)
        0xFF19_0000-0xFF1A_0000: UART1 (64K)
        0xFF1A_0000-0xFF1B_0000: UART2 (64K)
        0xFF1B_0000-0xFF1C_0000: UART3 (64K)
        0xFF1C_0000-0xFF1D_0000: SPI0 (64K)
        0xFF1D_0000-0xFF1E_0000: SPI1 (64K)
        0xFF1E_0000-0xFF1F_0000: SPI2 (64K)
        0xFF1F_0000-0xFF20_0000: SPI4 (64K)
    
        0xFF20_0000-0xFF21_0000: SPI5 (64K)
        0xFF21_0000-0xFF26_0000: Reserved (320K)
        0xFF26_0000-0xFF27_0000: TS-ADC (64K)
        0xFF27_0000-0xFF31_0000: Reserved (640K)
        
        0xFF31_0000-0xFF32_0000: PMU (64K)
        0xFF32_0000-0xFF33_0000: PMUGRF (64K)
        0xFF33_0000-0xFF34_0000: PMUSGRF (64K)
        0xFF34_0000-0xFF35_0000: Reserved (64K)
        0xFF35_0000-0xFF36_0000: SPI3 (64K)
        0xFF36_0000-0xFF37_0000: PMUTIMER0~1 (64K)
        0xFF37_0000-0xFF38_0000: UART4 (64K)
        0xFF38_0000-0xFF39_0000: WDT2 (64K)
        0xFF39_0000-0xFF3A_0000: MAILBOX1 (64K)
        0xFF3A_0000-0xFF3B_0000: Reserved (64K)
        0xFF3B_0000-0xFF3C_0000: INTMEM1 (64K)
        0xFF3C_0000-0xFF3D_0000: I2C0 (64K)
        0xFF3D_0000-0xFF3E_0000: I2C4 (64K)
        0xFF3E_0000-0xFF3F_0000: I2C8 (64K)
        0xFF3F_0000-0xFF42_0000: Reserved (192K)
        0xFF3F_0000-0xFF42_0000: Reserved (192K)
        
        0xFF42_0000-0xFF43_0000: PWM_4CH (64K)
        0xFF43_0000-0xFF62_0000: Reserved (1984K)
        0xFF62_0000-0xFF63_0000: CIC (64K)
        0xFF63_0000-0xFF64_0000: DFI_MONITOR (64K)
        0xFF64_0000-0xFF65_0000: Reserved (64K)
        0xFF65_0000-0xFF66_0000: VIDEO_ENCODER (64K)
        0xFF66_0000-0xFF67_0000: VIDEO_DECODER (64K)
        0xFF67_0000-0xFF68_0000: IEP (64K)
        0xFF68_0000-0xFF69_0000: RGA (64K)
        0xFF69_0000-0xFF6A_0000: EFUSE (64K)
        0xFF6A_0000-0xFF6B_0000: DCF (64K)
        0xFF6B_0000-0xFF6C_0000: MAILBOX0 (64K)
        0xFF6C_0000-0xFF6D_0000: Reserved (64K)
        0xFF6D_0000-0xFF6E_0000: DMAC0 (64K)
        0xFF6E_0000-0xFF6F_0000: DMAC1 (64K)
        0xFF6F_0000-0xFF72_0000: Reserved (192K)
        
        0xFF72_0000-0xFF73_0000: GPIO0 (64K)
        0xFF73_0000-0xFF74_0000: GPIO1 (64K)
        0xFF74_0000-0xFF75_0000: Reserved (64K)
        0xFF75_0000-0xFF76_0000: PMUCRU (64K)
        0xFF76_0000-0xFF77_0000: CRU (64K)
        0xFF77_0000-0xFF78_0000: GRF (64K)
        0xFF78_0000-0xFF78_8000: GPIO2 (32K)
        0xFF78_8000-0xFF79_0000: GPIO3 (32K)
        0xFF79_0000-0xFF79_8000: GPIO4 (32K)
        0xFF79_8000-0xFF79_C000: INTR_ARB0 (16K)
        0xFF79_C000-0xFF7A_0000: INTR_ARB1 (16K)
        0xFF7A_0000-0xFF7B_0000: TCPD0 (64K)
        0xFF7B_0000-0xFF7C_0000: TCPD1 (64K)
        0xFF7C_0000-0xFF80_0000: TYPEC_PHY0 (256K)
        
        0xFF80_0000-0xFF84_0000: TYPEC_PHY1 (256K)
        0xFF84_0000-0xFF84_8000: WDT1 (32K)
        0xFF84_8000-0xFF85_0000: WDT0 (32K)
        0xFF85_0000-0xFF85_8000: TIMER0~5_6ch (32K)
        0xFF85_8000-0xFF86_0000: TIMER6~11_6ch (32K)
        0xFF86_0000-0xFF86_8000: STIMER0~5_6ch (32K)
        0xFF86_8000-0xFF87_0000: STIMER6~11_6ch (32K)

        0xFF87_0000-0xFF88_0000: SPDIF (64K)
        0xFF88_0000-0xFF89_0000: I2S0_8CH (64K)
        0xFF89_0000-0xFF8A_0000: I2S1_8CH (64K)
        0xFF8A_0000-0xFF8B_0000: I2S2_8CH (64K)
        0xFF8B_0000-0xFF8B_8000: CRYPTO0 (32K)
        0xFF8B_8000-0xFF8C_0000: CRYPTO1 (32K)
        0xFF8C_0000-0xFF8F_0000: INTMEM0 (192K)
        0xFF8F_0000-0xFF90_0000: VOP_LIT (64K)
        
        0xFF90_0000-0xFF91_0000: VOP_BIG (64K)
        0xFF91_0000-0xFF92_0000: ISP0 (64K)
        0xFF92_0000-0xFF93_0000: ISP1 (64K)
        0xFF93_0000-0xFF94_0000: HDCPMMU (64K)
        0xFF94_0000-0xFF96_0000: HDMI (128K)
        0xFF96_0000-0xFF96_8000: DSI_HOST0 (32K)
        0xFF96_8000-0xFF97_0000: DSI_HOST1 (32K)
        0xFF97_0000-0xFF97_8000: eDP (32K)
        0xFF97_8000-0xFF98_8000: Reserved (64K)
        0xFF98_8000-0xFF99_0000: HDCP2.2 (32K)
        0xFF99_8000-0xFF9A_0000: Reserved (64K)
        
        
        0xFF9A_0000-0xFF9B_0000: GPU (64K)
        0xFF9B_0000-0xFFA5_0000: Reserved(640K)
        0xFFA5_0000-0xFFA8_0000: Service NoC (192K)
        0xFFA8_0000-0xFFA8_4000: DDRC0 (64K)
        0xFFA8_4000-0xFFA8_8000: Service NoC (16K)
        0xFFA8_8000-0xFFA8_C000: DDRC1 (16K)
        0xFFA8_C000-0xFFA9_0000: Service NoC (64K)
        0xFFA9_0000-0xFFB0_0000: Service NoC (448K)
        
        0xFFB0_0000-0xFFC0_0000: CCI500 (1M)
        0xFFC0_0000-0xFFFA_0000: Reserved (3712KB)
        
        0xFFFA_0000-0xFFFB_0000: EFUSE1 (64K)
        0xFFA5_0000-0xFFA8_0000: SDMAC0 (64K)
        0xFFFC_0000-0xFFFD_0000: SDMAC1 (64K)
        0xFFFD_0000-0xFFFE_0000: BOOTROM (64K)
        0xFFFE_0000-0xFFFF_0000: Reserved (64K)
        0xFFFF_0000-0xFFFF_FFFF: INTMEM0/BOOTROM (64K)

        
        
        
        
"""
class Rk_pi4_RealView(Rk_RealView):
    _mem_regions = [
                    AddrRange(0x00000000, 0xf8000000),
                    AddrRange(0x100000000, size='510GiB')
                    ]
    _off_chip_ranges = [
        # External AXI interface (PCIE)
        AddrRange(0x00000000, 0xF8000000),
        AddrRange(0x4000000000, 0x8000000000),
    ]

    sp810_fake = AmbaFake(pio_addr=0x1C020000, ignore_access=True)

    clcd = Pl111(pio_addr=0x1C1F0000, interrupt=ArmSPI(num=46))

    gic = Gicv3(
        dist_addr=0x2F000000,
        redist_addr=0x2F100000,
        maint_int=ArmPPI(num=25),
        gicv4=False,
        its=NULL,
    )

    pci_host = GenericArmPciHost(
        conf_base=0x40000000,
        conf_size="256MiB",
        conf_device_bits=12,
        pci_pio_base=0x50000000,
        pci_mem_base=0x4000000000,
        int_policy="ARM_PCI_INT_DEV", int_base=100, int_count=4)
    #TODO: preventing access from unsecure world to the trusted RAM
    trusted_dram=SimpleMemory(range=AddrRange(0x6000000, size='32MB'),
                        conf_table_reported=False,secure=True)


    def setupBootLoader(self, cur_sys, loc, boot_loader=None):
        if boot_loader is None:
            boot_loader = [loc("boot_foundation.arm64")]
        super().setupBootLoader(cur_sys, boot_loader)
        
    bootmem = SimpleMemory(range=AddrRange(0, size='64MiB'),
                           conf_table_reported=False,read_only=True)

    # NOR flash, flash0
    flash0 = SimpleMemory(
        range=AddrRange(0x08000000, size="64MiB"), conf_table_reported=False
    )

    # Trusted SRAM
    trusted_sram = SimpleMemory(
        range=AddrRange(0x04000000, size="256KiB"), conf_table_reported=False
    )
    # Trusted DRAM
    # TODO: preventing access from unsecure world to the trusted RAM
    
    # Non-Trusted SRAM
    non_trusted_sram = MmioSRAM(
        range=AddrRange(0x2E000000, size=0x8000), conf_table_reported=False
    )

    # Platform control device (off-chip)
    realview_io = RealViewCtrl(
        proc_id0=0x14000000,
        proc_id1=0x14000000,
        idreg=0x30101100,
        pio_addr=0x1C010000,
    )
    mcc = VExpressMCC()
    dcc = CoreTile2A15DCC()

    ### On-chip devices ###

    el2_watchdog = GenericWatchdog(
        control_start=0x2A440000,
        refresh_start=0x2A450000,
        ws0=ArmSPI(num=59),
        ws1=ArmSPI(num=60),
    )

    # Trusted Watchdog, SP805
    trusted_watchdog = Sp805(pio_addr=0x2A490000, interrupt=ArmSPI(num=56))

    sys_counter = SystemCounter()
    generic_timer = GenericTimer(
        int_el3_phys=ArmPPI(num=29, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el1_phys=ArmPPI(num=30, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el1_virt=ArmPPI(num=27, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_ns_phys=ArmPPI(num=26, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_ns_virt=ArmPPI(num=28, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_s_phys=ArmPPI(num=20, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_s_virt=ArmPPI(num=19, int_type="IRQ_TYPE_LEVEL_LOW"),
    )
    generic_timer_mem = GenericTimerMem(
        cnt_control_base=0x2A430000,
        cnt_read_base=0x2A800000,
        cnt_ctl_base=0x2A810000,
        frames=[
            GenericTimerFrame(
                cnt_base=0x2A820000,
                int_phys=ArmSPI(num=57),
                int_virt=ArmSPI(num=133),
            ),
            GenericTimerFrame(
                cnt_base=0x2A830000,
                int_phys=ArmSPI(num=58),
                int_virt=ArmSPI(num=134),
            ),
        ],
    )

    system_watchdog = Sp805(pio_addr=0x2B060000, interrupt=ArmSPI(num=130))

    def _on_chip_devices(self):
        return [
            self.generic_timer_mem,
            self.el2_watchdog,
            self.trusted_watchdog,
            self.system_watchdog,
            self.gic,
        ] + self.generic_timer_mem.frames

    def _on_chip_memory(self):
        memories = [
            self.bootmem,
            self.trusted_sram,
            self.trusted_dram,
            self.non_trusted_sram,
            self.flash0,
        ]
        return memories

    ### Off-chip devices ###
    io_voltage = VoltageDomain(voltage="3.3V")
    clock32KHz = SrcClockDomain(clock="32kHz")
    clock24MHz = SrcClockDomain(clock="24MHz")

    uart = [
        Pl011(pio_addr=0x1C090000, interrupt=ArmSPI(num=37)),
        Pl011(
            pio_addr=0x1C0A0000, interrupt=ArmSPI(num=38), device=Terminal()
        ),
        Pl011(
            pio_addr=0x1C0B0000, interrupt=ArmSPI(num=39), device=Terminal()
        ),
        Pl011(
            pio_addr=0x1C0C0000, interrupt=ArmSPI(num=40), device=Terminal()
        ),
    ]

    kmi0 = Pl050(
        pio_addr=0x1C060000, interrupt=ArmSPI(num=44), ps2=PS2Keyboard()
    )
    kmi1 = Pl050(
        pio_addr=0x1C070000, interrupt=ArmSPI(num=45), ps2=PS2TouchKit()
    )

    watchdog = Sp805(pio_addr=0x1C0F0000, interrupt=ArmSPI(num=32))

    rtc = PL031(pio_addr=0x1C170000, interrupt=ArmSPI(num=36))

    ### gem5-specific off-chip devices ###
    pci_host = GenericArmPciHost(
        conf_base=0x30000000,
        conf_size="256MiB",
        conf_device_bits=12,
        pci_pio_base=0x2F000000,
        pci_mem_base=0x40000000,
        int_policy="ARM_PCI_INT_DEV",
        int_base=100,
        int_count=4,
    )

    energy_ctrl = EnergyCtrl(pio_addr=0x10000000)

    pwr_ctrl = FVPBasePwrCtrl(pio_addr=0x1C100000)

    vio = [
        MmioVirtIO(
            pio_addr=0x1C130000, pio_size=0x1000, interrupt=ArmSPI(num=74)
        ),
        MmioVirtIO(
            pio_addr=0x1C140000, pio_size=0x1000, interrupt=ArmSPI(num=75)
        ),
    ]

    # NOR flash, flash1
    flash1 = CfiMemory(
        range=AddrRange(0x0C000000, 0x10000000), conf_table_reported=False
    )

    # VRAM
    vram = SimpleMemory(
        range=AddrRange(0x18000000, size="32MB"), conf_table_reported=False
    )

    def _off_chip_devices(self):
        return [
            self.realview_io,
            self.kmi0,
            self.kmi1,
            self.watchdog,
            self.rtc,
            self.pci_host,
            self.energy_ctrl,
            self.pwr_ctrl,
            self.clock32KHz,
            self.clock24MHz,
            self.vio[0],
            self.vio[1],
            self.clcd,
            self.sp810_fake,
        ] + self.uart

    def _off_chip_memory(self):
        return [self.flash1, self.vram]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.clock32KHz.voltage_domain = self.io_voltage
        self.clock24MHz.voltage_domain = self.io_voltage
        self.system_watchdog.clk_domain = self.dcc.osc_sys
        self.watchdog.clk_domain = self.clock32KHz

    def attachPciDevice(self, device, *args, **kwargs):
        device.host = self.pci_host
        self._num_pci_dev += 1
        device.pci_bus = 0
        device.pci_dev = self._num_pci_dev
        device.pci_func = 0
        self._attach_device(device, *args, **kwargs)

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

    def setupBootLoader(self, cur_sys, boot_loader):
        super().setupBootLoader(cur_sys, boot_loader, 0x8000000, 0x80000000)

        #  Setup m5ops. It's technically not a part of the boot
        #  loader, but this is the only place we can configure the
        #  system.
        cur_sys.m5ops_base = 0x10010000

    def attachScmi(self, bus):
        # Generate and attach the mailbox
        self.mailbox = GenericMHU(pio_addr=0x10020000)
        self._attach_device(self.mailbox, bus)

        # Generate and attach the SCMI platform
        _scmi_comm = ScmiCommunication(
            agent_channel=ScmiAgentChannel(
                shmem=self.non_trusted_sram,
                shmem_range=AddrRange(0x2E000000, size=0x200),
                doorbell=self.mailbox.highp_ap2scp,
            ),
            platform_channel=ScmiPlatformChannel(
                shmem=self.non_trusted_sram,
                shmem_range=AddrRange(0x2E000000, size=0x200),
                doorbell=self.mailbox.highp_scp2ap,
            ),
        )

        self.scmi = ScmiPlatform(comms=[_scmi_comm])
        self._attach_device(self.scmi, bus)

    def generateDeviceTree(self, state):
        # Generate using standard RealView function
        dt = list(super().generateDeviceTree(state))
        if len(dt) > 1:
            raise Exception("System returned too many DT nodes")
        node = dt[0]

        node.appendCompatible(["arm,vexpress"])
        node.append(FdtPropertyStrings("model", ["V2P-CA15"]))
        node.append(FdtPropertyWords("arm,hbi", [0x0]))
        node.append(FdtPropertyWords("arm,vexpress,site", [0xF]))

        system = self.system.unproxy(self)
        if system._have_psci:
            # PSCI functions exposed to the kernel
            if not system.release.has(ArmExtension("SECURITY")):
                raise AssertionError("PSCI requires EL3 (have_security)")

            psci_node = FdtNode("psci")
            psci_node.appendCompatible(
                ["arm,psci-1.0", "arm,psci-0.2", "arm,psci"]
            )
            method = "smc"
            psci_node.append(FdtPropertyStrings("method", method))
            psci_node.append(FdtPropertyWords("cpu_suspend", 0xC4000001))
            psci_node.append(FdtPropertyWords("cpu_off", 0x84000002))
            psci_node.append(FdtPropertyWords("cpu_on", 0xC4000003))
            psci_node.append(FdtPropertyWords("sys_poweroff", 0x84000008))
            psci_node.append(FdtPropertyWords("sys_reset", 0x84000009))
            node.append(psci_node)

        yield node