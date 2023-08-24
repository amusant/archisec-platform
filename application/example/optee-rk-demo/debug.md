▒▒ ▒▒g'▒bfb@cG#cf▒g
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
771 bytes read in 7 ms (107.4 KiB/s)
## Executing script at a2080000
boot.scr
.. Looking for /boot/Image in mmc 1:5
.. Found
.. Loading kernel
23519744 bytes read in 1212 ms (18.5 MiB/s)
.. Loading DTB: mmc 1:5 /boot/rk3399-rock-pi-4b.dtb
58728 bytes read in 12 ms (4.7 MiB/s)
.. Booting kernel
## Flattened Device Tree blob at 01f00000
   Booting using the fdt blob at 0x1f00000
   Loading Device Tree to 00000000f1f44000, end 00000000f1f55567 ... OK

Starting kernel ...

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
[    0.000000] Booting Linux on physical CPU 0x0000000000 [0x410fd034]
[    0.000000] Linux version 6.2.0-rc3 (forcioli@kronos) (aarch64-linux-gnu-gcc (Arm GNU Toolchain 11.3.Rel1) 11.3.1 20220712, GNU ld (Arm GNU Toolchain 11.3.Rel1) 2.38.20220708) #1 SMP PREEMPT Tue Aug 22 19:29:56 CEST 2023
[    0.000000] Machine model: Radxa ROCK Pi 4B
[    0.000000] efi: UEFI not found.
[    0.000000] NUMA: No NUMA configuration found
[    0.000000] NUMA: Faking a node at [mem 0x0000000000200000-0x00000000f7ffffff]
[    0.000000] NUMA: NODE_DATA [mem 0xf77f0a00-0xf77f2fff]
[    0.000000] Zone ranges:
[    0.000000]   DMA      [mem 0x0000000000200000-0x00000000f7ffffff]
[    0.000000]   DMA32    empty
[    0.000000]   Normal   empty
[    0.000000] Movable zone start for each node
[    0.000000] Early memory node ranges
[    0.000000]   node   0: [mem 0x0000000000200000-0x000000002fffffff]
[    0.000000]   node   0: [mem 0x0000000030000000-0x00000000323fffff]
[    0.000000]   node   0: [mem 0x0000000032400000-0x00000000f7ffffff]
[    0.000000] Initmem setup node 0 [mem 0x0000000000200000-0x00000000f7ffffff]
[    0.000000] On node 0, zone DMA: 512 pages in unavailable ranges
[    0.000000] cma: Reserved 32 MiB at 0x00000000efe00000
[    0.000000] psci: probing for conduit method from DT.
[    0.000000] psci: PSCIv1.1 detected in firmware.
[    0.000000] psci: Using standard PSCI v0.2 function IDs
[    0.000000] psci: Trusted OS migration not required
[    0.000000] psci: SMC Calling Convention v1.2
[    0.000000] percpu: Embedded 20 pages/cpu s44264 r8192 d29464 u81920
[    0.000000] pcpu-alloc: s44264 r8192 d29464 u81920 alloc=20*4096
[    0.000000] pcpu-alloc: [0] 0 [0] 1 [0] 2 [0] 3 [0] 4 [0] 5
[    0.000000] Detected VIPT I-cache on CPU0
[    0.000000] CPU features: detected: GIC system register CPU interface
[    0.000000] CPU features: detected: ARM erratum 845719
[    0.000000] alternatives: applying boot alternatives
[    0.000000] Fallback order for Node 0: 0
[    0.000000] Built 1 zonelists, mobility grouping on.  Total pages: 999432
[    0.000000] Policy zone: DMA
[    0.000000] Kernel command line: console=ttyS2,1500000 root=PARTUUID=17d61bff-8fdc-4089-b675-9be21b9f6ac7 loglevel=6 rootwait debug
[    0.000000] Dentry cache hash table entries: 524288 (order: 10, 4194304 bytes, linear)
[    0.000000] Inode-cache hash table entries: 262144 (order: 9, 2097152 bytes, linear)
[    0.000000] mem auto-init: stack:off, heap alloc:off, heap free:off
[    0.000000] Memory: 3889576K/4061184K available (13568K kernel code, 1400K rwdata, 4824K rodata, 3008K init, 537K bss, 138840K reserved, 32768K cma-reserved)
[    0.000000] SLUB: HWalign=64, Order=0-3, MinObjects=0, CPUs=6, Nodes=1
[    0.000000] rcu: Preemptible hierarchical RCU implementation.
[    0.000000] rcu:     RCU event tracing is enabled.
[    0.000000] rcu:     RCU restricting CPUs from NR_CPUS=256 to nr_cpu_ids=6.
[    0.000000]  Trampoline variant of Tasks RCU enabled.
[    0.000000]  Tracing variant of Tasks RCU enabled.
[    0.000000] rcu: RCU calculated value of scheduler-enlistment delay is 25 jiffies.
[    0.000000] rcu: Adjusting geometry for rcu_fanout_leaf=16, nr_cpu_ids=6
[    0.000000] NR_IRQS: 64, nr_irqs: 64, preallocated irqs: 0
[    0.000000] GICv3: GIC: Using split EOI/Deactivate mode
[    0.000000] GICv3: 256 SPIs implemented
[    0.000000] GICv3: 0 Extended SPIs implemented
[    0.000000] Root IRQ handler: gic_handle_irq
[    0.000000] GICv3: GICv3 features: 16 PPIs
[    0.000000] GICv3: CPU0: found redistributor 0 region 0:0x00000000fef00000
[    0.000000] ITS [mem 0xfee20000-0xfee3ffff]
[    0.000000] ITS@0x00000000fee20000: allocated 65536 Devices @480000 (flat, esz 8, psz 64K, shr 0)
[    0.000000] ITS: using cache flushing for cmd queue
[    0.000000] GICv3: using LPI property table @0x0000000000440000
[    0.000000] GIC: using cache flushing for LPI property table
[    0.000000] GICv3: CPU0: using allocated LPI pending table @0x0000000000450000
[    0.000000] GICv3: GIC: PPI partition interrupt-partition-0[0] { /cpus/cpu@0[0] /cpus/cpu@1[1] /cpus/cpu@2[2] /cpus/cpu@3[3] }
[    0.000000] GICv3: GIC: PPI partition interrupt-partition-1[1] { /cpus/cpu@100[4] /cpus/cpu@101[5] }
[    0.000000] rcu: srcu_init: Setting srcu_struct sizes based on contention.
[    0.000000] arch_timer: cp15 timer(s) running at 24.00MHz (phys).
[    0.000000] clocksource: arch_sys_counter: mask: 0xffffffffffffff max_cycles: 0x588fe9dc0, max_idle_ns: 440795202592 ns
[    0.000001] sched_clock: 56 bits at 24MHz, resolution 41ns, wraps every 4398046511097ns
[    0.001232] Console: colour dummy device 80x25
[    0.001349] Calibrating delay loop (skipped), value calculated using timer frequency.. 48.00 BogoMIPS (lpj=96000)
[    0.001370] pid_max: default: 32768 minimum: 301
[    0.001476] LSM: initializing lsm=capability,integrity
[    0.001641] Mount-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.001676] Mountpoint-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.003326] cacheinfo: Unable to detect cache hierarchy for CPU 0
[    0.004373] cblist_init_generic: Setting adjustable number of callback queues.
[    0.004389] cblist_init_generic: Setting shift to 3 and lim to 1.
[    0.004521] cblist_init_generic: Setting shift to 3 and lim to 1.
[    0.004811] rcu: Hierarchical SRCU implementation.
[    0.004818] rcu:     Max phase no-delay instances is 1000.
[    0.005232] Platform MSI: interrupt-controller@fee20000 domain created
[    0.005664] PCI/MSI: /interrupt-controller@fee00000/interrupt-controller@fee20000 domain created
[    0.008033] EFI services will not be available.
[    0.008585] smp: Bringing up secondary CPUs ...
[    0.010187] Detected VIPT I-cache on CPU1
[    0.010299] cacheinfo: Unable to detect cache hierarchy for CPU 1
[    0.010318] GICv3: CPU1: found redistributor 1 region 0:0x00000000fef20000
[    0.010341] GICv3: CPU1: using allocated LPI pending table @0x0000000000460000
[    0.010404] CPU1: Booted secondary processor 0x0000000001 [0x410fd034]
[    0.012098] Detected VIPT I-cache on CPU2
[    0.012193] cacheinfo: Unable to detect cache hierarchy for CPU 2
[    0.012209] GICv3: CPU2: found redistributor 2 region 0:0x00000000fef40000
[    0.012229] GICv3: CPU2: using allocated LPI pending table @0x0000000000470000
[    0.012272] CPU2: Booted secondary processor 0x0000000002 [0x410fd034]
[    0.013836] Detected VIPT I-cache on CPU3
[    0.013935] cacheinfo: Unable to detect cache hierarchy for CPU 3
[    0.013951] GICv3: CPU3: found redistributor 3 region 0:0x00000000fef60000
[    0.013970] GICv3: CPU3: using allocated LPI pending table @0x0000000000500000
[    0.014010] CPU3: Booted secondary processor 0x0000000003 [0x410fd034]
[    0.017080] CPU features: detected: Spectre-v2
[    0.017093] CPU features: detected: Spectre-v3a
[    0.017102] CPU features: detected: Spectre-BHB
[    0.017113] CPU features: detected: ARM erratum 1742098
[    0.017120] CPU features: detected: ARM errata 1165522, 1319367, or 1530923
[    0.017126] Detected PIPT I-cache on CPU4
[    0.017219] cacheinfo: Unable to detect cache hierarchy for CPU 4
[    0.017235] GICv3: CPU4: found redistributor 100 region 0:0x00000000fef80000
[    0.017253] GICv3: CPU4: using allocated LPI pending table @0x0000000000510000
[    0.017293] CPU4: Booted secondary processor 0x0000000100 [0x410fd082]
[    0.020353] Detected PIPT I-cache on CPU5
[    0.020435] cacheinfo: Unable to detect cache hierarchy for CPU 5
[    0.020449] GICv3: CPU5: found redistributor 101 region 0:0x00000000fefa0000
[    0.020466] GICv3: CPU5: using allocated LPI pending table @0x0000000000520000
[    0.020499] CPU5: Booted secondary processor 0x0000000101 [0x410fd082]
[    0.020615] smp: Brought up 1 node, 6 CPUs
[    0.020631] SMP: Total of 6 processors activated.
[    0.020640] CPU features: detected: 32-bit EL0 Support
[    0.020645] CPU features: detected: 32-bit EL1 Support
[    0.020653] CPU features: detected: CRC32 instructions
[    0.020779] CPU: All CPU(s) started at EL2
[    0.020813] alternatives: applying system-wide alternatives
[    0.024487] devtmpfs: initialized
[    0.036896] clocksource: jiffies: mask: 0xffffffff max_cycles: 0xffffffff, max_idle_ns: 7645041785100000 ns
[    0.036927] futex hash table entries: 2048 (order: 5, 131072 bytes, linear)
[    0.037851] pinctrl core: initialized pinctrl subsystem
[    0.038434] DMI not present or invalid.
[    0.039160] NET: Registered PF_NETLINK/PF_ROUTE protocol family
[    0.040735] DMA: preallocated 512 KiB GFP_KERNEL pool for atomic allocations
[    0.041167] DMA: preallocated 512 KiB GFP_KERNEL|GFP_DMA pool for atomic allocations
[    0.041512] DMA: preallocated 512 KiB GFP_KERNEL|GFP_DMA32 pool for atomic allocations
[    0.041570] audit: initializing netlink subsys (disabled)
[    0.041774] audit: type=2000 audit(0.040:1): state=initialized audit_enabled=0 res=1
[    0.042875] thermal_sys: Registered thermal governor 'step_wise'
[    0.042884] thermal_sys: Registered thermal governor 'power_allocat Flexfile Layout Driver Registering...
[    0.112485] 9p: Installing v9fs 9p2000 file system support
[    0.176030] Key type asymmetric registered
[    0.176038] Asymmetric key parser 'x509' registered
[    0.176104] Block layer SCSI generic (bsg) driver version 0.4 loaded (major 246)
[    0.176113] io scheduler mq-deadline registered
[    0.176120] io scheduler kyber registered
[    0.185153] EINJ: ACPI disabled.
[    0.194348] Serial: 8250/16550 driver, 4 ports, IRQ sharing enabled
[    0.196467] ff180000.serial: ttyS0 at MMIO 0xff180000 (irq = 33, base_baud = 1500000) is a 16550A
[    0.196619] serial serial0: tty port ttyS0 registered
[    0.197551] ff1a0000.serial: ttyS2 at MMIO 0xff1a0000 (irq = 34, base_baud = 1500000) is a 16550A
[    0.197727] printk: console [ttyS2] enabled
[    0.318004] cacheinfo: Unable to detect cache hierarchy for CPU 0
[    0.325053] loop: module loaded
[    0.326342] m
                [    0.332093] tun: Universal TUN/TAP device driver, 1.6
