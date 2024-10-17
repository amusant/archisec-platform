U-Boot TPL 2022.10 (Aug 24 2023 - 13:56:31)
lpddr4_set_rate: change freq to 400MHz 0, 1
Channel 0: LPDDR4, 400MHz
BW=32 Col=10 Bk=8 CS0 Row=16/15 CS=1 Die BW=16 Size=2048MB
Channel 1: LPDDR4, 400MHz
BW=32 Col=10 Bk=8 CS0 Row=16/15 CS=1 Die BW=16 Size=2048MB
256B stride
lpddr4_set_rate: change freq to 800MHz 1, 0
Trying to boot from BOOTROM
Returning to boot ROM...

U-Boot SPL 2022.10 (Aug 24 2023 - 13:56:31 +0200)
Trying to boot from MMC1


U-Boot 2022.10 (Aug 24 2023 - 13:56:31 +0200)

SoC: Rockchip rk3399
Reset cause: POR
Model: Radxa ROCK Pi 4B
DRAM:  3.9 GiB
Core:  271 devices, 25 uclasses, devicetree: separate
MMC:   mmc@fe310000: 2, mmc@fe320000: 1, mmc@fe330000: 0
Loading Environment from nowhere... OK
In:    serial
Out:   serial
Err:   serial
Model: Radxa ROCK Pi 4B
can't get vref-supply: -121
rockchip_dnl_key_pressed: adc_channel_single_shot fail!
Hit any key to stop autoboot:  0 
.. Looking for /boot/boot.scr in mmc 1:5
.. Found
.. Loading boot.scr
849 bytes read in 6 ms (137.7 KiB/s)
## Executing script at a2080000
boot.scr
.. Looking for /boot/Image in mmc 1:5
.. Found
.. Loading kernel
24357376 bytes read in 1318 ms (17.6 MiB/s)
.. Loading DTB: mmc 1:5 /boot/rk3399-rock-pi-4b.dtb
55090 bytes read in 10 ms (5.3 MiB/s)
.. Booting kernel
## Flattened Device Tree blob at 01f00000
   Booting using the fdt blob at 0x1f00000
   Loading Device Tree to 00000000f1f45000, end 00000000f1f55731 ... OK

Starting kernel ...