[    0.333499] thunder_xcv, ver 1.0
[    0.333814] thunder_bgx, ver 1.0
[    0.334125] nicpf, ver 1.0
[    0.335111] hns3: Hisilicon Ethernet Network Driver for Hip08 Family - version
[    0.335749] hns3: Copyright (c) 2017 Huawei Corporation.
[    0.336259] hclge is initializing
[    0.336601] e1000: Intel(R) PRO/1000 Network Driver
[    0.337035] e1000: Copyright (c) 1999-2006 Intel Corporation.
[    0.337566] e1000e: Intel(R) PRO/1000 N
                                          [    0.345988] usbcore: registered new interface driver usb-storage
[    0.349256] i2c_dev: i2c /dev entries driver
[    0.350476] i2c 1-0011: Fixing up cyclic dependency with ff880000.i2s
[    0.354551] fan53555-regulator 0-0040: FAN53555 Option[8] Rev[1] Detected!
[    0.357345] fan53555-regulator 0-0041: FAN53555 Option[8] Rev[1] Detected!
[    0.361764] dw_wdt ff848000.watchdog: No valid TOPs array specified
[    0.362866] ghes_edac: GHES probing device list is empty
[    0.364861] sdhci: Secure Digital Host Controller Interface driver
[    0.365876] sdhci: Copyright(c) Pierre Ossman
[    0.367132] Synopsys Designware Multimedia Card Interface Driver
[    0.368866] sdhci-pltfm: SDHCI platform and OF driver helper
[    0.369646] dwmmc_rockchip fe310000.mmc: IDMAC supports 32-bit address mode.
[    0.369925] dwmmc_rockchip fe320000.mmc: IDMAC supports 32-bit address mode.
[    0.370338] dwmmc_rockchip fe310000.mmc: Using internal DMA controller.
[    0.370922] dwmmc_rockchip fe320000.mmc: Using internal DMA controller.
[    0.371492] dwmmc_rockchip fe310000.mmc: Version ID is 270a
[    0.371785] mmc1: CQHCI version 5.10
[    0.372070] dwmmc_rockchip fe320000.mmc: Version ID is 270a
[    0.372658] dwmmc_rockchip fe310000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.372961] dwmmc_rockchip fe320000.mmc: DW MMC controller at irq 47,32 bit host data width,256 deep fifo
[    0.375273] ledtrig-cpu: registered to indicate activity on CPUs
[    0.375365] dwmmc_rockchip fe320000.mmc: Got CD GPIO
[    0.376504] SMCCC: SOC_ID: ARCH_SOC_ID not implemented, skipping ....
[    0.377498] usbcore: registered new interface driver usbhid
[    0.377993] usbhid: USB HID core driver
[    0.381040] optee: probing for conduit method.
I/TC: Reserved shared memory is enabled
I/TC: Dynamic shared memory is disabled
I/TC: Normal World virtualization support is disabled
I/TC: Asynchronous notifications are disabled
D/TC:? 0 tee_ta_init_pseudo_ta_session:296 Lookup pseudo TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
D/TC:? 0 tee_ta_init_pseudo_ta_session:309 Open device.pta
D/TC:? 0 tee_ta_init_pseudo_ta_session:326 device.pta : 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
D/TC:? 0 tee_ta_close_session:529 csess 0x300e0050 id 1
D/TC:? 0 tee_ta_close_session:548 Destroy session
[    0.381464] optee: revision 3.21 (e8abbcfb)
[    0.387881] optee: initialized driver
[    0.388457] mmc_host mmc0: Bus speed (slot 0) = 400000Hz (slot req 400000Hz, actual 400000HZ div = 0)
[    0.391452] NET: Registered PF_PACKET protocol family
[    0.391991] 9pnet: Installing 9P2000 support
[    0.392482] Key type dns_resolver registered
[    0.396626] mmc1: SDHCI controller on fe330000.mmc [fe330000.mmc] using ADMA
[    0.403173] registered taskstats version 1
[    0.403681] Loading compiled-in X.509 certificates
[    0.449946] mmc_host mmc0: Bus speed (slot 0) = 50000000Hz (slot req 50000000Hz, actual 50000000HZ div = 0)
[    0.451369] mmc0: new high speed SDHC card at address b368
[    0.453320] mmcblk0: mmc0:b368 NCard 29.1 GiB
[    0.461498] xhci-hcd xhci-hcd.0.auto: xHCI Host Controller
[    0.462043] xhci-hcd xhci-hcd.0.auto: new USB bus registered, assigned bus number 1
[    0.462872] xhci-hcd xhci-hcd.0.auto: hcc params 0x0220fe64 hci version 0x110 quirks 0x0000000002010010
[    0.463769] xhci-hcd xhci-hcd.0.auto: irq 52, io mem 0xfe900000
[    0.464566] xhci-hcd xhci-hcd.0.auto: xHCI Host Controller
[    0.465070] xhci-hcd xhci-hcd.0.auto: new USB bus registered, assigned bus number 2
[    0.465760] xhci-hcd xhci-hcd.0.auto: Host supports USB 3.0 SuperSpeed
[    0.467379] hub 1-0:1.0: USB hub found
[    0.467759] hub 1-0:1.0: 1 port detected
[    0.468705] usb usb2: We don't know the algorithms for LPM for this host, disabling LPM.
[    0.470344] hub 2-0:1.0: USB hub found
[    0.470718] hub 2-0:1.0: 1 port detected
[    0.474847] rk808 0-001b: failed to read the chip id at 0x17
[    0.475344] ehci-platform fe380000.usb: EHCI Host Controller
[    0.475453] ohci-platform fe3a0000.usb: Generic Platform OHCI controller
[    0.475795] ehci-platform fe3c0000.usb: EHCI Host Controller
[    0.475830] ehci-platform fe3c0000.usb: new USB bus registered, assigned bus number 3
[    0.475891] ehci-platform fe380000.usb: new USB bus registered, assigned bus number 4
[    0.475961] ohci-platform fe3e0000.usb: Generic Platform OHCI controller
[    0.475988] ehci-platform fe3c0000.usb: irq 54, io mem 0xfe3c0000
[    0.475996] ohci-platform fe3e0000.usb: new USB bus registered, assigned bus number 5
[    0.476139] ohci-platform fe3e0000.usb: irq 57, io mem 0xfe3e0000
[    0.476512] ohci-platform fe3a0000.usb: new USB bus registered, assigned bus number 6
[    0.477161] ehci-platform fe380000.usb: irq 53, io mem 0xfe380000
[    0.477823] ohci-platform fe3a0000.usb: irq 56, io mem 0xfe3a0000
[    0.479882] dwmmc_rockchip fe310000.mmc: IDMAC supports 32-bit address mode.
[    0.483123] dwmmc_rockchip fe310000.mmc: Using internal DMA controller.
[    0.483501] ALSA device list:
[    0.483718] dwmmc_rockchip fe310000.mmc: Version ID is 270a
[    0.483980]   No soundcards found.
[    0.484509] dwmmc_rockchip fe310000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.485914] dw-apb-uart ff1a0000.serial: forbid DMA for kernel console
[    0.487558]  mmcblk0: p1 p2 p3 p4 p5
[    0.488550] ehci-platform fe3c0000.usb: USB 2.0 started, EHCI 1.00
[    0.490065] dwmmc_rockchip fe310000.mmc: IDMAC supports 32-bit address mode.
[    0.490736] dwmmc_rockchip fe310000.mmc: Using internal DMA controller.
[    0.491193] hub 3-0:1.0: USB hub found
[    0.491331] dwmmc_rockchip fe310000.mmc: Version ID is 270a
[    0.491783] hub 3-0:1.0: 1 port detected
[    0.492187] dwmmc_rockchip fe310000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.496195] dwmmc_rockchip fe310000.mmc: IDMAC supports 32-bit address mode.
[    0.496874] dwmmc_rockchip fe310000.mmc: Using internal DMA controller.
[    0.497468] dwmmc_rockchip fe310000.mmc: Version ID is 270a
[    0.497987] dwmmc_rockchip fe310000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.504569] ehci-platform fe380000.usb: USB 2.0 started, EHCI 1.00
[    0.506599] hub 4-0:1.0: USB hub found
[    0.506991] hub 4-0:1.0: 1 port detected
[    0.510350] dwmmc_rockchip fe310000.mmc: IDMAC supports 32-bit address mode.
[    0.511013] dwmmc_rockchip fe310000.mmc: Using internal DMA controller.
[    0.511678] dwmmc_rockchip fe310000.mmc: Version ID is 270a
[    0.512211] dwmmc_rockchip fe310000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.537644] hub 5-0:1.0: USB hub found
[    0.538020] hub 5-0:1.0: 1 port detected
[    0.541479] dwmmc_rockchip fe310000.mmc: IDMAC supports 32-bit address mode.
[    0.541741] hub 6-0:1.0: USB hub found
[    0.542151] dwmmc_rockchip fe310000.mmc: Using internal DMA controller.
[    0.542493] hub 6-0:1.0: 1 port detected
[    0.543041] dwmmc_rockchip fe310000.mmc: Version ID is 270a
[    0.543910] dwmmc_rockchip fe310000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.551644] dwmmc_rockchip fe310000.mmc: IDMAC supports 32-bit address mode.
[    0.552314] dwmmc_rockchip fe310000.mmc: Using internal DMA controller.
[    0.552946] dwmmc_rockchip fe310000.mmc: Version ID is 270a
[    0.553480] dwmmc_rockchip fe310000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
[    0.560666] EXT4-fs (mmcblk0p5): mounted filesystem 34fbfe31-1115-4480-9fb4-9e718c293a1f without journal. Quota mode: none.
[    0.561691] VFS: Mounted root (ext4 filesystem) readonly on device 179:5.
[    0.564071] devtmpfs: mounted
[    0.565973] Freeing unused kernel memory: 3008K
[    0.572801] Run /sbin/init as init process
[    0.573183]   with arguments:
[    0.573450]     /sbin/init
[    0.573694]   with environment:
[    0.573975]     HOME=/
[    0.574188]     TERM=linux
[    0.784872] EXT4-fs (mmcblk0p5): warning: mounting unchecked fs, running e2fsck is recommended
[    0.792255] EXT4-fs (mmcblk0p5): re-mounted 34fbfe31-1115-4480-9fb4-9e718c293a1f. Quota mode: none.
Starting syslogd: OK
Starting klogd: OK
Running sysctl: OK
Initializing random number generator: OK
Saving random seed: [    6.204578] random: crng init done
OK
Set permissions on /dev/tee*: OK
Create/set permissions on /data/tee: OK
Starting tee-supplicant: Using device /dev/teepriv0.
D/TC:? 0 tee_ta_init_session_with_context:624 Re-open TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
OK
D/TC:? 0 tee_ta_close_session:529 csess 0x300dff30 id 1
D/TC:? 0 tee_ta_close_session:548 Destroy session
Starting network: OK

Welcome to Buildroot, type root or test to login
buildroot login: [