[    0.000000][    T0] Booting Linux on physical CPU 0x0000000000 [0x410fd034]
[    0.000000][    T0] Linux version 6.2.0-rc3-dirty (forcioli@kronos) (aarch64-linux-gnu-gcc (Arm GNU Toolchain 11.3.Rel1) 11.3.1 20220712, GNU ld (Arm GNU Toolchain 11.3.Rel1) 2.38.20220708) #19 SMP PREEMPT Sat Sep  2 12:17:01 CEST 2023
[    0.000000][    T0] Machine model: Radxa ROCK Pi 4B
[    0.000000][    T0] earlycon: uart8250 at MMIO32 0x00000000ff1a0000 (options '')
[    0.000000][    T0] printk: bootconsole [uart8250] enabled
[    0.000000][    T0] printk: debug: ignoring loglevel setting.
[    0.000000][    T0] efi: UEFI not found.
[    0.000000][    T0] NUMA: No NUMA configuration found
[    0.000000][    T0] NUMA: Faking a node at [mem 0x0000000000200000-0x00000000f7ffffff]
[    0.000000][    T0] NUMA: NODE_DATA [mem 0xf77f4a00-0xf77f6fff]
[    0.000000][    T0] Zone ranges:
[    0.000000][    T0]   DMA      [mem 0x0000000000200000-0x00000000f7ffffff]
[    0.000000][    T0]   DMA32    empty
[    0.000000][    T0]   Normal   empty
[    0.000000][    T0] Movable zone start for each node
[    0.000000][    T0] Early memory node ranges
[    0.000000][    T0]   node   0: [mem 0x0000000000200000-0x000000002fffffff]
[    0.000000][    T0]   node   0: [mem 0x0000000030000000-0x00000000323fffff]
[    0.000000][    T0]   node   0: [mem 0x0000000032400000-0x00000000f7ffffff]
[    0.000000][    T0] Initmem setup node 0 [mem 0x0000000000200000-0x00000000f7ffffff]
[    0.000000][    T0] On node 0, zone DMA: 512 pages in unavailable ranges
[    0.000000][    T0] cma: Reserved 32 MiB at 0x00000000efe00000
[    0.000000][    T0] psci: probing for conduit method from DT.
[    0.000000][    T0] psci: PSCIv1.1 detected in firmware.
[    0.000000][    T0] psci: Using standard PSCI v0.2 function IDs
[    0.000000][    T0] psci: Trusted OS migration not required
[    0.000000][    T0] psci: SMC Calling Convention v1.2
[    0.000000][    T0] percpu: Embedded 20 pages/cpu s44200 r8192 d29528 u81920
[    0.000000][    T0] pcpu-alloc: s44200 r8192 d29528 u81920 alloc=20*4096
[    0.000000][    T0] pcpu-alloc: [0] 0 [0] 1 [0] 2 [0] 3 [0] 4 [0] 5 
[    0.000000][    T0] Detected VIPT I-cache on CPU0
[    0.000000][    T0] CPU features: detected: GIC system register CPU interface
[    0.000000][    T0] CPU features: detected: ARM erratum 845719
[    0.000000][    T0] alternatives: applying boot alternatives
[    0.000000][    T0] Fallback order for Node 0: 0 
[    0.000000][    T0] Built 1 zonelists, mobility grouping on.  Total pages: 999432
[    0.000000][    T0] Policy zone: DMA
[    0.000000][    T0] Kernel command line: earlycon=uart8250,mmio32,0xff1a0000 console=ttyS2,1500000 root=PARTUUID=17d61bff-8fdc-4089-b675-9be21b9f6ac7 ignore_loglevel ro rootwait debug dyndbg=module dwmmc_rockchip +p
[    0.000000][    T0] Unknown kernel command line parameters "dwmmc_rockchip +p", will be passed to user space.
[    0.000000][    T0] Dentry cache hash table entries: 524288 (order: 10, 4194304 bytes, linear)
[    0.000000][    T0] Inode-cache hash table entries: 262144 (order: 9, 2097152 bytes, linear)
[    0.000000][    T0] mem auto-init: stack:off, heap alloc:off, heap free:off
[    0.000000][    T0] Memory: 3888764K/4061184K available (13376K kernel code, 1642K rwdata, 5252K rodata, 3392K init, 537K bss, 139652K reserved, 32768K cma-reserved)
[    0.000000][    T0] SLUB: HWalign=64, Order=0-3, MinObjects=0, CPUs=6, Nodes=1
[    0.000000][    T0] rcu: Preemptible hierarchical RCU implementation.
[    0.000000][    T0] rcu: 	RCU event tracing is enabled.
[    0.000000][    T0] rcu: 	RCU restricting CPUs from NR_CPUS=256 to nr_cpu_ids=6.
[    0.000000][    T0] 	Trampoline variant of Tasks RCU enabled.
[    0.000000][    T0] 	Tracing variant of Tasks RCU enabled.
[    0.000000][    T0] rcu: RCU calculated value of scheduler-enlistment delay is 25 jiffies.
[    0.000000][    T0] rcu: Adjusting geometry for rcu_fanout_leaf=16, nr_cpu_ids=6
[    0.000000][    T0] NR_IRQS: 64, nr_irqs: 64, preallocated irqs: 0
[    0.000000][    T0] GICv3: GIC: Using split EOI/Deactivate mode
[    0.000000][    T0] GICv3: 256 SPIs implemented
[    0.000000][    T0] GICv3: 0 Extended SPIs implemented
[    0.000000][    T0] Root IRQ handler: gic_handle_irq
[    0.000000][    T0] GICv3: GICv3 features: 16 PPIs
[    0.000000][    T0] GICv3: CPU0: found redistributor 0 region 0:0x00000000fef00000
[    0.000000][    T0] ITS [mem 0xfee20000-0xfee3ffff]
[    0.000000][    T0] ITS@0x00000000fee20000: allocated 65536 Devices @480000 (flat, esz 8, psz 64K, shr 0)
[    0.000000][    T0] ITS: using cache flushing for cmd queue
[    0.000000][    T0] GICv3: using LPI property table @0x0000000000440000
[    0.000000][    T0] GIC: using cache flushing for LPI property table
[    0.000000][    T0] GICv3: CPU0: using allocated LPI pending table @0x0000000000450000
[    0.000000][    T0] GICv3: GIC: PPI partition interrupt-partition-0[0] { /cpus/cpu@0[0] /cpus/cpu@1[1] /cpus/cpu@2[2] /cpus/cpu@3[3] }
[    0.000000][    T0] GICv3: GIC: PPI partition interrupt-partition-1[1] { /cpus/cpu@100[4] /cpus/cpu@101[5] }
[    0.000000][    T0] rcu: srcu_init: Setting srcu_struct sizes based on contention.
[    0.000000][    T0] arch_timer: cp15 timer(s) running at 24.00MHz (phys).
[    0.000000][    T0] clocksource: arch_sys_counter: mask: 0xffffffffffffff max_cycles: 0x588fe9dc0, max_idle_ns: 440795202592 ns
[    0.000001][    T0] sched_clock: 56 bits at 24MHz, resolution 41ns, wraps every 4398046511097ns
[    0.002056][    T0] Console: colour dummy device 80x25
[    0.002660][    T0] Calibrating delay loop (skipped), value calculated using timer frequency.. 48.00 BogoMIPS (lpj=96000)
[    0.003715][    T0] pid_max: default: 32768 minimum: 301
[    0.004322][    T0] LSM: initializing lsm=capability,integrity
[    0.005037][    T0] Mount-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.005838][    T0] Mountpoint-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.008273][    T1] cacheinfo: Unable to detect cache hierarchy for CPU 0
[    0.009864][    T1] cblist_init_generic: Setting adjustable number of callback queues.
[    0.010632][    T1] cblist_init_generic: Setting shift to 3 and lim to 1.
[    0.011443][    T1] cblist_init_generic: Setting shift to 3 and lim to 1.
[    0.012364][    T1] rcu: Hierarchical SRCU implementation.
[    0.012892][    T1] rcu: 	Max phase no-delay instances is 1000.
[    0.014402][    T1] dyndbg: bad flag-op m, at start of module
[    0.014960][    T1] dyndbg: flags parse failed
[    0.015519][    T1] Platform MSI: interrupt-controller@fee20000 domain created
[    0.016622][    T1] PCI/MSI: /interrupt-controller@fee00000/interrupt-controller@fee20000 domain created
[    0.019701][    T1] EFI services will not be available.
[    0.020751][    T1] smp: Bringing up secondary CPUs ...
I/TC: Secondary CPU 1 initializing
I/TC: Secondary CPU 1 switching to normal world boot
I/TC: Secondary CPU 2 initializing
I/TC: Secondary CPU 2 switching to normal world boot
I/TC: Secondary CPU 3 initializing
I/TC: Secondary CPU 3 switching to normal world boot
I/TC: Secondary CPU 4 initializing
D/TC:4   select_vector_wa_spectre_v2:624 SMCCC_ARCH_WORKAROUND_1 (0x80008000) available
D/TC:4   select_vector_wa_spectre_v2:626 SMC Workaround for CVE-2017-5715 used
I/TC: Secondary CPU 4 switching to normal world boot
I/TC: Secondary CPU 5 initializing
D/TC:5   select_vector_wa_spectre_v2:624 SMCCC_ARCH_WORKAROUND_1 (0x80008000) available
D/TC:5   select_vector_wa_spectre_v2:626 SMC Workaround for CVE-2017-5715 used
I/TC: Secondary CPU 5 switching to normal world boot
[    0.022844][    T0] Detected VIPT I-cache on CPU1
[    0.022950][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 1
[    0.022967][    T0] GICv3: CPU1: found redistributor 1 region 0:0x00000000fef20000
[    0.022989][    T0] GICv3: CPU1: using allocated LPI pending table @0x0000000000460000
[    0.023050][    T0] CPU1: Booted secondary processor 0x0000000001 [0x410fd034]
[    0.024739][    T0] Detected VIPT I-cache on CPU2
[    0.024836][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 2
[    0.024851][    T0] GICv3: CPU2: found redistributor 2 region 0:0x00000000fef40000
[    0.024870][    T0] GICv3: CPU2: using allocated LPI pending table @0x0000000000470000
[    0.024915][    T0] CPU2: Booted secondary processor 0x0000000002 [0x410fd034]
[    0.026457][    T0] Detected VIPT I-cache on CPU3
[    0.026554][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 3
[    0.026570][    T0] GICv3: CPU3: found redistributor 3 region 0:0x00000000fef60000
[    0.026588][    T0] GICv3: CPU3: using allocated LPI pending table @0x0000000000500000
[    0.026629][    T0] CPU3: Booted secondary processor 0x0000000003 [0x410fd034]
[    0.029679][    T0] CPU features: detected: Spectre-v2
[    0.029693][    T0] CPU features: detected: Spectre-v3a
[    0.029702][    T0] CPU features: detected: Spectre-BHB
[    0.029713][    T0] CPU features: detected: ARM erratum 1742098
[    0.029720][    T0] CPU features: detected: ARM errata 1165522, 1319367, or 1530923
[    0.029726][    T0] Detected PIPT I-cache on CPU4
[    0.029818][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 4
[    0.029833][    T0] GICv3: CPU4: found redistributor 100 region 0:0x00000000fef80000
[    0.029852][    T0] GICv3: CPU4: using allocated LPI pending table @0x0000000000510000
[    0.029891][    T0] CPU4: Booted secondary processor 0x0000000100 [0x410fd082]
[    0.032902][    T0] Detected PIPT I-cache on CPU5
[    0.032983][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 5
[    0.032996][    T0] GICv3: CPU5: found redistributor 101 region 0:0x00000000fefa0000
[    0.033013][    T0] GICv3: CPU5: using allocated LPI pending table @0x0000000000520000
[    0.033045][    T0] CPU5: Booted secondary processor 0x0000000101 [0x410fd082]
[    0.033159][    T1] smp: Brought up 1 node, 6 CPUs
[    0.052644][    T1] SMP: Total of 6 processors activated.
[    0.053179][    T1] CPU features: detected: 32-bit EL0 Support
[    0.053738][    T1] CPU features: detected: 32-bit EL1 Support
[    0.054297][    T1] CPU features: detected: CRC32 instructions
[    0.054969][    T1] CPU: All CPU(s) started at EL2
[    0.055458][    T1] alternatives: applying system-wide alternatives
[    0.059561][    T1] devtmpfs: initialized
[    0.071673][    T1] clocksource: jiffies: mask: 0xffffffff max_cycles: 0xffffffff, max_idle_ns: 7645041785100000 ns
[    0.072722][    T1] futex hash table entries: 2048 (order: 5, 131072 bytes, linear)
[    0.074404][    T1] pinctrl core: initialized pinctrl subsystem
[    0.075538][    T1] DMI not present or invalid.
[    0.076685][    T1] NET: Registered PF_NETLINK/PF_ROUTE protocol family
[    0.078921][    T1] DMA: preallocated 512 KiB GFP_KERNEL pool for atomic allocations
[    0.080107][    T1] DMA: preallocated 512 KiB GFP_KERNEL|GFP_DMA pool for atomic allocations
[    0.081275][    T1] DMA: preallocated 512 KiB GFP_KERNEL|GFP_DMA32 pool for atomic allocations
[    0.082184][    T1] audit: initializing netlink subsys (disabled)
[    0.082975][   T46] audit: type=2000 audit(0.080:1): state=initialized audit_enabled=0 res=1
[    0.084018][    T1] thermal_sys: Registered thermal governor 'step_wise'
[    0.084027][    T1] thermal_sys: Registered thermal governor 'power_allocator'
[    0.084725][    T1] cpuidle: using governor menu
[    0.086067][    T1] hw-breakpoint: found 6 breakpoint and 4 watchpoint registers.
[    0.086988][    T1] ASID allocator initialised with 65536 entries
[    0.088514][    T1] Serial: AMBA PL011 UART driver
[    0.103042][    T1] OF: /syscon@ff770000/phy@f780: could not find phandle 152
[    0.108654][    T1] platform ff940000.hdmi: Fixing up cyclic dependency with ff8f0000.vop
[    0.109511][    T1] platform ff940000.hdmi: Fixing up cyclic dependency with ff900000.vop
[    0.117063][    T1] gpio gpiochip0: Static allocation of GPIO base is deprecated, use dynamic allocation.
[    0.118295][    T1] rockchip-gpio ff720000.gpio: probed /pinctrl/gpio@ff720000
[    0.119370][    T1] gpio gpiochip1: Static allocation of GPIO base is deprecated, use dynamic allocation.
[    0.120509][    T1] rockchip-gpio ff730000.gpio: probed /pinctrl/gpio@ff730000
[    0.121645][    T1] gpio gpiochip2: Static allocation of GPIO base is deprecated, use dynamic allocation.
[    0.122754][    T1] rockchip-gpio ff780000.gpio: probed /pinctrl/gpio@ff780000
[    0.123805][    T1] gpio gpiochip3: Static allocation of GPIO base is deprecated, use dynamic allocation.
[    0.124913][    T1] rockchip-gpio ff788000.gpio: probed /pinctrl/gpio@ff788000
[    0.125977][    T1] gpio gpiochip4: Static allocation of GPIO base is deprecated, use dynamic allocation.
[    0.127082][    T1] rockchip-gpio ff790000.gpio: probed /pinctrl/gpio@ff790000
[    0.133402][    T1] KASLR disabled due to lack of seed
[    0.134716][    T1] HugeTLB: registered 1.00 GiB page size, pre-allocated 0 pages
[    0.135452][    T1] HugeTLB: 16380 KiB vmemmap can be freed for a 1.00 GiB page
[    0.136170][    T1] HugeTLB: registered 32.0 MiB page size, pre-allocated 0 pages
[    0.136901][    T1] HugeTLB: 508 KiB vmemmap can be freed for a 32.0 MiB page
[    0.137599][    T1] HugeTLB: registered 2.00 MiB page size, pre-allocated 0 pages
[    0.138344][    T1] HugeTLB: 28 KiB vmemmap can be freed for a 2.00 MiB page
[    0.139035][    T1] HugeTLB: registered 64.0 KiB page size, pre-allocated 0 pages
[    0.139765][    T1] HugeTLB: 0 KiB vmemmap can be freed for a 64.0 KiB page
[    0.142286][    T1] ACPI: Interpreter disabled.
[    0.144090][    T1] iommu: Default domain type: Translated 
[    0.144641][    T1] iommu: DMA domain TLB invalidation policy: strict mode 
[    0.145595][    T1] SCSI subsystem initialized
[    0.146197][    T1] libata version 3.00 loaded.
[    0.146843][    T1] usbcore: registered new interface driver usbfs
[    0.147472][    T1] usbcore: registered new interface driver hub
[    0.148092][    T1] usbcore: registered new device driver usb
[    0.149075][    T1] pps_core: LinuxPPS API ver. 1 registered
[    0.149631][    T1] pps_core: Software ver. 5.3.6 - Copyright 2005-2007 Rodolfo Giometti <giometti@linux.it>
[    0.150598][    T1] PTP clock support registered
[    0.151263][    T1] EDAC MC: Ver: 3.0.0
[    0.152748][    T1] FPGA manager framework
[    0.153246][    T1] Advanced Linux Sound Architecture Driver Initialized.
[    0.154709][    T1] vgaarb: loaded
[    0.155393][    T1] clocksource: Switched to clocksource arch_sys_counter
[    0.156273][    T1] VFS: Disk quotas dquot_6.6.0
[    0.156764][    T1] VFS: Dquot-cache hash table entries: 512 (order 0, 4096 bytes)
[    0.157716][    T1] pnp: PnP ACPI: disabled
[    0.167317][    T1] NET: Registered PF_INET protocol family
[    0.168162][    T1] IP idents hash table entries: 65536 (order: 7, 524288 bytes, linear)
[    0.173447][    T1] tcp_listen_portaddr_hash hash table entries: 2048 (order: 3, 32768 bytes, linear)
[    0.174404][    T1] Table-perturb hash table entries: 65536 (order: 6, 262144 bytes, linear)
[    0.175241][    T1] TCP established hash table entries: 32768 (order: 6, 262144 bytes, linear)
[    0.176458][    T1] TCP bind hash table entries: 32768 (order: 8, 1048576 bytes, linear)
[    0.178521][    T1] TCP: Hash tables configured (established 32768 bind 32768)
[    0.179356][    T1] UDP hash table entries: 2048 (order: 4, 65536 bytes, linear)
[    0.180252][    T1] UDP-Lite hash table entries: 2048 (order: 4, 65536 bytes, linear)
[    0.181283][    T1] NET: Registered PF_UNIX/PF_LOCAL protocol family
[    0.182367][    T1] RPC: Registered named UNIX socket transport module.
[    0.183020][    T1] RPC: Registered udp transport module.
[    0.183570][    T1] RPC: Registered tcp transport module.
[    0.184099][    T1] RPC: Registered tcp NFSv4.1 backchannel transport module.
[    0.184803][    T1] PCI: CLS 0 bytes, default 64
[    0.186393][    T1] hw perfevents: enabled with armv8_cortex_a53 PMU driver, 7 counters available
[    0.187713][    T1] hw perfevents: enabled with armv8_cortex_a72 PMU driver, 7 counters available
[    0.189251][    T1] kvm [1]: IPA Size Limit: 40 bits
[    0.191006][    T1] kvm [1]: vgic-v2@fff20000
[    0.191488][    T1] kvm [1]: GIC system register CPU interface enabled
[    0.192332][    T1] kvm [1]: vgic interrupt IRQ18
[    0.192997][    T1] kvm [1]: Hyp mode initialized successfully
[    0.195097][    T1] Initialise system trusted keyrings
[    0.195828][    T1] workingset: timestamp_bits=42 max_order=20 bucket_order=0
[    0.196915][    T1] squashfs: version 4.0 (2009/01/31) Phillip Lougher
[    0.197864][    T1] NFS: Registering the id_resolver key type
[    0.198487][    T1] Key type id_resolver registered
[    0.198967][    T1] Key type id_legacy registered
[    0.199475][    T1] nfs4filelayout_init: NFSv4 File Layout Driver Registering...
[    0.200201][    T1] nfs4flexfilelayout_init: NFSv4 Flexfile Layout Driver Registering...
[    0.201146][    T1] 9p: Installing v9fs 9p2000 file system support
[    0.265540][    T1] Key type asymmetric registered
[    0.266016][    T1] Asymmetric key parser 'x509' registered
[    0.266611][    T1] Block layer SCSI generic (bsg) driver version 0.4 loaded (major 246)
[    0.267426][    T1] io scheduler mq-deadline registered
[    0.267942][    T1] io scheduler kyber registered
[    0.276819][    T1] EINJ: ACPI disabled.
[    0.286020][    T1] Serial: 8250/16550 driver, 4 ports, IRQ sharing enabled
[    0.288816][    T1] ff180000.serial: ttyS0 at MMIO 0xff180000 (irq = 33, base_baud = 1500000) is a 16550A
[    0.289889][    T1] serial serial0: tty port ttyS0 registered
[    0.291358][    T1] ff1a0000.serial: ttyS2 at MMIO 0xff1a0000 (irq = 34, base_baud = 1500000) is a 16550A
[    0.292508][    T1] printk: console [ttyS2] enabled
[    0.292508][    T1] printk: console [ttyS2] enabled
[    0.293420][    T1] printk: bootconsole [uart8250] disabled
[    0.293420][    T1] printk: bootconsole [uart8250] disabled
[    0.300550][   T16] cacheinfo: Unable to detect cache hierarchy for CPU 0
[    0.307476][    T1] loop: module loaded
[    0.308770][    T1] megasas: 07.719.03.00-rc1
[    0.314398][    T1] tun: Universal TUN/TAP device driver, 1.6
[    0.315801][    T1] thunder_xcv, ver 1.0
[    0.316179][    T1] thunder_bgx, ver 1.0
[    0.316552][    T1] nicpf, ver 1.0
[    0.317556][    T1] hns3: Hisilicon Ethernet Network Driver for Hip08 Family - version
[    0.318254][    T1] hns3: Copyright (c) 2017 Huawei Corporation.
[    0.318827][    T1] hclge is initializing
[    0.319199][    T1] e1000: Intel(R) PRO/1000 Network Driver
[    0.319710][    T1] e1000: Copyright (c) 1999-2006 Intel Corporation.
[    0.320303][    T1] e1000e: Intel(R) PRO/1000 Network Driver
[    0.320802][    T1] e1000e: Copyright(c) 1999 - 2015 Intel Corporation.
[    0.321406][    T1] igb: Intel(R) Gigabit Ethernet Network Driver
[    0.321944][    T1] igb: Copyright (c) 2007-2014 Intel Corporation.
[    0.322521][    T1] igbvf: Intel(R) Gigabit Virtual Function Network Driver
[    0.323134][    T1] igbvf: Copyright (c) 2009 - 2012 Intel Corporation.
[    0.323909][    T1] sky2: driver version 1.30
[    0.324940][    T1] VFIO - User Level meta-driver version: 0.3
[    0.327815][    T1] usbcore: registered new interface driver usb-storage
[    0.330954][    T1] i2c_dev: i2c /dev entries driver
[    0.332210][    T1] i2c 1-0011: Fixing up cyclic dependency with ff880000.i2s
[    0.336324][    T1] fan53555-regulator 0-0040: FAN53555 Option[8] Rev[1] Detected!
[    0.339402][    T1] fan53555-regulator 0-0041: FAN53555 Option[8] Rev[1] Detected!
[    0.344050][    T1] dw_wdt ff848000.watchdog: No valid TOPs array specified
[    0.345195][    T1] ghes_edac: GHES probing device list is empty
[    0.347063][    T1] sdhci: Secure Digital Host Controller Interface driver
[    0.348240][    T1] sdhci: Copyright(c) Pierre Ossman
[    0.349500][    T1] Synopsys Designware Multimedia Card Interface Driver
[    0.351040][    T1] sdhci-pltfm: SDHCI platform and OF driver helper
[    0.352057][   T61] dwmmc_rockchip fe320000.mmc: IDMAC supports 32-bit address mode.
[    0.352784][   T61] dwmmc_rockchip fe320000.mmc: Using internal DMA controller.
[    0.353440][   T61] dwmmc_rockchip fe320000.mmc: Version ID is 270a, HCON=4c434c1
[    0.354168][   T61] dwmmc_rockchip fe320000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.355412][   T61] dwmmc_rockchip fe320000.mmc: Got CD GPIO
[    0.355998][   T61] mmc_host mmc0: card is present
[    0.356801][    T1] ledtrig-cpu: registered to indicate activity on CPUs
[    0.357975][    T1] SMCCC: SOC_ID: ARCH_SOC_ID not implemented, skipping ....
[    0.359011][    T1] usbcore: registered new interface driver usbhid
[    0.359587][    T1] usbhid: USB HID core driver
[    0.362464][    T1] optee: probing for conduit method.
I/TC: Reserved shared memory is enabled
I/TC: Dynamic shared memory is disabled
I/TC: Normal World virtualization support is disabled
I/TC: Asynchronous notifications are disabled
D/TC:? 0 tee_ta_init_pseudo_ta_session:296 Lookup pseudo TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
D/TC:? 0 tee_ta_init_pseudo_ta_session:309 Open device.pta
D/TC:? 0 tee_ta_init_pseudo_ta_session:326 device.pta : 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
[    0.362952][    T1] optee: revision 3.21 (e8abbcfb)
D[    0.367478][   T61] mmc_host mmc0: Bus speed (slot 0) = 400000Hz (slot req 400000Hz, actual 400000HZ div = 0)
/TC:? 0 tee_ta_close_session:529 csess 0x300e0050 id 1
D/TC:? 0 tee_ta_close_session:548 Destroy session
[    0.369753][    T1] optee: initialized driver
[    0.372845][    T1] NET: Registered PF_PACKET protocol family
[    0.373450][    T1] 9pnet: Installing 9P2000 support
[    0.373951][    T1] Key type dns_resolver registered
[    0.383892][   T70] mmc_host mmc0: queue request: state=0
[    0.384403][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000c000
[    0.384989][    T1] registered taskstats version 1
[    0.385688][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.385747][    T1] Loading compiled-in X.509 certificates
[    0.388733][   T70] mmc_host mmc0: queue request: state=0
[    0.389229][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000001aa CMDR=0x20000148
[    0.390318][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.390836][   T70] mmc_host mmc0: queue request: state=0
[    0.391324][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000177
[    0.392558][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.393144][   T70] mmc_host mmc0: queue request: state=0
[    0.393632][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000069
[    0.394857][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.396749][   T70] mmc_host mmc0: queue request: state=0
[    0.397240][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20004000
[    0.398337][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.401490][   T70] mmc_host mmc0: queue request: state=0
[    0.401983][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000001aa CMDR=0x20000148
[    0.403241][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.403846][   T70] mmc_host mmc0: queue request: state=0
[    0.404337][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000177
[    0.405573][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.406175][   T70] mmc_host mmc0: queue request: state=0
[    0.406666][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x40300000 CMDR=0x20000069
[    0.407937][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.421277][   T70] mmc_host mmc0: queue request: state=0
[    0.421796][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000177
[    0.423037][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.423639][   T70] mmc_host mmc0: queue request: state=0
[    0.424128][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x40300000 CMDR=0x20000069
[    0.425370][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.437435][   T61] rk808 0-001b: failed to read the chip id at 0x17
[    0.438520][   T70] mmc_host mmc0: queue request: state=0
[    0.439016][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000177
[    0.440151][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.440677][   T70] mmc_host mmc0: queue request: state=0
[    0.441166][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x40300000 CMDR=0x20000069
[    0.442245][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.447555][    T1] ALSA device list:
[    0.447901][    T1]   No soundcards found.
[    0.448474][    T1] dw-apb-uart ff1a0000.serial: forbid DMA for kernel console
[    0.449210][    T1] Waiting for root device PARTUUID=17d61bff-8fdc-4089-b675-9be21b9f6ac7...
[    0.455373][   T70] mmc_host mmc0: queue request: state=0
[    0.455898][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000177
[    0.457052][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.457576][   T70] mmc_host mmc0: queue request: state=0
[    0.458064][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x40300000 CMDR=0x20000069
[    0.459143][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.459708][   T70] mmc_host mmc0: queue request: state=0
[    0.460196][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x200001c2
[    0.461564][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.462094][   T70] mmc_host mmc0: queue request: state=0
[    0.462582][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000143
[    0.463919][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.464444][   T70] mmc_host mmc0: queue request: state=0
[    0.464931][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x200001c9
[    0.466251][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.466771][   T70] mmc_host mmc0: queue request: state=0
[    0.467257][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x20000147
[    0.468541][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.469141][   T70] mmc_host mmc0: queue request: state=0
[    0.469630][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x20000177
[    0.470864][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.471481][   T70] mmc_host mmc0: queue request: state=0
[    0.471971][   T70] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x009c40
[    0.472749][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20002373
[    0.473917][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.474781][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.475445][   T70] mmc_host mmc0: queue request: state=0
[    0.475937][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x20000177
[    0.477184][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.477775][   T70] mmc_host mmc0: queue request: state=0
[    0.478264][   T70] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x009c40
[    0.479042][   T70] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.479949][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000034d
[    0.481205][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.484033][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.484564][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.485126][   T70] mmc_host mmc0: queue request: state=0
[    0.485614][   T70] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x009c40
[    0.486393][   T70] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.487256][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00fffff0 CMDR=0x20002346
[    0.488369][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.491866][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.492426][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.493009][   T70] mmc_host mmc0: queue request: state=0
[    0.493497][   T70] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x009c40
[    0.494275][   T70] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.495138][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x80fffff1 CMDR=0x20002346
[    0.496425][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.499877][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.500436][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.501071][   T70] mmc_host mmc0: Bus speed (slot 0) = 50000000Hz (slot req 50000000Hz, actual 50000000HZ div = 0)
[    0.502020][   T70] mmc_host mmc0: queue request: state=0
[    0.502506][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x20000177
[    0.503295][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.503876][   T70] mmc_host mmc0: queue request: state=0
[    0.504363][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000146
[    0.505147][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.505677][   T70] mmc0: new high speed SD card at address e624
[    0.508044][   T70] mmcblk0: mmc0:e624 SU02G 1.84 GiB 
[    0.511064][    T8] mmc_host mmc0: queue request: state=0
[    0.511602][    T8] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.512380][    T8] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.513245][    T8] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20002352
[    0.514042][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.515123][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.515677][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.516471][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.517280][   T83] mmc_host mmc0: queue request: state=0
[    0.517772][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.518547][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.519450][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00001000 CMDR=0x20002352
[    0.520238][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.521092][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.521647][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.522442][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.523223][   T83] mmc_host mmc0: queue request: state=0
[    0.523760][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.524537][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.525401][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00002000 CMDR=0x20002352
[    0.526188][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.527020][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.527576][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.528370][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.529155][   T83] mmc_host mmc0: queue request: state=0
[    0.529647][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.530423][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.531286][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00003000 CMDR=0x20002352
[    0.532119][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.532973][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.533527][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.534322][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.535103][   T83] mmc_host mmc0: queue request: state=0
[    0.535641][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.536418][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.537282][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00004000 CMDR=0x20002352
[    0.538068][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.538900][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.539455][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.540249][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.541056][   T83] mmc_host mmc0: queue request: state=0
[    0.541548][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.542323][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.543186][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x75dff000 CMDR=0x20002352
[    0.544011][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.551704][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.552258][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.553052][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.553831][   T83] mmc_host mmc0: queue request: state=0
[    0.554322][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.555098][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.556008][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x75dfb000 CMDR=0x20002352
[    0.556795][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.557367][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.557888][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.558672][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.559270][   T83] mmc_host mmc0: queue request: state=0
[    0.559777][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.560552][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.561415][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x75dfc000 CMDR=0x20002352
[    0.562199][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.562866][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.563390][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.564175][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.564799][   T83] mmc_host mmc0: queue request: state=0
[    0.565289][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.566062][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.566925][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x75dfd000 CMDR=0x20002352
[    0.567733][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.568572][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.569127][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.569922][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.570707][   T83] mmc_host mmc0: queue request: state=0
[    0.571199][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.572020][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.572884][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x75dfe000 CMDR=0x20002352
[    0.573671][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.574523][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.575078][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.575873][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.576598][   T70]  mmcblk0: p1 p2 p3 p4 p5
[    0.591986][   T62] mmc_host mmc0: queue request: state=0
[    0.592486][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.593259][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.594119][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c00400 CMDR=0x20002352
[    0.595042][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.595583][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.596183][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.596969][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.597712][   T62] mmc_host mmc0: queue request: state=0
[    0.598201][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.598969][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.599845][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c00400 CMDR=0x20002352
[    0.601003][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.601560][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.602353][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.603784][   T41] mmc_host mmc0: queue request: state=0
[    0.604284][   T41] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.605057][   T41] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.605918][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c00800 CMDR=0x20002352
[    0.606842][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.607387][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.608000][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.608787][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.610519][   T84] mmc_host mmc0: queue request: state=0
[    0.611017][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.611813][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.612675][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c41400 CMDR=0x20002352
[    0.613600][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.614144][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.614670][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.615504][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.616204][   T84] mmc_host mmc0: queue request: state=0
[    0.616707][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.617479][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 9
[    0.618343][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c41800 CMDR=0x20002352
[    0.619273][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.619567][    T1] EXT4-fs (mmcblk0p5): mounted filesystem 34fbfe31-1115-4480-9fb4-9e718c293a1f without journal. Quota mode: none.
[    0.620884][    T1] VFS: Mounted root (ext4 filesystem) readonly on device 179:5.
[    0.623702][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.624280][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.625071][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.625773][   T84] mmc_host mmc0: queue request: state=0
[    0.626275][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.627047][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.627931][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cc1400 CMDR=0x20002352
[    0.628858][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.629398][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.629923][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.630715][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.631592][    T1] devtmpfs: mounted
[    0.633732][    T1] Freeing unused kernel memory: 3392K
[    0.634333][    T1] Run /sbin/init as init process
[    0.634760][    T1]   with arguments:
[    0.635090][    T1]     /sbin/init
[    0.635437][    T1]     dwmmc_rockchip
[    0.635774][    T1]     +p
[    0.636020][    T1]   with environment:
[    0.636362][    T1]     HOME=/
[    0.636636][    T1]     TERM=linux
[    0.637373][   T84] mmc_host mmc0: queue request: state=0
[    0.637864][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.638637][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.639514][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4e800 CMDR=0x20002352
[    0.640436][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.640976][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.641502][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.642292][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.642909][   T84] mmc_host mmc0: queue request: state=0
[    0.643417][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.644188][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    0.645049][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4ec00 CMDR=0x20002352
[    0.645975][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.647263][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.647818][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.648614][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.649420][   T84] mmc_host mmc0: queue request: state=0
[    0.649921][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.650693][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 6
[    0.651586][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c49800 CMDR=0x20002352
[    0.652514][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.655197][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.655753][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.656548][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.657253][   T84] mmc_host mmc0: queue request: state=0
[    0.657755][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.658528][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.659435][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01954400 CMDR=0x20002352
[    0.660363][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.662011][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.662567][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.663362][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.664370][   T62] mmc_host mmc0: queue request: state=0
[    0.664872][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.665644][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.666505][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cc4c00 CMDR=0x20002352
[    0.667472][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.668012][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.668537][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.669326][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.669853][   T62] mmc_host mmc0: queue request: state=0
[    0.670341][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.671110][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.671985][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9a400 CMDR=0x20002352
[    0.672770][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.673330][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.673849][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.674378][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.675162][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.675872][   T62] mmc_host mmc0: queue request: state=0
[    0.676375][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.677148][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.678008][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cc8000 CMDR=0x20002352
[    0.678935][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.679479][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.680077][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.680865][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.681734][   T62] mmc_host mmc0: queue request: state=0
[    0.682232][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.683003][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.683890][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cc8400 CMDR=0x20002352
[    0.684816][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.685359][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.685885][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.686676][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.687480][   T62] mmc_host mmc0: queue request: state=0
[    0.687981][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.688753][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    0.689614][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cc5000 CMDR=0x20002352
[    0.690543][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.691568][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.692122][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.692918][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.693843][   T62] mmc_host mmc0: queue request: state=0
[    0.694341][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.695113][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    0.696009][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cc9400 CMDR=0x20002352
[    0.696937][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.698992][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.699546][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.700341][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.701048][   T62] mmc_host mmc0: queue request: state=0
[    0.701551][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.702323][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.703183][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00db2c00 CMDR=0x20002352
[    0.704152][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.704694][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.705218][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.706006][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.706978][   T84] mmc_host mmc0: queue request: state=0
[    0.707510][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.708282][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.709143][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00db6000 CMDR=0x20002352
[    0.710069][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.710615][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.711140][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.711931][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.712835][   T62] mmc_host mmc0: queue request: state=0
[    0.713335][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.714108][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.714968][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00db6400 CMDR=0x20002352
[    0.715931][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.716470][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.716994][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.717782][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.718398][   T62] mmc_host mmc0: queue request: state=0
[    0.718890][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.719679][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    0.720541][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00db3000 CMDR=0x20002352
[    0.721462][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.722463][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.723010][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.723806][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.724745][   T62] mmc_host mmc0: queue request: state=0
[    0.725246][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.726017][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    0.726880][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00db7400 CMDR=0x20002352
[    0.727840][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.729828][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.730375][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.731167][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.731698][   T84] mmc_host mmc0: queue request: state=0
[    0.732190][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.732962][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.733822][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d06c00 CMDR=0x20002352
[    0.734608][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.735129][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.735680][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.736464][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.737082][   T84] mmc_host mmc0: queue request: state=0
[    0.737569][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.738337][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.739193][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d45c00 CMDR=0x20002352
[    0.740136][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.740677][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.741200][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.741988][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.742645][   T84] mmc_host mmc0: queue request: state=0
[    0.743133][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.743919][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.744775][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d85400 CMDR=0x20002352
[    0.745700][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.746243][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.746769][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.747560][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.748466][   T84] mmc_host mmc0: queue request: state=0
[    0.748967][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.749740][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 9
[    0.750605][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d85800 CMDR=0x20002352
[    0.751541][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.753651][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.754206][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.755001][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.755711][   T84] mmc_host mmc0: queue request: state=0
[    0.756214][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.756986][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    0.757850][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d7d400 CMDR=0x20002352
[    0.758782][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.760842][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.761397][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.762192][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.762900][   T84] mmc_host mmc0: queue request: state=0
[    0.763446][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.764219][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 25
[    0.765100][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00dcf400 CMDR=0x20002352
[    0.766027][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.770889][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.771444][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.772238][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.773419][   T84] mmc_host mmc0: queue request: state=0
[    0.773920][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.774692][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 16
[    0.775598][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00dbf400 CMDR=0x20002352
[    0.776526][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.780112][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.780666][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.781462][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.782835][   T62] mmc_host mmc0: queue request: state=0
[    0.783336][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.784134][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.784995][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9b800 CMDR=0x20002352
[    0.785917][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.786458][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.786983][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.787773][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.788720][   T62] mmc_host mmc0: queue request: state=0
[    0.789211][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.789982][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.790844][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01038400 CMDR=0x20002352
[    0.791831][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.792372][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.792896][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.793683][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.794308][   T62] mmc_host mmc0: queue request: state=0
[    0.794796][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.795580][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.796437][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01038800 CMDR=0x20002352
[    0.797356][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.797896][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.798421][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.799211][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.799737][   T62] mmc_host mmc0: queue request: state=0
[    0.800223][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.800990][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    0.801847][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01035400 CMDR=0x20002352
[    0.802630][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.803153][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.803838][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.804362][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.805149][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.805803][   T62] mmc_host mmc0: queue request: state=0
[    0.806289][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.807058][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    0.807933][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01039800 CMDR=0x20002352
[    0.808862][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.810905][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.811460][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.812255][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.812968][   T62] mmc_host mmc0: queue request: state=0
[    0.813471][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.814243][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    0.815104][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01041800 CMDR=0x20002352
[    0.816060][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.816984][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.817540][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.818335][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.819566][   T84] mmc_host mmc0: queue request: state=0
[    0.820068][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.820839][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.821699][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00df3400 CMDR=0x20002352
[    0.822624][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.823164][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.823775][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.824563][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.825294][   T84] mmc_host mmc0: queue request: state=0
[    0.825786][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.826558][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.827436][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00df3800 CMDR=0x20002352
[    0.828364][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.828923][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.829445][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.830230][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.830918][   T84] mmc_host mmc0: queue request: state=0
[    0.831442][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.832215][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    0.833076][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00df0400 CMDR=0x20002352
[    0.833931][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.834862][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.835411][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.836197][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.837098][   T62] mmc_host mmc0: queue request: state=0
[    0.837600][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.838371][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    0.839235][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00df4800 CMDR=0x20002352
[    0.840194][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.842092][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.842647][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.843442][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.844152][   T62] mmc_host mmc0: queue request: state=0
[    0.844653][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.845425][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.846285][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e33800 CMDR=0x20002352
[    0.847213][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.847752][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.848277][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.849068][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.849863][   T62] mmc_host mmc0: queue request: state=0
[    0.850355][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.851127][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.852003][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00f34800 CMDR=0x20002352
[    0.852927][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.853471][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.853997][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.854788][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.855759][   T84] mmc_host mmc0: queue request: state=0
[    0.856261][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.857033][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 18
[    0.857909][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00f63c00 CMDR=0x20002352
[    0.858834][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.862658][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.863206][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.863999][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.864771][   T84] mmc_host mmc0: queue request: state=0
[    0.865263][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.866035][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 2
[    0.866895][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00f74c00 CMDR=0x20002352
[    0.867934][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.868474][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.868999][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.869787][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.870494][   T84] mmc_host mmc0: queue request: state=0
[    0.870996][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.871791][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 32
[    0.872675][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00dfd800 CMDR=0x20002352
[    0.873599][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.880247][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.880794][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.881587][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.882693][   T84] mmc_host mmc0: queue request: state=0
[    0.883184][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.883973][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 32
[    0.884859][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cd1400 CMDR=0x20002352
[    0.885786][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.892342][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.892898][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.893694][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.894397][   T84] mmc_host mmc0: queue request: state=0
[    0.894899][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.895705][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.896566][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e33c00 CMDR=0x20002352
[    0.897493][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.898034][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.898561][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.899390][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.900302][   T62] mmc_host mmc0: queue request: state=0
[    0.900803][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.901576][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 10
[    0.902448][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e34000 CMDR=0x20002352
[    0.903377][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.905716][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.906270][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.907065][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.907776][   T62] mmc_host mmc0: queue request: state=0
[    0.908278][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.909050][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 22
[    0.909928][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e1d800 CMDR=0x20002352
[    0.910858][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.915593][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.916140][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.916933][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.917549][   T62] mmc_host mmc0: queue request: state=0
[    0.918041][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.918812][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.919694][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00dfc800 CMDR=0x20002352
[    0.920618][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.921158][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.921682][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.922472][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.923558][   T62] mmc_host mmc0: queue request: state=0
[    0.924050][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.924820][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.925680][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e74000 CMDR=0x20002352
[    0.926601][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.927141][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.927720][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.928508][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.929410][   T62] mmc_host mmc0: queue request: state=0
[    0.929912][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.930684][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 26
[    0.931591][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e74400 CMDR=0x20002352
[    0.932516][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.938012][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.938566][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.939362][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.940073][   T62] mmc_host mmc0: queue request: state=0
[    0.940575][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.941346][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 6
[    0.942209][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e6e000 CMDR=0x20002352
[    0.943137][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.944633][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.945188][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.945984][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.946675][   T84] mmc_host mmc0: queue request: state=0
[    0.947174][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.947973][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 21
[    0.948853][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e8e400 CMDR=0x20002352
[    0.949780][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.954193][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.954741][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.955589][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.956576][   T84] mmc_host mmc0: queue request: state=0
[    0.957067][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.957838][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.958698][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00ef4800 CMDR=0x20002352
[    0.959665][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.960204][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.960727][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.961517][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.962339][   T84] mmc_host mmc0: queue request: state=0
[    0.962831][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.963623][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 18
[    0.964499][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00f34c00 CMDR=0x20002352
[    0.965420][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.969338][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.969884][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.970677][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.971294][   T84] mmc_host mmc0: queue request: state=0
[    0.971803][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.972576][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 15
[    0.973450][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00f26c00 CMDR=0x20002352
[    0.974375][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.977512][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.978067][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.978862][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.979685][   T84] mmc_host mmc0: queue request: state=0
[    0.980188][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.980960][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 32
[    0.981844][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00f04c00 CMDR=0x20002352
[    0.982772][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.989451][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.989999][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.990792][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.991944][   T84] mmc_host mmc0: queue request: state=0
[    0.992436][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.993206][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    0.994067][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00eb4400 CMDR=0x20002352
[    0.994991][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    0.995530][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    0.996055][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    0.996843][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    0.997657][   T84] mmc_host mmc0: queue request: state=0
[    0.998147][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    0.998918][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 32
[    0.999838][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00eb8800 CMDR=0x20002352
[    1.000762][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.007343][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.007890][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.008682][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.009639][   T84] mmc_host mmc0: queue request: state=0
[    1.010129][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.010900][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 17
[    1.011793][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e5d000 CMDR=0x20002352
[    1.012718][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.016432][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.016987][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.017782][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.018909][   T62] mmc_host mmc0: queue request: state=0
[    1.019431][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.020206][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 4
[    1.021070][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00ef4c00 CMDR=0x20002352
[    1.021995][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.023114][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.023697][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.024484][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.025181][   T62] mmc_host mmc0: queue request: state=0
[    1.025685][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.026456][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 28
[    1.027338][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00ed8800 CMDR=0x20002352
[    1.028298][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.034116][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.034671][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.035466][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.036175][   T62] mmc_host mmc0: queue request: state=0
[    1.036679][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.037451][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.038312][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d07000 CMDR=0x20002352
[    1.039239][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.039780][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.040359][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.041147][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.041851][   T62] mmc_host mmc0: queue request: state=0
[    1.042355][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.043128][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 15
[    1.044031][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cf0800 CMDR=0x20002352
[    1.044965][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.048015][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.048571][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.049366][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.050073][   T84] mmc_host mmc0: queue request: state=0
[    1.050574][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.051346][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 9
[    1.052243][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d07400 CMDR=0x20002352
[    1.053173][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.055404][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.055952][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.056744][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.057364][   T84] mmc_host mmc0: queue request: state=0
[    1.057856][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.058627][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    1.059510][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00cfec00 CMDR=0x20002352
[    1.060435][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.062439][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.062986][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.063779][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.064395][   T84] mmc_host mmc0: queue request: state=0
[    1.064886][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.065658][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 17
[    1.066534][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00ea3400 CMDR=0x20002352
[    1.067462][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.071231][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.071778][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.072571][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.073623][   T84] mmc_host mmc0: queue request: state=0
[    1.074114][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.074887][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 32
[    1.075792][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d57000 CMDR=0x20002352
[    1.076717][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.083197][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.083752][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.084547][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.085701][   T62] mmc_host mmc0: queue request: state=0
[    1.086203][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.086975][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 17
[    1.087883][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d46000 CMDR=0x20002352
[    1.088809][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.092460][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.093015][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.093810][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.094515][   T62] mmc_host mmc0: queue request: state=0
[    1.095017][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.095822][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 2
[    1.096684][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d43c00 CMDR=0x20002352
[    1.097614][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.098635][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.099192][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.099987][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.100696][   T84] mmc_host mmc0: queue request: state=0
[    1.101198][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.101971][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 4
[    1.102833][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00eb4800 CMDR=0x20002352
[    1.103804][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.104992][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.105540][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.106334][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.106949][   T84] mmc_host mmc0: queue request: state=0
[    1.107457][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.108229][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 7
[    1.109091][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d76400 CMDR=0x20002352
[    1.110013][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.111779][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.112326][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.113120][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.114364][   T84] mmc_host mmc0: queue request: state=0
[    1.114856][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.115646][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 22
[    1.116524][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e47000 CMDR=0x20002352
[    1.117447][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.122140][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.122695][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.123491][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.124653][   T62] mmc_host mmc0: queue request: state=0
[    1.125155][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.125927][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 9
[    1.126791][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00e3e000 CMDR=0x20002352
[    1.127709][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.129833][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.130388][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.131183][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.132160][   T62] mmc_host mmc0: queue request: state=0
[    1.132658][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.133429][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.134290][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da0000 CMDR=0x20002352
[    1.135147][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.135700][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.136237][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.137022][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.143069][   T21] mmc_host mmc0: queue request: state=0
[    1.143615][   T21] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.144392][   T21] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 32
[    1.145280][   T21] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d13800 CMDR=0x20002352
[    1.146145][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.152628][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.153154][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.153941][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.156441][   T62] mmc_host mmc0: queue request: state=0
[    1.156942][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.157714][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.158575][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64000 CMDR=0x20002352
[    1.159504][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.160044][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.160570][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.161359][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.161887][   T62] mmc_host mmc0: queue request: state=0
[    1.162373][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.163141][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 5
[    1.164016][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002352
[    1.164940][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.166526][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.167073][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.167865][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.168392][   T62] mmc_host mmc0: queue request: state=0
[    1.168878][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.169647][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 4
[    1.170505][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c60000 CMDR=0x20002352
[    1.171288][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.171839][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.172654][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.173201][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.173993][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.174520][   T62] mmc_host mmc0: queue request: state=0
[    1.175005][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.175789][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.176646][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02593c00 CMDR=0x20002352
[    1.177583][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.178122][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.178712][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.179524][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.180165][   T62] mmc_host mmc0: queue request: state=0
[    1.180651][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.181418][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.182274][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01954000 CMDR=0x20002352
[    1.183125][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.183662][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.184210][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.184996][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.185788][   T62] mmc_host mmc0: queue request: state=0
[    1.186276][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.187043][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.187915][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04c00c00 CMDR=0x20002352
[    1.188835][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.189374][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.189899][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.190689][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.191216][   T62] mmc_host mmc0: queue request: state=0
[    1.191717][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.192485][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    1.193345][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04c01000 CMDR=0x20002352
[    1.194288][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.196189][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.196733][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.197527][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.199009][   T91] EXT4-fs (mmcblk0p5): warning: mounting unchecked fs, running e2fsck is recommended
[    1.199980][   T26] mmc_host mmc0: queue request: state=0
[    1.200474][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.201250][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 2
[    1.202114][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00f24c00 CMDR=0x20002352
[    1.202977][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.204061][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.204585][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.205372][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.205899][   T26] mmc_host mmc0: queue request: state=0
[    1.206389][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    1.207170][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.208048][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c00400 CMDR=0x20002759
[    1.208902][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.214168][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.214959][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.215517][   T83] mmc_host mmc0: queue request: state=0
[    1.216006][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    1.216789][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.217843][   T91] EXT4-fs (mmcblk0p5): re-mounted 34fbfe31-1115-4480-9fb4-9e718c293a1f. Quota mode: none.
[    1.223574][   T84] mmc_host mmc0: queue request: state=0
[    1.224081][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.224853][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 17
[    1.225729][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d32c00 CMDR=0x20002352
[    1.226651][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.231179][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.231776][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.232569][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.238501][   T83] mmc_host mmc0: queue request: state=0
[    1.239019][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.239820][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.240684][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9bc00 CMDR=0x20002352
[    1.241484][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.242002][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.242522][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.243305][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.245039][   T62] mmc_host mmc0: queue request: state=0
[    1.245536][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.246307][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.247168][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c52400 CMDR=0x20002352
[    1.248106][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.248646][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.249171][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.249959][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.250489][   T62] mmc_host mmc0: queue request: state=0
[    1.250976][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.251759][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 7
[    1.252620][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c52800 CMDR=0x20002352
[    1.253562][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.254954][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.255519][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.256308][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.256989][   T62] mmc_host mmc0: queue request: state=0
[    1.257487][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.258259][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    1.259123][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c50400 CMDR=0x20002352
[    1.260080][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.260805][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.261345][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.262131][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.291805][   T90] mmc_host mmc0: queue request: state=0
[    1.292323][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.293100][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.293963][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9c400 CMDR=0x20002352
[    1.294841][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.295365][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.295940][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.296726][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.299126][   T83] mmc_host mmc0: queue request: state=0
[    1.299661][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.300438][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.301302][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9cc00 CMDR=0x20002352
[    1.302099][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.302616][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.303159][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.303993][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.304702][   T90] mmc_host mmc0: queue request: state=0
[    1.305193][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.305968][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.306830][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9fc00 CMDR=0x20002352
[    1.307676][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.308198][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.308719][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.309505][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.313848][   T90] mmc_host mmc0: queue request: state=0
[    1.314364][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.315141][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 4
[    1.316031][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d10400 CMDR=0x20002352
[    1.316904][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.317932][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.318457][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.319244][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.321589][   T26] mmc_host mmc0: queue request: state=0
[    1.322103][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.322880][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.323772][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9d000 CMDR=0x20002352
[    1.324636][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.325159][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.325681][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.326467][    C0] dwmmc_rockchip fe320000.mmc: list empty
Starting syslogd: OK
[    1.338891][   T31] mmc_host mmc0: queue request: state=0
[    1.339429][   T31] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.340207][   T31] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.341071][   T31] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9d400 CMDR=0x20002352
[    1.341942][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.342467][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.342989][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.343810][    C0] dwmmc_rockchip fe320000.mmc: list empty
Starting klogd: OK
[    1.358075][   T62] mmc_host mmc0: queue request: state=0
[    1.358578][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.359351][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.360246][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9d800 CMDR=0x20002352
[    1.361049][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.361781][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.362305][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.363089][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.367054][   T84] mmc_host mmc0: queue request: state=0
[    1.367574][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.368347][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.369208][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01960000 CMDR=0x20002352
[    1.370002][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.370536][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.371072][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.371873][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.372537][   T62] mmc_host mmc0: queue request: state=0
[    1.373030][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.373802][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.374662][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01960400 CMDR=0x20002352
[    1.375465][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.375990][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.376511][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.377296][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.377819][   T62] mmc_host mmc0: queue request: state=0
[    1.378307][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.379075][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.379946][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0199cc00 CMDR=0x20002352
[    1.380731][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
Running sysctl: [    1.381252][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.381966][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.382753][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.383440][   T62] mmc_host mmc0: queue request: state=0
[    1.383939][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.384713][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.385574][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01bdac00 CMDR=0x20002352
[    1.386369][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.386899][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.387447][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.388234][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.388910][   T62] mmc_host mmc0: queue request: state=0
[    1.389409][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.390181][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.391041][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c5f800 CMDR=0x20002352
[    1.391925][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.392451][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.392976][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.393760][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.394417][   T62] mmc_host mmc0: queue request: state=0
[    1.394909][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.395700][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.396561][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c5fc00 CMDR=0x20002352
[    1.397428][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.397952][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.398650][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.399460][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.400135][   T62] mmc_host mmc0: queue request: state=0
[    1.400635][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.401408][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    1.402272][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c58400 CMDR=0x20002352
[    1.403059][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.404945][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.405482][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.406279][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.406965][   T62] mmc_host mmc0: queue request: state=0
[    1.407504][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.408277][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.409138][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0254dc00 CMDR=0x20002352
[    1.409996][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.410718][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.411257][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.412054][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.418455][   T26] mmc_host mmc0: queue request: state=0
[    1.418979][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.419790][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.420655][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x01d10000 CMDR=0x20002352
[    1.421528][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.422053][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.422577][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.423363][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.424034][   T26] mmc_host mmc0: queue request: state=0
[    1.424527][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.425302][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 12
[    1.426178][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00ef8c00 CMDR=0x20002352
[    1.427036][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.429762][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.430287][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.431073][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.431693][   T26] mmc_host mmc0: queue request: state=0
[    1.432186][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.432961][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.433824][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x024c1800 CMDR=0x20002352
[    1.434689][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.435215][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.435771][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.436557][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.437085][   T62] mmc_host mmc0: queue request: state=0
[    1.437582][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.438355][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.439217][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da3000 CMDR=0x20002352
[    1.440019][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.440540][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.441067][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.441851][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.442746][   T62] mmc_host mmc0: queue request: state=0
[    1.443242][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.444036][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.444895][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da3800 CMDR=0x20002352
[    1.445757][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.446285][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.446832][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.447628][    C0] dwmmc_rockchip fe320000.mmc: list empty
OK
[    1.452918][  T109] mmc_host mmc0: queue request: state=0
[    1.453431][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.454208][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.455072][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9e400 CMDR=0x20002352
[    1.455978][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.456502][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.457048][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.457846][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    1.469019][  T109] mmc_host mmc0: queue request: state=0
[    1.469533][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.470310][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.471173][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02594000 CMDR=0x20002352
[    1.472138][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.472663][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.473189][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.473976][    C0] dwmmc_rockchip fe320000.mmc: list empty
Initializing random number generator: [    1.479571][   T83] mmc_host mmc0: queue request: state=0
[    1.480092][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.480869][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.481734][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04d80400 CMDR=0x20002352
[    1.482532][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.483050][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.483602][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.484423][    C0] dwmmc_rockchip fe320000.mmc: list empty
OK
Saving random seed: [    1.490921][   T83] mmc_host mmc0: queue request: state=0
[    1.491482][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    1.492260][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    1.493123][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04c00800 CMDR=0x20002352
[    1.493921][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    1.494440][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    1.494975][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    1.495814][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.552018][  T109] mmc_host mmc0: queue request: state=0
[    3.552534][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.553311][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.554176][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x07400400 CMDR=0x20002352
[    3.555045][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.555808][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.556346][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.557142][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.557671][  T109] mmc_host mmc0: queue request: state=0
[    3.558162][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.558937][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.559820][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x06c00400 CMDR=0x20002352
[    3.560681][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.561203][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.561746][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.562542][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.563073][  T109] mmc_host mmc0: queue request: state=0
[    3.563583][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.564359][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.565222][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x06400400 CMDR=0x20002352
[    3.566076][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.566686][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.567205][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.568017][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.568614][  T109] mmc_host mmc0: queue request: state=0
[    3.569107][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.569881][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.570743][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x05c00400 CMDR=0x20002352
[    3.571565][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.572299][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.572824][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.573610][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.574205][  T109] mmc_host mmc0: queue request: state=0
[    3.574698][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.575487][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.576352][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x05440c00 CMDR=0x20002352
[    3.577209][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.577927][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.578465][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.579262][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.579887][  T109] mmc_host mmc0: queue request: state=0
[    3.580379][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.581154][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.582015][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04c00400 CMDR=0x20002352
[    3.582871][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.583393][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.583947][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.584735][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.585330][  T109] mmc_host mmc0: queue request: state=0
[    3.585822][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.586597][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.587483][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04440c00 CMDR=0x20002352
[    3.588340][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.589057][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.589595][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.590392][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    3.590925][  T109] mmc_host mmc0: queue request: state=0
[    3.591438][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    3.592213][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    3.593076][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x03c00400 CMDR=0x20002352
[    3.593932][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    3.594609][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    3.595147][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    3.595945][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.368434][   T83] mmc_host mmc0: queue request: state=0
[    6.368947][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.369730][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.370595][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04c00800 CMDR=0x20002759
[    6.371831][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.372404][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.373204][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.373771][   T83] mmc_host mmc0: queue request: state=0
[    6.374261][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.375047][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.375586][   T83] mmc_host mmc0: queue request: state=0
[    6.376075][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.376857][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.377719][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02594000 CMDR=0x20002759
[    6.378503][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.379026][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.379833][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.380404][   T83] mmc_host mmc0: queue request: state=0
[    6.380892][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.381675][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.382180][   T83] mmc_host mmc0: queue request: state=0
[    6.382666][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.383468][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.384332][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[    6.387427][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.387973][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.388761][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.389296][   T83] mmc_host mmc0: queue request: state=0
[    6.389784][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.390568][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.391075][   T83] mmc_host mmc0: queue request: state=0
[    6.391584][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.392367][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.393229][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c5bc00 CMDR=0x20002759
[    6.394013][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.394536][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.395320][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.395879][   T83] mmc_host mmc0: queue request: state=0
[    6.396368][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.397150][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.397660][   T83] mmc_host mmc0: queue request: state=0
[    6.398147][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.398927][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.399810][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c55c00 CMDR=0x20002759
[    6.400596][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.401120][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.401903][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.402430][   T83] mmc_host mmc0: queue request: state=0
[    6.402917][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.403721][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.404228][   T83] mmc_host mmc0: queue request: state=0
[    6.404714][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.405493][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.406355][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c54800 CMDR=0x20002759
[    6.407139][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.407680][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.408472][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.408999][   T83] mmc_host mmc0: queue request: state=0
[    6.409486][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.410270][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.410775][   T83] mmc_host mmc0: queue request: state=0
[    6.411261][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.412059][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.412922][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c51800 CMDR=0x20002759
[    6.414009][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.414534][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.415320][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.415876][   T83] mmc_host mmc0: queue request: state=0
[    6.416365][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.417150][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.417656][   T83] mmc_host mmc0: queue request: state=0
[    6.418142][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.418922][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.419807][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c50400 CMDR=0x20002759
[    6.420594][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.421117][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.421900][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.422432][   T83] mmc_host mmc0: queue request: state=0
[    6.422920][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.423724][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.424231][   T83] mmc_host mmc0: queue request: state=0
[    6.424717][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.425497][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.426359][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4e000 CMDR=0x20002759
[    6.427143][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.427684][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.428475][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.429002][   T83] mmc_host mmc0: queue request: state=0
[    6.429489][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.430272][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.430778][   T83] mmc_host mmc0: queue request: state=0
[    6.431263][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.432062][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.432924][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4b800 CMDR=0x20002759
[    6.433708][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.434232][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.435014][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.435560][   T83] mmc_host mmc0: queue request: state=0
[    6.436048][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.436832][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.437338][   T83] mmc_host mmc0: queue request: state=0
[    6.437823][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.438603][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.439485][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4a800 CMDR=0x20002759
[    6.440573][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.441100][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.441886][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.442413][   T83] mmc_host mmc0: queue request: state=0
[    6.442900][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.443710][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.444222][   T83] mmc_host mmc0: queue request: state=0
[    6.444709][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.445489][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.446352][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c49000 CMDR=0x20002759
[    6.447135][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.447677][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.448474][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.449010][   T83] mmc_host mmc0: queue request: state=0
[    6.449498][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.450281][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.450787][   T83] mmc_host mmc0: queue request: state=0
[    6.451273][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.452073][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.452937][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c47400 CMDR=0x20002759
[    6.454047][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.454574][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.455359][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.455909][   T83] mmc_host mmc0: queue request: state=0
[    6.456397][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.457181][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.457687][   T83] mmc_host mmc0: queue request: state=0
[    6.458172][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.458952][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.459835][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c46400 CMDR=0x20002759
[    6.460622][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.461145][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.461927][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.462461][   T83] mmc_host mmc0: queue request: state=0
[    6.462949][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.463752][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.464259][   T83] mmc_host mmc0: queue request: state=0
[    6.464745][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.465525][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.466388][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c45c00 CMDR=0x20002759
[    6.467171][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.467715][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.468505][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.469032][   T83] mmc_host mmc0: queue request: state=0
[    6.469519][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.470303][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.470809][   T83] mmc_host mmc0: queue request: state=0
[    6.471294][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.472093][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.472956][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c44000 CMDR=0x20002759
[    6.474018][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.474545][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.475329][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.475868][   T83] mmc_host mmc0: queue request: state=0
[    6.476356][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.477140][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.477646][   T83] mmc_host mmc0: queue request: state=0
[    6.478131][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.478909][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.479791][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c43800 CMDR=0x20002759
[    6.480577][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.481101][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.481887][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.482417][   T83] mmc_host mmc0: queue request: state=0
[    6.482904][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.483708][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.484216][   T83] mmc_host mmc0: queue request: state=0
[    6.484702][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.485482][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.486344][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c42c00 CMDR=0x20002759
[    6.487127][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.487669][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.488460][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.488985][   T83] mmc_host mmc0: queue request: state=0
[    6.489472][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.490254][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.490759][   T83] mmc_host mmc0: queue request: state=0
[    6.491244][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.492044][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.492907][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c42400 CMDR=0x20002759
[    6.493691][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.494213][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.494996][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.495535][   T83] mmc_host mmc0: queue request: state=0
[    6.496024][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.496807][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.497312][   T83] mmc_host mmc0: queue request: state=0
[    6.497797][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    6.498576][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    6.499459][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c00400 CMDR=0x20002759
[    6.500546][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    6.501073][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    6.501860][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    6.502390][   T83] mmc_host mmc0: queue request: state=0
[    6.502878][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    6.503687][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.499602][    C3] random: crng init done
[    7.511164][   T90] mmc_host mmc0: queue request: state=0
[    7.511707][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[    7.512493][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.513360][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04d00400 CMDR=0x20002759
[    7.514157][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.514711][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.515524][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.516082][   T83] mmc_host mmc0: queue request: state=0
[    7.516571][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[    7.517356][    C0] dwmmc_rockchip fe320000.mmc: list empty
OK
[    7.528020][   T26] mmc_host mmc0: queue request: state=0
[    7.528536][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.529314][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.530179][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9ec00 CMDR=0x20002352
[    7.531045][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.531899][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.532454][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.533248][    C0] dwmmc_rockchip fe320000.mmc: list empty
Set permissions on /dev/tee*: [    7.544394][  T109] mmc_host mmc0: queue request: state=0
[    7.544914][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.545691][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.546554][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9c000 CMDR=0x20002352
[    7.547431][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.547971][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.548516][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.549302][    C0] dwmmc_rockchip fe320000.mmc: list empty
OK
Create/set permissions on /data/tee: [    7.569646][   T62] mmc_host mmc0: queue request: state=0
[    7.570149][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.570921][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.571815][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x06c00c00 CMDR=0x20002352
[    7.572743][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.573282][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.573808][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.574596][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.575208][   T62] mmc_host mmc0: queue request: state=0
[    7.575719][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.576492][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 8
[    7.577354][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x06c01000 CMDR=0x20002352
[    7.578282][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.580260][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.580809][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.581602][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.582130][   T84] mmc_host mmc0: queue request: state=0
[    7.582621][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.583437][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.584298][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x06c80c00 CMDR=0x20002352
[    7.585220][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.585759][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.586288][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.587078][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.593749][  T109] mmc_host mmc0: queue request: state=0
[    7.594268][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.595045][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.595949][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x06c81000 CMDR=0x20002352
[    7.596819][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.597344][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.597868][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.598654][    C0] dwmmc_rockchip fe320000.mmc: list empty
OK
Starting tee-supplicant: [    7.611615][  T109] mmc_host mmc0: queue request: state=0
[    7.612136][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.612913][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.613777][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02569c00 CMDR=0x20002352
[    7.614646][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.615381][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.615931][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.616813][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.617464][  T109] mmc_host mmc0: queue request: state=0
[    7.617956][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.618731][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.619625][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0256a000 CMDR=0x20002352
[    7.620485][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.621007][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.621529][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.622315][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.622912][  T109] mmc_host mmc0: queue request: state=0
[    7.623419][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.624195][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    7.625059][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02566c00 CMDR=0x20002352
[    7.625916][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.626896][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.627437][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.628222][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.628950][   T90] mmc_host mmc0: queue request: state=0
[    7.629445][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.630220][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 6
[    7.631086][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0256b000 CMDR=0x20002352
[    7.631961][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.633467][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.633992][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.634778][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.635310][   T84] mmc_host mmc0: queue request: state=0
[    7.635825][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.636598][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.637458][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02570400 CMDR=0x20002352
[    7.638315][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.638840][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.639362][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.640173][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.640770][   T84] mmc_host mmc0: queue request: state=0
[    7.641259][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.642028][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.642885][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02570800 CMDR=0x20002352
[    7.643757][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.644282][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.644817][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.645602][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.646238][   T84] mmc_host mmc0: queue request: state=0
[    7.646725][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.647512][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.648370][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02570c00 CMDR=0x20002352
[    7.649224][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.649748][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.650271][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.651057][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.652244][   T62] mmc_host mmc0: queue request: state=0
[    7.652737][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.653508][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.654369][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0254a400 CMDR=0x20002352
[    7.655224][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.655774][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.656310][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.657095][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.657699][   T62] mmc_host mmc0: queue request: state=0
[    7.658187][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.658956][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.659833][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0254a800 CMDR=0x20002352
[    7.660701][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.661235][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.661760][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.662546][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.663520][   T62] mmc_host mmc0: queue request: state=0
[    7.664009][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.664776][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.665632][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x023ed800 CMDR=0x20002352
[    7.666485][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.667010][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.667571][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.668357][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.668965][   T62] mmc_host mmc0: queue request: state=0
[    7.669452][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.670220][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.671077][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x023edc00 CMDR=0x20002352
[    7.671874][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.672543][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.673065][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.673849][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.674370][   T62] mmc_host mmc0: queue request: state=0
[    7.674856][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.675647][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 3
[    7.676505][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x023ea800 CMDR=0x20002352
[    7.677425][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.678356][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.678895][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.679681][    C0] dwmmc_rockchip fe320000.mmc: list empty
Using device /dev/teepriv0.
[    7.681791][   T62] mmc_host mmc0: queue request: state=0
[    7.682306][   T62] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.683074][   T62] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 2
[    7.683966][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0254ac00 CMDR=0x20002352
[    7.685195][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.685741][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.686341][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.687129][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.688347][   T84] mmc_host mmc0: queue request: state=0
[    7.688847][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.689620][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 2
[    7.690481][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0254c400 CMDR=0x20002352
[    7.691336][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.692070][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.692605][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.693398][    C0] dwmmc_rockchip fe320000.mmc: list empty
D/TC:? 0 tee_ta_init_session_with_context:624 Re-open TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
OK
D/TC:? 0 tee_ta_close_session:529 csess 0x300dff30 id 1
D/TC:? 0 tee_ta_close_session:548 Destroy session
[    7.699231][   T90] mmc_host mmc0: queue request: state=0
[    7.699773][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.700551][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.701414][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00d9f400 CMDR=0x20002352
[    7.702280][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.702802][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.703349][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.704143][    C0] dwmmc_rockchip fe320000.mmc: list empty
Starting network: [    7.717909][   T90] mmc_host mmc0: queue request: state=0
[    7.718428][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.719204][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.720105][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da1000 CMDR=0x20002352
[    7.720977][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.721501][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.722047][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.722844][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.723676][  T109] mmc_host mmc0: queue request: state=0
[    7.724170][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.724945][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.725808][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da2800 CMDR=0x20002352
[    7.726669][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.727192][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.727760][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.728547][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.737251][   T90] mmc_host mmc0: queue request: state=0
[    7.737771][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.738548][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.739460][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da1c00 CMDR=0x20002352
[    7.740333][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.741425][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.741963][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.742760][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.744165][   T90] mmc_host mmc0: queue request: state=0
[    7.744668][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.745444][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.746309][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da2000 CMDR=0x20002352
[    7.747171][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.747726][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.748268][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.749053][    C0] dwmmc_rockchip fe320000.mmc: list empty
[    7.779911][   T90] mmc_host mmc0: queue request: state=0
[    7.780432][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.781209][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.782074][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da2400 CMDR=0x20002352
[    7.782955][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.783478][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.784048][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.784834][    C0] dwmmc_rockchip fe320000.mmc: list empty
OK

[    7.893083][   T84] mmc_host mmc0: queue request: state=0
[    7.893584][   T84] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
[    7.894357][   T84] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[    7.895219][   T84] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00da0800 CMDR=0x20002352
[    7.896211][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
[    7.896754][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[    7.897308][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[    7.898105][    C0] dwmmc_rockchip fe320000.mmc: list empty
Welcome to Buildroot, type root or test to login
buildroot login: [   10.465246][   T73] platform ff320000.syscon:io-domains: deferred probe pending
[   10.465913][   T73] platform ff770000.syscon:io-domains: deferred probe pending
[   10.466562][   T73] platform cpufreq-dt: deferred probe pending
[   10.467090][   T73] platform sdio-pwrseq: deferred probe pending
[   11.488503][   T90] mmc_host mmc0: queue request: state=0
[   11.489022][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.489805][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.490671][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x06c00c00 CMDR=0x20002759
[   11.491572][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.492109][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.492972][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.493579][   T90] mmc_host mmc0: queue request: state=0
[   11.494073][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.494932][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.495579][   T90] mmc_host mmc0: queue request: state=0
[   11.496072][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.496854][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.497719][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x04c00400 CMDR=0x20002759
[   11.512541][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.513137][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.513929][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.514566][   T90] mmc_host mmc0: queue request: state=0
[   11.515060][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.515946][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.516552][   T90] mmc_host mmc0: queue request: state=0
[   11.517044][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.517828][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.518692][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x02594000 CMDR=0x20002759
[   11.519563][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.520094][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.520878][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.521476][   T90] mmc_host mmc0: queue request: state=0
[   11.521969][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.522824][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.523361][   T90] mmc_host mmc0: queue request: state=0
[   11.523873][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.524656][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.525520][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[   11.527332][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.527867][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.528652][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.529250][   T90] mmc_host mmc0: queue request: state=0
[   11.529743][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.530598][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.531137][   T90] mmc_host mmc0: queue request: state=0
[   11.531651][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.532435][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.533299][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c5f800 CMDR=0x20002759
[   11.534152][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.534696][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.535482][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.536080][   T90] mmc_host mmc0: queue request: state=0
[   11.536573][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.537429][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.538040][   T90] mmc_host mmc0: queue request: state=0
[   11.538532][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.539314][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.540217][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c5e800 CMDR=0x20002759
[   11.541072][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.541617][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.542402][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.542996][   T90] mmc_host mmc0: queue request: state=0
[   11.543526][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.544384][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.544995][   T90] mmc_host mmc0: queue request: state=0
[   11.545488][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.546270][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.547133][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c59400 CMDR=0x20002759
[   11.547993][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.548534][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.549318][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.549915][   T90] mmc_host mmc0: queue request: state=0
[   11.550408][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.551263][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.551875][   T90] mmc_host mmc0: queue request: state=0
[   11.552369][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.553149][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.554011][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c53800 CMDR=0x20002759
[   11.554863][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.555408][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.556193][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.556790][   T90] mmc_host mmc0: queue request: state=0
[   11.557283][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.558138][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.558676][   T90] mmc_host mmc0: queue request: state=0
[   11.559166][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.559977][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.560842][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c51800 CMDR=0x20002759
[   11.561695][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.562240][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.563065][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.563675][   T90] mmc_host mmc0: queue request: state=0
[   11.564168][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.565024][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.565635][   T90] mmc_host mmc0: queue request: state=0
[   11.566127][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.566908][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.567810][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4f800 CMDR=0x20002759
[   11.568898][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.569439][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.570224][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.570818][   T90] mmc_host mmc0: queue request: state=0
[   11.571310][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.572185][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.572786][   T90] mmc_host mmc0: queue request: state=0
[   11.573280][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.574061][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.574924][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4f000 CMDR=0x20002759
[   11.575795][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.576325][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.577110][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.577708][   T90] mmc_host mmc0: queue request: state=0
[   11.578201][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.579056][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.579666][   T90] mmc_host mmc0: queue request: state=0
[   11.580160][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.580942][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.581806][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4e000 CMDR=0x20002759
[   11.582657][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.583201][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.583987][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.584584][   T90] mmc_host mmc0: queue request: state=0
[   11.585077][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.585933][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.586545][   T90] mmc_host mmc0: queue request: state=0
[   11.587038][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.587860][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.588725][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4b800 CMDR=0x20002759
[   11.589577][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.590122][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.590908][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.591496][   T90] mmc_host mmc0: queue request: state=0
[   11.591989][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.592845][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.593456][   T90] mmc_host mmc0: queue request: state=0
[   11.593949][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.594731][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.595631][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c4a800 CMDR=0x20002759
[   11.596718][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.597258][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.598044][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.598639][   T90] mmc_host mmc0: queue request: state=0
[   11.599131][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.600006][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.600607][   T90] mmc_host mmc0: queue request: state=0
[   11.601101][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.601883][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 2
[   11.602747][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c47800 CMDR=0x20002759
[   11.604161][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.604756][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.605548][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.606186][   T90] mmc_host mmc0: queue request: state=0
[   11.606681][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.607538][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.608141][   T90] mmc_host mmc0: queue request: state=0
[   11.608635][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.609417][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.610282][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c45400 CMDR=0x20002759
[   11.611410][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.611944][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.612730][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.613328][   T90] mmc_host mmc0: queue request: state=0
[   11.613820][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.614676][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.615294][   T90] mmc_host mmc0: queue request: state=0
[   11.615803][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.616658][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.617420][   T90] mmc_host mmc0: queue request: state=0
[   11.617912][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.618767][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.619565][   T90] mmc_host mmc0: queue request: state=0
[   11.620054][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.620910][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.622057][   T90] mmc_host mmc0: queue request: state=0
[   11.622550][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.623435][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.624037][   T90] mmc_host mmc0: queue request: state=0
[   11.624530][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.625313][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.626177][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c44c00 CMDR=0x20002759
[   11.627029][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.627589][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.628388][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.628987][   T90] mmc_host mmc0: queue request: state=0
[   11.629481][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.630335][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.630862][   T90] mmc_host mmc0: queue request: state=0
[   11.631350][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.632155][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.633019][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c44400 CMDR=0x20002759
[   11.633870][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.634402][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.635188][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.635795][   T90] mmc_host mmc0: queue request: state=0
[   11.636289][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.637144][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.637765][   T90] mmc_host mmc0: queue request: state=0
[   11.638257][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.639040][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.639925][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c42400 CMDR=0x20002759
[   11.641013][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.641552][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.642338][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.642932][   T90] mmc_host mmc0: queue request: state=0
[   11.643461][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.644318][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.644939][   T90] mmc_host mmc0: queue request: state=0
[   11.645431][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   11.646213][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   11.647075][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c00800 CMDR=0x20002759
[   11.647934][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   11.648474][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   11.649275][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   11.649807][   T83] mmc_host mmc0: queue request: state=0
[   11.650294][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   11.651078][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   16.608017][   T90] mmc_host mmc0: queue request: state=0
[   16.608536][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   16.609321][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   16.610186][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[   16.611048][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   16.611599][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   16.612409][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   16.612942][   T83] mmc_host mmc0: queue request: state=0
[   16.613429][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   16.614213][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   21.728019][   T90] mmc_host mmc0: queue request: state=0
[   21.728537][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   21.729320][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   21.730186][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[   21.731049][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   21.731599][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   21.732408][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   21.732939][   T83] mmc_host mmc0: queue request: state=0
[   21.733427][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   21.734211][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   21.734802][   T83] mmc_host mmc0: queue request: state=0
[   21.735289][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   21.736107][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   21.736776][   T83] mmc_host mmc0: queue request: state=0
[   21.737265][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   21.738050][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   21.738828][   T83] mmc_host mmc0: queue request: state=0
[   21.739316][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   21.740125][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   26.848022][   T26] mmc_host mmc0: queue request: state=0
[   26.848540][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   26.849323][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   26.850189][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[   26.851050][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   26.851878][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   26.852683][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   26.853242][   T83] mmc_host mmc0: queue request: state=0
[   26.853732][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   26.854517][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   26.855108][   T83] mmc_host mmc0: queue request: state=0
[   26.855639][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   26.856450][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   31.968007][   T90] mmc_host mmc0: queue request: state=0
[   31.968526][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   31.969310][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   31.970175][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[   31.971038][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   31.971576][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   31.972375][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   31.972935][   T83] mmc_host mmc0: queue request: state=0
[   31.973425][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   31.974209][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   62.688021][   T90] mmc_host mmc0: queue request: state=0
[   62.688541][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   62.689324][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   62.690188][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[   62.691043][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   62.691582][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   62.692381][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   62.692940][   T83] mmc_host mmc0: queue request: state=0
[   62.693430][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   62.694215][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   93.408012][   T90] mmc_host mmc0: queue request: state=0
[   93.408531][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[   93.409316][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[   93.410180][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[   93.411043][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[   93.411582][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[   93.412379][    C0] dwmmc_rockchip fe320000.mmc: list empty
[   93.412937][   T83] mmc_host mmc0: queue request: state=0
[   93.413426][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[   93.414210][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  124.128020][   T83] mmc_host mmc0: queue request: state=0
[  124.128538][   T83] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  124.129323][   T83] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  124.130189][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  124.130973][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  124.131560][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  124.132362][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  124.132884][   T83] mmc_host mmc0: queue request: state=0
[  124.133371][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  124.134154][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  154.847962][  T109] mmc_host mmc0: queue request: state=0
[  154.848481][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  154.849266][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  154.850131][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  154.850995][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  154.851533][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  154.852333][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  154.852892][   T83] mmc_host mmc0: queue request: state=0
[  154.853381][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  154.854167][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  185.567964][  T109] mmc_host mmc0: queue request: state=0
[  185.568482][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  185.569267][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  185.570132][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  185.570994][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  185.571532][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  185.572333][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  185.572894][   T83] mmc_host mmc0: queue request: state=0
[  185.573383][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  185.574168][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  216.287955][  T109] mmc_host mmc0: queue request: state=0
[  216.288472][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  216.289257][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  216.290123][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  216.290988][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  216.291526][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  216.292326][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  216.292885][   T83] mmc_host mmc0: queue request: state=0
[  216.293375][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  216.294159][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  247.007950][  T109] mmc_host mmc0: queue request: state=0
[  247.008468][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  247.009253][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  247.010118][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  247.010983][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  247.011521][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  247.012322][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  247.012882][   T83] mmc_host mmc0: queue request: state=0
[  247.013371][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  247.014156][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  277.727949][  T109] mmc_host mmc0: queue request: state=0
[  277.728468][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  277.729253][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  277.730119][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  277.730984][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  277.731522][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  277.732323][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  277.732884][   T83] mmc_host mmc0: queue request: state=0
[  277.733374][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  277.734158][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  308.447955][  T109] mmc_host mmc0: queue request: state=0
[  308.448473][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  308.449258][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  308.450122][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  308.450987][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  308.451526][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  308.452326][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  308.452885][   T83] mmc_host mmc0: queue request: state=0
[  308.453375][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  308.454160][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  339.167947][  T109] mmc_host mmc0: queue request: state=0
[  339.168466][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  339.169251][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  339.170117][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  339.170982][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  339.171521][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  339.172320][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  339.172879][   T83] mmc_host mmc0: queue request: state=0
[  339.173369][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  339.174153][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  369.887952][  T109] mmc_host mmc0: queue request: state=0
[  369.888471][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  369.889255][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  369.890121][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  369.890987][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  369.891525][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  369.892326][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  369.892886][   T83] mmc_host mmc0: queue request: state=0
[  369.893376][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  369.894160][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  400.607954][  T109] mmc_host mmc0: queue request: state=0
[  400.608472][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  400.609258][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  400.610123][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  400.610988][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  400.611532][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  400.612329][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  400.612885][   T83] mmc_host mmc0: queue request: state=0
[  400.613375][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  400.614159][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  431.327947][  T109] mmc_host mmc0: queue request: state=0
[  431.328467][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  431.329251][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  431.330117][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  431.330982][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  431.331519][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  431.332318][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  431.332880][   T83] mmc_host mmc0: queue request: state=0
[  431.333370][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  431.334154][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  462.048021][   T26] mmc_host mmc0: queue request: state=0
[  462.048540][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  462.049324][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  462.050190][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  462.051051][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  462.051594][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  462.052393][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  462.052959][   T83] mmc_host mmc0: queue request: state=0
[  462.053449][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  462.054233][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  492.768016][   T90] mmc_host mmc0: queue request: state=0
[  492.768534][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  492.769319][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  492.770185][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  492.771046][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  492.771596][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  492.772459][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  492.772991][   T83] mmc_host mmc0: queue request: state=0
[  492.773478][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  492.774262][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  523.487971][  T109] mmc_host mmc0: queue request: state=0
[  523.488490][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  523.489275][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  523.490140][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  523.491003][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  523.491552][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  523.492363][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  523.492896][   T83] mmc_host mmc0: queue request: state=0
[  523.493383][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  523.494167][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  554.208021][  T109] mmc_host mmc0: queue request: state=0
[  554.208538][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  554.209323][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  554.210188][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  554.211049][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  554.211599][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  554.212409][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  554.212943][   T83] mmc_host mmc0: queue request: state=0
[  554.213430][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  554.214214][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  584.927945][  T109] mmc_host mmc0: queue request: state=0
[  584.928463][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  584.929247][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  584.930113][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  584.930977][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  584.931532][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  584.932342][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  584.932875][   T83] mmc_host mmc0: queue request: state=0
[  584.933363][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  584.934146][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  615.647946][   T26] mmc_host mmc0: queue request: state=0
[  615.648463][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  615.649247][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  615.650113][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  615.650977][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  615.651531][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  615.652341][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  615.652875][   T83] mmc_host mmc0: queue request: state=0
[  615.653362][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  615.654147][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  646.368019][   T26] mmc_host mmc0: queue request: state=0
[  646.368537][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  646.369322][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  646.370186][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  646.371047][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  646.371597][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  646.372406][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  646.372939][   T83] mmc_host mmc0: queue request: state=0
[  646.373427][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  646.374211][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  677.088020][   T26] mmc_host mmc0: queue request: state=0
[  677.088538][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  677.089323][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  677.090188][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  677.091050][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  677.091601][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  677.092464][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  677.092997][   T83] mmc_host mmc0: queue request: state=0
[  677.093484][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  677.094268][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  707.808011][   T90] mmc_host mmc0: queue request: state=0
[  707.808530][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  707.809314][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  707.810180][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  707.811043][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  707.811594][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  707.812405][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  707.812937][   T83] mmc_host mmc0: queue request: state=0
[  707.813425][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  707.814209][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  738.528026][  T109] mmc_host mmc0: queue request: state=0
[  738.528542][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  738.529328][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  738.530194][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  738.531055][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  738.531607][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  738.532418][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  738.532950][   T83] mmc_host mmc0: queue request: state=0
[  738.533438][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  738.534222][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  769.247946][   T26] mmc_host mmc0: queue request: state=0
[  769.248465][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  769.249250][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  769.250116][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  769.250980][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  769.251532][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  769.252318][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  769.252863][   T83] mmc_host mmc0: queue request: state=0
[  769.253351][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  769.254135][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  799.967977][  T109] mmc_host mmc0: queue request: state=0
[  799.968495][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  799.969280][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  799.970146][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  799.971008][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  799.971560][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  799.972370][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  799.972903][   T83] mmc_host mmc0: queue request: state=0
[  799.973391][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  799.974175][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  830.688020][   T90] mmc_host mmc0: queue request: state=0
[  830.688539][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  830.689323][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  830.690189][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  830.691050][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  830.691601][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  830.692411][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  830.692943][   T83] mmc_host mmc0: queue request: state=0
[  830.693431][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  830.694215][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  861.408011][   T90] mmc_host mmc0: queue request: state=0
[  861.408531][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  861.409315][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  861.410181][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  861.411043][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  861.411594][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  861.412404][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  861.412936][   T83] mmc_host mmc0: queue request: state=0
[  861.413423][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  861.414207][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  861.414798][   T83] mmc_host mmc0: queue request: state=0
[  861.415285][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  861.416105][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  861.416773][   T83] mmc_host mmc0: queue request: state=0
[  861.417262][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  861.418046][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  861.418824][   T83] mmc_host mmc0: queue request: state=0
[  861.419312][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  861.420117][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  892.128017][  T109] mmc_host mmc0: queue request: state=0
[  892.128536][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  892.129319][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  892.130186][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  892.131048][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  892.131591][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  892.132390][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  892.132952][   T83] mmc_host mmc0: queue request: state=0
[  892.133440][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  892.134225][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  892.134815][   T83] mmc_host mmc0: queue request: state=0
[  892.135303][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  892.136148][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  892.136802][   T83] mmc_host mmc0: queue request: state=0
[  892.137290][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  892.138074][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  922.847946][   T26] mmc_host mmc0: queue request: state=0
[  922.848464][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  922.849248][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  922.850114][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  922.850978][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  922.851516][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  922.852317][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  922.852873][   T83] mmc_host mmc0: queue request: state=0
[  922.853362][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  922.854147][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  953.567946][   T26] mmc_host mmc0: queue request: state=0
[  953.568464][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  953.569249][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  953.570115][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  953.570979][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  953.571518][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  953.572318][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  953.572875][   T83] mmc_host mmc0: queue request: state=0
[  953.573364][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  953.574146][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  984.287962][  T109] mmc_host mmc0: queue request: state=0
[  984.288480][  T109] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[  984.289265][  T109] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[  984.290129][  T109] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[  984.290991][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[  984.291535][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[  984.292335][    C0] dwmmc_rockchip fe320000.mmc: list empty
[  984.292896][   T83] mmc_host mmc0: queue request: state=0
[  984.293386][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[  984.294170][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1015.008005][   T90] mmc_host mmc0: queue request: state=0
[ 1015.008523][   T90] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[ 1015.009309][   T90] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[ 1015.010175][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[ 1015.011038][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[ 1015.011583][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[ 1015.012381][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1015.012944][   T83] mmc_host mmc0: queue request: state=0
[ 1015.013433][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[ 1015.014217][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1045.728016][   T26] mmc_host mmc0: queue request: state=0
[ 1045.728534][   T26] dwmmc_rockchip fe320000.mmc: timeout_ns: 2400000000 => TMOUT[31:8]: 0xffffff
[ 1045.729319][   T26] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1226000 sg_len: 1
[ 1045.730183][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00c64400 CMDR=0x20002759
[ 1045.731044][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
[ 1045.731587][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x2000414c
[ 1045.732386][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1045.732949][   T83] mmc_host mmc0: queue request: state=0
[ 1045.733438][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[ 1045.734223][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1045.734813][   T83] mmc_host mmc0: queue request: state=0
[ 1045.735301][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[ 1045.736132][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1045.736798][   T83] mmc_host mmc0: queue request: state=0
[ 1045.737287][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[ 1045.738072][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1045.738849][   T83] mmc_host mmc0: queue request: state=0
[ 1045.739336][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[ 1045.740142][    C0] dwmmc_rockchip fe320000.mmc: list empty
[ 1045.741176][   T83] mmc_host mmc0: queue request: state=0
[ 1045.741663][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xe6240000 CMDR=0x2000014d
[ 1045.742447][    C0] dwmmc_rockchip fe320000.mmc: list empty
