# Without debugging MMC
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
      771 bytes read in 4 ms (187.5 KiB/s)
      ## Executing script at a2080000
      boot.scr
      .. Looking for /boot/Image in mmc 1:5
      .. Found
      .. Loading kernel
      23519744 bytes read in 1105 ms (20.3 MiB/s)
      .. Loading DTB: mmc 1:5 /boot/rk3399-rock-pi-4b.dtb
      55070 bytes read in 8 ms (6.6 MiB/s)
      .. Booting kernel
      ## Flattened Device Tree blob at 01f00000
         Booting using the fdt blob at 0x1f00000
         Loading Device Tree to 00000000f1f45000, end 00000000f1f5571d ... OK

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
      [    0.000000] Linux version 6.2.0-rc3 (forcioli@kronos) (aarch64-linux-gnu-gcc (Arm GNU Toolchain 11.3.Rel1) 11.3.1 20220712, GNU ld (Arm GNU Toolchain    11.3. Rel1) 2.38.20220708) #1 SMP PREEMPT Tue Aug 22 19:29:56 CEST 2023
      [    0.000000] Machine model: Radxa ROCK Pi 4B
      [    0.000000] efi: UEFI not found.
      [    0.000000] NUMA: No NUMA configuration found
      [    0.000000] NUMA: Faking a node at [mem 0x0000000000200000-0x00000000f7ffffff]
      [    0.000000] NUMA: NODE_DATA [mem 0xf77f4a00-0xf77f6fff]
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
      [    0.000000] Memory: 3889596K/4061184K available (13568K kernel code, 1400K rwdata, 4824K rodata, 3008K init, 537K bss, 138820K reserved, 32768K       cma-reserved)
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
      [    0.001207] Console: colour dummy device 80x25
      [    0.001322] Calibrating delay loop (skipped), value calculated using timer frequency.. 48.00 BogoMIPS (lpj=96000)
      [    0.001343] pid_max: default: 32768 minimum: 301
      [    0.001451] LSM: initializing lsm=capability,integrity
      [    0.001615] Mount-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
      [    0.001650] Mountpoint-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
      [    0.003299] cacheinfo: Unable to detect cache hierarchy for CPU 0
      [    0.004346] cblist_init_generic: Setting adjustable number of callback queues.
      [    0.004363] cblist_init_generic: Setting shift to 3 and lim to 1.
      [    0.004494] cblist_init_generic: Setting shift to 3 and lim to 1.
      [    0.004782] rcu: Hierarchical SRCU implementation.
      [    0.004789] rcu:     Max phase no-delay instances is 1000.
      [    0.005187] Platform MSI: interrupt-controller@fee20000 domain created
      [    0.005623] PCI/MSI: /interrupt-controller@fee00000/interrupt-controller@fee20000 domain created
      [    0.007921] EFI services will not be available.
      [    0.008480] smp: Bringing up secondary CPUs ...
      [    0.010066] Detected VIPT I-cache on CPU1
      [    0.010178] cacheinfo: Unable to detect cache hierarchy for CPU 1
      [    0.010197] GICv3: CPU1: found redistributor 1 region 0:0x00000000fef20000
      [    0.010220] GICv3: CPU1: using allocated LPI pending table @0x0000000000460000
      [    0.010284] CPU1: Booted secondary processor 0x0000000001 [0x410fd034]
      [    0.011960] Detected VIPT I-cache on CPU2
      [    0.012057] cacheinfo: Unable to detect cache hierarchy for CPU 2
      [    0.012073] GICv3: CPU2: found redistributor 2 region 0:0x00000000fef40000
      [    0.012093] GICv3: CPU2: using allocated LPI pending table @0x0000000000470000
      [    0.012134] CPU2: Booted secondary processor 0x0000000002 [0x410fd034]
      [    0.013697] Detected VIPT I-cache on CPU3
      [    0.013796] cacheinfo: Unable to detect cache hierarchy for CPU 3
      [    0.013812] GICv3: CPU3: found redistributor 3 region 0:0x00000000fef60000
      [    0.013831] GICv3: CPU3: using allocated LPI pending table @0x0000000000500000
      [    0.013871] CPU3: Booted secondary processor 0x0000000003 [0x410fd034]
      [    0.016925] CPU features: detected: Spectre-v2
      [    0.016938] CPU features: detected: Spectre-v3a
      [    0.016948] CPU features: detected: Spectre-BHB
      [    0.016958] CPU features: detected: ARM erratum 1742098
      [    0.016966] CPU features: detected: ARM errata 1165522, 1319367, or 1530923
      [    0.016972] Detected PIPT I-cache on CPU4
      [    0.017066] cacheinfo: Unable to detect cache hierarchy for CPU 4
      [    0.017082] GICv3: CPU4: found redistributor 100 region 0:0x00000000fef80000
      [    0.017100] GICv3: CPU4: using allocated LPI pending table @0x0000000000510000
      [    0.017139] CPU4: Booted secondary processor 0x0000000100 [0x410fd082]
      [    0.020179] Detected PIPT I-cache on CPU5
      [    0.020260] cacheinfo: Unable to detect cache hierarchy for CPU 5
      [    0.020274] GICv3: CPU5: found redistributor 101 region 0:0x00000000fefa0000
      [    0.020291] GICv3: CPU5: using allocated LPI pending table @0x0000000000520000
      [    0.020324] CPU5: Booted secondary processor 0x0000000101 [0x410fd082]
      [    0.020438] smp: Brought up 1 node, 6 CPUs
      [    0.020454] SMP: Total of 6 processors activated.
      [    0.020463] CPU features: detected: 32-bit EL0 Support
      [    0.020467] CPU features: detected: 32-bit EL1 Support
      [    0.020476] CPU features: detected: CRC32 instructions
      [    0.020603] CPU: All CPU(s) started at EL2
      [    0.020637] alternatives: applying system-wide alternatives
      [    0.024324] devtmpfs: initialized
      [    0.036231] clocksource: jiffies: mask: 0xffffffff max_cycles: 0xffffffff, max_idle_ns: 7645041785100000 ns
      [    0.036263] futex hash table entries: 2048 (order: 5, 131072 bytes, linear)
      [    0.037189] pinctrl core: initialized pinctrl subsystem
      [    0.037740] DMI not present or invalid.
      [    0.038487] NET: Registered PF_NETLINK/PF_ROUTE protocol family
      [    0.040057] DMA: preallocated 512 KiB GFP_KERNEL pool for atomic allocations
      [    0.040489] DMA: preallocated 512 KiB GFP_KERNEL|GFP_DMA pool for atomic allocations
      [    0.040836] DMA: preallocated 512 KiB GFP_KERNEL|GFP_DMA32 pool for atomic allocations
      [    0.040896] audit: initializing netlink subsys (disabled)
      [    0.041099] audit: type=2000 audit(0.040:1): state=initialized audit_enabled=0 res=1
      [    0.042162] thermal_sys: Registered thermal governor 'step_wise'
      [    0.042171] thermal_sys: Registered thermal governor 'power_allocat 0.108823] 9p: Installing v9fs 9p2000 file system support
      [    0.173313] Key type asymmetric registered
      [    0.173321] Asymmetric key parser 'x509' registered
      [    0.173387] Block layer SCSI generic (bsg) driver version 0.4 loaded (major 246)
      [    0.173396] io scheduler mq-deadline registered
      [    0.173403] io scheduler kyber registered
      [    0.181925] EINJ: ACPI disabled.
      [    0.190935] Serial: 8250/16550 driver, 4 ports, IRQ sharing enabled
      [    0.193070] ff180000.serial: ttyS0 at MMIO 0xff180000 (irq = 33, base_baud = 1500000) is a 16550A
      [    0.193225] serial serial0: tty port ttyS0 registered
      [    0.194170] ff1a0000.serial: ttyS2 at MMIO 0xff1a0000 (irq = 34, base_baud = 1500000) is a 16550A
      [    0.194354] printk: console [ttyS2] enabled
      [    0.314264] cacheinfo: Unable to detect cache hierarchy for CPU 0
      [    0.321298] loop: module loaded
      [    0.322532] m
                      [    0.328080] tun: Universal TUN/TAP device driver, 1.6
      [    0.329459] thunder_xcv, ver 1.0
      [    0.329777] thunder_bgx, ver 1.0
      [    0.330090] nicpf, ver 1.0
      [    0.331020] hns3: Hisilicon Ethernet Network Driver for Hip08 Family - version
      [    0.331657] hns3: Copyright (c) 2017 Huawei Corporation.
      [    0.332172] hclge is initializing
      [    0.332487] e1000: Intel(R) PRO/1000 Network Driver
      [    0.332919] e1000: Copyright (c) 1999-2006 Intel Corporation.
      [    0.333475] e1000e: Intel(R) PRO/1000 N340485] usbcore: registered new interface driver usb-storage
      [    0.343580] i2c_dev: i2c /dev entries driver
      [    0.344757] i2c 1-0011: Fixing up cyclic dependency with ff880000.i2s
      [    0.348811] fan53555-regulator 0-0040: FAN53555 Option[8] Rev[1] Detected!
      [    0.351655] fan53555-regulator 0-0041: FAN53555 Option[8] Rev[1] Detected!
      [    0.355937] dw_wdt ff848000.watchdog: No valid TOPs array specified
      [    0.357090] ghes_edac: GHES probing device list is empty
      [    0.359002] sdhci: Secure Digital Host Controller Interface driver
      [    0.360016] sdhci: Copyright(c) Pierre Ossman
      [    0.361243] Synopsys Designware Multimedia Card Interface Driver
      [    0.362726] sdhci-pltfm: SDHCI platform and OF driver helper
      [    0.363686] dwmmc_rockchip fe320000.mmc: IDMAC supports 32-bit address mode.
      [    0.364352] dwmmc_rockchip fe320000.mmc: Using internal DMA controller.
      [    0.364947] dwmmc_rockchip fe320000.mmc: Version ID is 270a
      [    0.365564] dwmmc_rockchip fe320000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
      [    0.366718] dwmmc_rockchip fe320000.mmc: Got CD GPIO
      [    0.367606] ledtrig-cpu: registered to indicate activity on CPUs
      [    0.368696] SMCCC: SOC_ID: ARCH_SOC_ID not implemented, skipping ....
      [    0.369703] usbcore: registered new interface driver usbhid
      [    0.370199] usbhid: USB HID core driver
      [    0.373024] optee: probing for conduit method.
      I/TC: Reserved shared memory is enabled
      I/TC: Dynamic shared memory is disabled
      I/TC: Normal World virtualization support is disabled
      I/TC: Asynchronous notifications are disabled
      D/TC:? 0 tee_ta_init_pseudo_ta_session:296 Lookup pseudo TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
      D/TC:? 0 tee_ta_init_pseudo_ta_session:309 Open device.pta
      D/TC:? 0 tee_ta_init_pseudo_ta_session:326 device.pta : 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
      D/TC:? 0 tee_ta_close_session:529 csess 0x300e0050 id 1
      D/TC:? 0 tee_ta_close_session:548 Destroy session
      [    0.373451] optee: revision 3.21 (e8abbcfb)
      [    0.379215] optee: initialized driver
      [    0.380139] mmc_host mmc0: Bus speed (slot 0) = 400000Hz (slot req 400000Hz, actual 400000HZ div = 0)
      [    0.382587] NET: Registered PF_PACKET protocol family
      [    0.383126] 9pnet: Installing 9P2000 support
      [    0.383564] Key type dns_resolver registered
      [    0.394489] registered taskstats version 1
      [    0.395004] Loading compiled-in X.509 certificates
      [    0.447176] rk808 0-001b: failed to read the chip id at 0x17
      [    0.453772] ALSA device list:
      [    0.454055]   No soundcards found.
      [    0.454560] dw-apb-uart ff1a0000.serial: forbid DMA for kernel console
      [    0.455231] Waiting for root device PARTUUID=17d61bff-8fdc-4089-b675-9be21b9f6ac7...
      [    0.467219] mmc_host mmc0: Bus speed (slot 0) = 50000000Hz (slot req 50000000Hz, actual 50000000HZ div = 0)
      [    0.468193] mmc0: new high speed SDXC card at address aaaa
      [    0.470200] mmcblk0: mmc0:aaaa SL64G 59.5 GiB
      [    0.482386]  mmcblk0: p1 p2 p3 p4 p5
      [    0.488442] EXT4-fs (mmcblk0p5): mounted filesystem 34fbfe31-1115-4480-9fb4-9e718c293a1f without journal. Quota mode: none.
      [    0.489491] VFS: Mounted root (ext4 filesystem) readonly on device 179:5.
      [    0.490499] devtmpfs: mounted
      [    0.492349] Freeing unused kernel memory: 3008K
      [    0.513383] Run /sbin/init as init process
      [    0.513764]   with arguments:
      [    0.514029]     /sbin/init
      [    0.514275]   with environment:
      [    0.514555]     HOME=/
      [    0.514768]     TERM=linux
      [    0.683069] EXT4-fs (mmcblk0p5): warning: mounting unchecked fs, running e2fsck is recommended
      [    0.709338] EXT4-fs (mmcblk0p5): re-mounted 34fbfe31-1115-4480-9fb4-9e718c293a1f. Quota mode: none.
      Starting syslogd: OK
      Starting klogd: OK
      Running sysctl: OK
      Initializing random number generator: OK
      Saving random seed: [    3.605228] random: crng init done
      OK
      Set permissions on /dev/tee*: OK
      Create/set permissions on /data/tee: OK
      Starting tee-supplicant: Using device /dev/teepriv0.
      D/TC:? 0 tee_ta_init_session_with_context:624 Re-open TA 7011a688-ddde-4053-a5a9-7b3c4ddf1OK
      3b8
      D/TC:? 0 tee_ta_close_session:529 csess 0x300dff30 id 1
      D/TC:? 0 tee_ta_close_session:548 Destroy session
      Starting network: OK

      Welcome to Buildroot, type root or test to login
      buildroot login:

# debbugging MMC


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
      810 bytes read in 4 ms (197.3 KiB/s)
      ## Executing script at a2080000
      boot.scr
      .. Looking for /boot/Image in mmc 1:5
      .. Found
      .. Loading kernel
      24357376 bytes read in 1142 ms (20.3 MiB/s)
      .. Loading DTB: mmc 1:5 /boot/rk3399-rock-pi-4b.dtb
      55070 bytes read in 8 ms (6.6 MiB/s)
      .. Booting kernel
      ## Flattened Device Tree blob at 01f00000
         Booting using the fdt blob at 0x1f00000
         Loading Device Tree to 00000000f1f45000, end 00000000f1f5571d ... OK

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
      [    0.000000][    T0] Booting Linux on physical CPU 0x0000000000 [0x410fd034]
      [    0.000000][    T0] Linux version 6.2.0-rc3-dirty (forcioli@kronos) (aarch64-linux-gnu-gcc (Arm GNU Toolchain 11.3.Rel1) 11.3.1 20220712, GNU ld (Arm    GNU   Toolchain 11.3.Rel1) 2.38.20220708) #14 SMP PREEMPT Tue Aug 29 15:44:12 CEST 2023
      [    0.000000][    T0] Machine model: Radxa ROCK Pi 4B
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
      [    0.000000][    T0] Kernel command line: console=ttyS2,1500000 root=PARTUUID=17d61bff-8fdc-4089-b675-9be21b9f6ac7 ignore_loglevel rootwait debug      dyndbg=module dwmmc_rockchip +p
      [    0.000000][    T0] Unknown kernel command line parameters "dwmmc_rockchip +p", will be passed to user space.
      [    0.000000][    T0] Dentry cache hash table entries: 524288 (order: 10, 4194304 bytes, linear)
      [    0.000000][    T0] Inode-cache hash table entries: 262144 (order: 9, 2097152 bytes, linear)
      [    0.000000][    T0] mem auto-init: stack:off, heap alloc:off, heap free:off
      [    0.000000][    T0] Memory: 3888764K/4061184K available (13376K kernel code, 1642K rwdata, 5252K rodata, 3392K init, 537K bss, 139652K reserved,   32768K  cma-reserved)
      [    0.000000][    T0] SLUB: HWalign=64, Order=0-3, MinObjects=0, CPUs=6, Nodes=1
      [    0.000000][    T0] rcu: Preemptible hierarchical RCU implementation.
      [    0.000000][    T0] rcu:     RCU event tracing is enabled.
      [    0.000000][    T0] rcu:     RCU restricting CPUs from NR_CPUS=256 to nr_cpu_ids=6.
      [    0.000000][    T0]  Trampoline variant of Tasks RCU enabled.
      [    0.000000][    T0]  Tracing variant of Tasks RCU enabled.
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
      [    0.001150][    T0] Console: colour dummy device 80x25
      [    0.001262][    T0] Calibrating delay loop (skipped), value calculated using timer frequency.. 48.00 BogoMIPS (lpj=96000)
      [    0.001281][    T0] pid_max: default: 32768 minimum: 301
      [    0.001384][    T0] LSM: initializing lsm=capability,integrity
      [    0.001545][    T0] Mount-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
      [    0.001580][    T0] Mountpoint-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
      [    0.003199][    T1] cacheinfo: Unable to detect cache hierarchy for CPU 0
      [    0.004196][    T1] cblist_init_generic: Setting adjustable number of callback queues.
      [    0.004213][    T1] cblist_init_generic: Setting shift to 3 and lim to 1.
      [    0.004336][    T1] cblist_init_generic: Setting shift to 3 and lim to 1.
      [    0.004610][    T1] rcu: Hierarchical SRCU implementation.
      [    0.004617][    T1] rcu:     Max phase no-delay instances is 1000.
      [    0.005548][    T1] dyndbg: bad flag-op m, at start of module
      [    0.005558][    T1] dyndbg: flags parse failed
      [    0.005650][    T1] Platform MSI: interrupt-controller@fee20000 domain created
      [    0.006070][    T1] PCI/MSI: /interrupt-controller@fee00000/interrupt-controller@fee20000 domain created
      [    0.008185][    T1] EFI services will not be available.
      [    0.008733][    T1] smp: Bringing up secondary CPUs ...
      [    0.010331][    T0] Detected VIPT I-cache on CPU1
      [    0.010438][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 1
      [    0.010455][    T0] GICv3: CPU1: found redistributor 1 region 0:0x00000000fef20000
      [    0.010477][    T0] GICv3: CPU1: using allocated LPI pending table @0x0000000000460000
      [    0.010541][    T0] CPU1: Booted secondary processor 0x0000000001 [0x410fd034]
      [    0.012175][    T0] Detected VIPT I-cache on CPU2
      [    0.012271][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 2
      [    0.012286][    T0] GICv3: CPU2: found redistributor 2 region 0:0x00000000fef40000
      [    0.012304][    T0] GICv3: CPU2: using allocated LPI pending table @0x0000000000470000
      [    0.012347][    T0] CPU2: Booted secondary processor 0x0000000002 [0x410fd034]
      [    0.013894][    T0] Detected VIPT I-cache on CPU3
      [    0.013989][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 3
      [    0.014005][    T0] GICv3: CPU3: found redistributor 3 region 0:0x00000000fef60000
      [    0.014024][    T0] GICv3: CPU3: using allocated LPI pending table @0x0000000000500000
      [    0.014063][    T0] CPU3: Booted secondary processor 0x0000000003 [0x410fd034]
      [    0.017129][    T0] CPU features: detected: Spectre-v2
      [    0.017142][    T0] CPU features: detected: Spectre-v3a
      [    0.017152][    T0] CPU features: detected: Spectre-BHB
      [    0.017162][    T0] CPU features: detected: ARM erratum 1742098
      [    0.017169][    T0] CPU features: detected: ARM errata 1165522, 1319367, or 1530923
      [    0.017176][    T0] Detected PIPT I-cache on CPU4
      [    0.017267][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 4
      [    0.017283][    T0] GICv3: CPU4: found redistributor 100 region 0:0x00000000fef80000
      [    0.017302][    T0] GICv3: CPU4: using allocated LPI pending table @0x0000000000510000
      [    0.017341][    T0] CPU4: Booted secondary processor 0x0000000100 [0x410fd082]
      [    0.020366][    T0] Detected PIPT I-cache on CPU5
      [    0.020448][    T0] cacheinfo: Unable to detect cache hierarchy for CPU 5
      [    0.020462][    T0] GICv3: CPU5: found redistributor 101 region 0:0x00000000fefa0000
      [    0.020479][    T0] GICv3: CPU5: using allocated LPI pending table @0x0000000000520000
      [    0.020510][    T0] CPU5: Booted secondary processor 0x0000000101 [0x410fd082]
      [    0.020624][    T1] smp: Brought up 1 node, 6 CPUs
      [    0.020638][    T1] SMP: Total of 6 processors
                                                        [    0.329299][   T16] cacheinfo: Unable to detect cache hierarchy for CPU 0
      [    0.336178][    T1] loop: module loaded
      [    0.337511][    T1] megasas: 07.719.03.00-rc1
      [    0.343108][    T1] tun: Universal TUN/TAP device driver, 1.6
      [    0.344495][    T1] thunder_xcv, ver 1.0
      [    0.344874][    T1] thunder_bgx, ver 1.0
      [    0.345249][    T1] nicpf, ver 1.0
      [    0.346222][    T1] hns3: Hisilicon Ethernet Network Driver for Hip08 Family - version
      [    0.346920][    T1] hns3: Copyright (c) 2017 Huawei Corporation.
      [    0.347497][    T1] hclge is initializing
      [    0.347870][    T1] e1000: Intel(R) PRO/1000 Network Driver
      [    0.348386][    T1] e1000: Copyright (c) 1999-2006 Intel Corporation.
      [    0.348981][    T1] e1000e: Intel(R) PRO/1000 Network Driver
      [    0.349481][    T1] e1000e: Copyright(c) 1999 - 2015 Intel Corporation.
      [    0.350088][    T1] igb: Intel(R) Gigabit Ethernet Network Driver
      [    0.350626][    T1] igb: Copyright (c) 2007-2014 Intel Corporation.
      [    0.351199][    T1] igbvf: Intel(R) Gigabit Virtual Function Network Driver
      [    0.351812][    T1] igbvf: Copyright (c) 2009 - 2012 Intel Corporation.
      [    0.352581][    T1] sky2: driver version 1.30
      [    0.353610][    T1] VFIO - User Level meta-driver version: 0.3
      [    0.356379][    T1] usbcore: registered new interface driver usb-storage
      [    0.359431][    T1] i2c_dev: i2c /dev entries driver
      [    0.360678][    T1] i2c 1-0011: Fixing up cyclic dependency with ff880000.i2s
      [    0.364737][    T1] fan53555-regulator 0-0040: FAN53555 Option[8] Rev[1] Detected!
      [    0.367829][    T1] fan53555-regulator 0-0041: FAN53555 Option[8] Rev[1] Detected!
      [    0.372519][    T1] dw_wdt ff848000.watchdog: No valid TOPs array specified
      [    0.373700][    T1] ghes_edac: GHES probing device list is empty
      [    0.375589][    T1] sdhci: Secure Digital Host Controller Interface driver
      [    0.376770][    T1] sdhci: Copyright(c) Pierre Ossman
      [    0.378003][    T1] Synopsys Designware Multimedia Card Interface Driver
      [    0.379515][    T1] sdhci-pltfm: SDHCI platform and OF driver helper
      [    0.380521][   T61] dwmmc_rockchip fe320000.mmc: IDMAC supports 32-bit address mode.
      [    0.381250][   T61] dwmmc_rockchip fe320000.mmc: Using internal DMA controller.
      [    0.381906][   T61] dwmmc_rockchip fe320000.mmc: Version ID is 270a
      [    0.382528][   T61] dwmmc_rockchip fe320000.mmc: DW MMC controller at irq 46,32 bit host data width,256 deep fifo
      [    0.383756][   T61] dwmmc_rockchip fe320000.mmc: Got CD GPIO
      [    0.384370][   T61] mmc_host mmc0: card is present
      [    0.385348][    T1] ledtrig-cpu: registered to indicate activip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000045
      [    0.428101][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.428703][   T70] mmc_host mmc0: queue request: state=0
      [    0.429193][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000045
      [    0.430917][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.431519][   T70] mmc_host mmc0: queue request: state=0
      [    0.432009][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000045
      [    0.433762][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.434352][   T70] mmc_host mmc0: queue request: state=0
      [    0.434843][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000045
      [    0.436509][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.437111][   T70] mmc_host mmc0: queue request: state=0
      [    0.437600][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000177
      [    0.438834][    C0] dwmmc_rockchip fe320000.mmc:
                                                          [    0.489884][   T70] mmc_host mmc0: queue request: state=0
      [    0.490401][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000177
      [    0.491636][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.492235][   T70] mmc_host mmc0: queue request: state=0
      [    0.492752][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x40300000 CMDR=0x20000069
      [    0.493987][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.494585][   T70] mmc_host mmc0: queue request: state=0
      [    0.495075][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x200001c2
      [    0.496395][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.496946][   T70] mmc_host mmc0: queue request: state=0
      [    0.497434][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000000 CMDR=0x20000143
      [    0.498687][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.499287][   T70] mmc_host mmc0: queue request: state=0
      [    0.499807][   T70] dwmmc_rockchip fe320000.mmc: s
                                                           [    0.526233][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.526791][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.527370][   T70] mmc_host mmc0: queue request: state=0
      [    0.527859][   T70] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x009c40
      [    0.528684][   T70] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.529549][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x80fffff1 CMDR=0x20002346
      [    0.530712][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.533132][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.533690][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.534325][   T70] mmc_host mmc0: Bus speed (slot 0) = 50000000Hz (slot req 50000000Hz, actual 50000000HZ div = 0)
      [    0.535274][   T70] mmc_host mmc0: queue request: state=0
      [    0.535762][   T70] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x20000177
      [    0.536622][    C0] dwmmc_rockchip : 100
      [    0.557219][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.557766][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.558356][   T83] mmc_host mmc0: queue request: state=0
      [    0.558846][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000008 CMDR=0x20000157
      [    0.559630][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.560424][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.561286][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000010 CMDR=0x20002352
      [    0.562082][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.562601][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.563126][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.563715][   T83] mmc_host mmc0: queue request: state=0
      [    0.564204][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000008 CMDR=0x20000157
      [    0.565018][    C0] dwmmc_rockchip fe320000.mmc: 00 => TMOUT[31:8]: 0x4c4b40
      [    0.581882][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.582744][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x076f4fd8 CMDR=0x20002352
      [    0.583528][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.584044][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.584589][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.585171][   T83] mmc_host mmc0: queue request: state=0
      [    0.585660][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000008 CMDR=0x20000157
      [    0.586444][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.587218][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.588080][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x076f4fe0 CMDR=0x20002352
      [    0.588890][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.589407][    C0] dwmmc_rockchip fe32000006002 CMDR=0x20002352
      [    0.608663][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.610988][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.611514][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.612231][   T62] mmc_host mmc0: queue request: state=0
      [    0.612736][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.613656][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.614456][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.615319][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006002 CMDR=0x20002352
      [    0.616113][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.616680][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.617231][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.617860][   T62] mmc_host mmc0: queue request: state=0
      [    0.618347][   T62] dwmmc_rockchip fe320000.mmc: start command: AR0 sg_dma: 0x1139000 sg_len: 1
      [    0.643571][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000660a CMDR=0x20002352
      [    0.644400][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.644920][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.645441][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.646263][    T1] devtmpfs: mounted
      [    0.648482][    T1] Freeing unused kernel memory: 3392K
      [    0.649085][    T1] Run /sbin/init as init process
      [    0.649513][    T1]   with arguments:
      [    0.649842][    T1]     /sbin/init
      [    0.650148][    T1]     dwmmc_rockchip
      [    0.650484][    T1]     +p
      [    0.650729][    T1]   with environment:
      [    0.651071][    T1]     HOME=/
      [    0.651345][    T1]     TERM=linux
      [    0.652067][   T41] mmc_host mmc0: queue request: state=0
      [    0.652580][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.653530][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [ CMDR=0x20000157
      [    0.679235][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.680038][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.680903][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006626 CMDR=0x20002352
      [    0.681697][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.684101][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.684657][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.685362][   T41] mmc_host mmc0: queue request: state=0
      [    0.685865][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.686798][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.687597][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.688463][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006cd2 CMDR=0x20002352
      [    0.689340][    C0]
                            [    0.699272][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.700170][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006642 CMDR=0x20002352
      [    0.700989][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.701508][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.702029][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.702640][   T41] mmc_host mmc0: queue request: state=0
      [    0.703131][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000018 CMDR=0x20000157
      [    0.704051][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.704851][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 3
      [    0.705716][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006628 CMDR=0x20002352
      [    0.706509][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.707272][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.0000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.716954][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.717753][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.718617][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006d96 CMDR=0x20002352
      [    0.719410][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.719927][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.720448][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.721297][   T41] mmc_host mmc0: queue request: state=0
      [    0.721788][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.722711][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.723511][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.724429][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006db0
                                                                                        [    0.737335][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.737914][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.738659][   T41] mmc_host mmc0: queue request: state=0
      [    0.739149][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000040 CMDR=0x20000157
      [    0.740077][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.740876][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 8
      [    0.741745][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006dba CMDR=0x20002352
      [    0.742565][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.744207][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.744754][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.745284][   T41] mmc_host mmc0: queue request: state=0
      [    0.745775][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.746722][    C0] dwmmc_rockchip fe320000.mmc: timeou2352
      [    0.754807][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.755326][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.755848][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.756518][   T41] mmc_host mmc0: queue request: state=0
      [    0.757003][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.757921][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.758720][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.759585][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006c2a CMDR=0x20002352
      [    0.760427][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.760946][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.761467][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.762346][   T41] mmc_host mmc0: queue request: state=0
      [    0.762848][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000044 CMDR
                                                                                             [    0.774776][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.775331][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.776040][   T41] mmc_host mmc0: queue request: state=0
      [    0.776560][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000000b6 CMDR=0x20000157
      [    0.777486][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.778286][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 25
      [    0.779172][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006e7a CMDR=0x20002352
      [    0.779965][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.784138][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.784686][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.785735][   T41] mmc_host mmc0: queue request: state=0
      [    0.786226][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000080 CMDR=0x20000157
      [    0.787104][    C0] dwmmc_rockchip fe320000.mmc: timeot command: ARGR=0x00000002 CMDR=0x20000157
      [    0.795738][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.796580][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.797446][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006cdc CMDR=0x20002352
      [    0.798258][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.798777][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.799299][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.800176][   T41] mmc_host mmc0: queue request: state=0
      [    0.800687][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.801612][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.802413][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.803277][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000081c2 CMDR=0x200023c_rockchip fe320000.mmc: start command: ARGR=0x00000018     CMDR=0x20000157
      [    0.812682][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.813480][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 3
      [    0.814347][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000081aa CMDR=0x20002352
      [    0.815138][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.815969][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.816514][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.817176][   T41] mmc_host mmc0: queue request: state=0
      [    0.817661][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000040 CMDR=0x20000157
      [    0.818583][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.819383][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 8
      [    0.820280][    C0] dwmmc_rockchip fe320000.mmc: start command:  dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.834818][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.835396][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.836114][   T41] mmc_host mmc0: queue request: state=0
      [    0.836622][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000008 CMDR=0x20000157
      [    0.837554][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.838357][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.839222][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006f9c CMDR=0x20002352
      [    0.840018][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.840536][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.841058][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.841861][   T41] mmc_host mmc0: queue request: state=0
      [    0.842363][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000018 CMDR=0x20000157
      [    0.843324][[    0.856178][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.856900][   T62] mmc_host mmc0: queue request: state=0
      [    0.857400][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.858331][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.859134][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.859999][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000719c CMDR=0x20002352
      [    0.860845][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.861364][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.861886][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.862725][   T41] mmc_host mmc0: queue request: state=0
      [    0.863223][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.864081][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.864934][    C0] dw=0x20000157
      [    0.880384][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.881197][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 2
      [    0.882064][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00007ba6 CMDR=0x20002352
      [    0.882860][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.883377][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.883906][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.884699][   T41] mmc_host mmc0: queue request: state=0
      [    0.885201][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000100 CMDR=0x20000157
      [    0.886132][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.886932][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 32
      [    0.887821][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006fec CMDR=0x20002352
      [    0.888647][    C0] dwmommand: ARGR=0x0000719e CMDR=0x20002352
      [    0.910798][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.911317][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.911864][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.912781][   T62] mmc_host mmc0: queue request: state=0
      [    0.913283][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000050 CMDR=0x20000157
      [    0.914214][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.915017][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 10
      [    0.915896][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000071a0 CMDR=0x20002352
      [    0.916793][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.918778][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.919333][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.920028][   T62] mmc_host mmc0: queue request: state=0
      [    0.920550][   T62] dwmmc_rockchip fe320000.mmc:0x20000157
      [    0.936934][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.937737][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.938603][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000073a0 CMDR=0x20002352
      [    0.939397][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.939916][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.940514][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.941419][   T62] mmc_host mmc0: queue request: state=0
      [    0.941921][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000000d0 CMDR=0x20000157
      [    0.942852][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.943654][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 26
      [    0.944539][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000073a2 CMDR=0x20002352
      [    0.945367][    C0] dwmm   0.960249][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 21
      [    0.961168][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00007472 CMDR=0x20002352
      [    0.961991][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.965859][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.966413][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.967525][   T62] mmc_host mmc0: queue request: state=0
      [    0.968027][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    0.968987][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.969792][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    0.970657][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000077a4 CMDR=0x20002352
      [    0.971452][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.971971][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.97
               [    0.982945][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.983493][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.984112][   T62] mmc_host mmc0: queue request: state=0
      [    0.984632][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000006e CMDR=0x20000157
      [    0.985563][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    0.986365][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 15
      [    0.987248][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00007936 CMDR=0x20002352
      [    0.988045][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    0.990708][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    0.991263][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    0.991974][   T62] mmc_host mmc0: queue request: state=0
      [    0.992524][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000100 CMDR=0x20000157
      [    0.993481][    C0] dwmmc_rockchip fe320000.mmc: timeo
                                                               [    1.001733][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.002289][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.003517][   T62] mmc_host mmc0: queue request: state=0
      [    1.004018][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.004977][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.005782][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.006647][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000075a2 CMDR=0x20002352
      [    1.007443][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.007960][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.008532][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.009475][   T62] mmc_host mmc0: queue request: state=0
      [    1.009977][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000100 CMDR=0x20000157
      [    1.010933][    C0] dwmmc_rockchip fe320000.mmc: timeou
                                                                [    1.019220][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.019772][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.020860][   T62] mmc_host mmc0: queue request: state=0
      [    1.021361][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000088 CMDR=0x20000157
      [    1.022289][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.023089][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 17
      [    1.023969][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000072e8 CMDR=0x20002352
      [    1.024764][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.027970][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.028518][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.029508][   T62] mmc_host mmc0: queue request: state=0
      [    1.030000][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000020 CMDR=0x20000157
      [    1.030957][    C0] dwmmc_rockchip fe320000.mmc: timeop fe320000.mmc: start command: ARGR=0x000000e0 CMDR=0x20000157
      [    1.037229][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.038028][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 28
      [    1.038916][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000076c4 CMDR=0x20002352
      [    1.039709][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.044767][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.045315][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.045932][   T62] mmc_host mmc0: queue request: state=0
      [    1.046423][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.047347][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.048147][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.049045][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0
                                                                                 [    1.058197][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.058751][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.059459][   T62] mmc_host mmc0: queue request: state=0
      [    1.059962][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000048 CMDR=0x20000157
      [    1.060916][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.061716][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 9
      [    1.062584][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000683a CMDR=0x20002352
      [    1.063378][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.065159][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.065718][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.066428][   T62] mmc_host mmc0: queue request: state=0
      [    1.066919][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000040 CMDR=0x20000157
      [    1.067873][    C0] dwmmc_rockchip fe320000.mmc: timeou
                                                                [    1.080282][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.080832][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.082002][   T62] mmc_host mmc0: queue request: state=0
      [    1.082504][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000000fa CMDR=0x20000157
      [    1.083430][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.084229][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 32
      [    1.085118][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006ab8 CMDR=0x20002352
      [    1.085949][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.091516][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.092064][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.093028][   T62] mmc_host mmc0: queue request: state=0
      [    1.093519][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000088 CMDR=0x20000157
      [    1.094469][    C0] dwmmc_rockchip fe320000.mmc: timeo 1.096955][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.100145][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.100694][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.101496][   T62] mmc_host mmc0: queue request: state=0
      [    1.101998][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000010 CMDR=0x20000157
      [    1.102936][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.103751][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 2
      [    1.104619][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006a1e CMDR=0x20002352
      [    1.105416][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.105938][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.106458][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.107262][   T62] mmc_host mmc0: queue request: state=0
      [    1.107764][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000020 CMDR=0x2000015
                                                                                                       [    1.121055][   T62] dwmmc_rockchip fe320000.mmc:  start  command: ARGR=0x000000b0 CMDR=0x20000157
      [    1.122008][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.122807][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 22
      [    1.123690][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00007238 CMDR=0x20002352
      [    1.124512][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.128494][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.129054][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.129920][   T62] mmc_host mmc0: queue request: state=0
      [    1.130409][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000048 CMDR=0x20000157
      [    1.131330][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.132130][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 9
      [    1.133030][    C0] dwmmc_rockchip
                                            [    1.147994][   T26] mmc_host mmc0: queue request: state=0
      [    1.148534][   T26] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000000fa CMDR=0x20000157
      [    1.149401][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.150182][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 32
      [    1.151068][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000689c CMDR=0x20002352
      [    1.151858][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.159448][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.159974][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.162254][   T62] mmc_host mmc0: queue request: state=0
      [    1.162751][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.163618][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.164406][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dm => TMOUT[31:8]: 0x4c4b40
      [    1.169932][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 5
      [    1.170800][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006322 CMDR=0x20002352
      [    1.171593][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.172544][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.173069][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.173594][   T62] mmc_host mmc0: queue request: state=0
      [    1.174082][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000020 CMDR=0x20000157
      [    1.175000][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.175800][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 4
      [    1.176666][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006300 CMDR=0x20002352
      [    1.177497][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.178382][    C0] dwmmc_rockchip fe320000.
                                                     [    1.190796][   T62] mmc_host mmc0: queue request: state=0
      [    1.191281][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.192155][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.192953][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.193818][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00026006 CMDR=0x20002352
      [    1.194637][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.195156][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.195678][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.196200][   T62] mmc_host mmc0: queue request: state=0
      [    1.196696][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000040 CMDR=0x20000157
      [    1.197618][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.198419][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma
                                                                                              [    1.242372][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.242982][   T83] mmc_host mmc0: queue request: state=0
      [    1.243472][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    1.244261][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.245748][   T91] EXT4-fs (mmcblk0p5): re-mounted 34fbfe31-1115-4480-9fb4-9e718c293a1f. Quota mode: none.
      [    1.252674][   T21] mmc_host mmc0: queue request: state=0
      [    1.253191][   T21] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000088 CMDR=0x20000157
      [    1.254068][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.254849][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 17
      [    1.255729][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006996 CMDR=0x20002352
      [    1.256550][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.261853][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.262379][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.268590][   T90] mmc_host mmc0: queue request: state=0
      [    1.269107][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.269984][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.270765][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.271631][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006cde CMDR=0x20002352
      [    1.272421][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.274749][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.275275][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.277455][   T90] mmc_host mmc0: queue request: state=0
      [    1.277959][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.278834][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.279614][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.280479][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006292 CMDR=0x20002352
      [    1.281294][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.281813][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.282335][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.282866][   T90] mmc_host mmc0: queue request: state=0
      [    1.283356][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000002e CMDR=0x20000157
      [    1.284213][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.285019][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 7
      [    1.285890][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006294 CMDR=0x20002352
      [    1.286713][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.287939][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.288467][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.289076][   T90] mmc_host mmc0: queue request: state=0
      [    1.289570][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000010 CMDR=0x20000157
      [    1.290362][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.291143][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 3
      [    1.292008][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006282 CMDR=0x20002352
      [    1.292858][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.293378][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.293907][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.318808][   T62] mmc_host mmc0: queue request: state=0
      [    1.319311][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.320245][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.321063][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.321929][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006ce2 CMDR=0x20002352
      [    1.322754][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.325106][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.325654][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.327730][   T83] mmc_host mmc0: queue request: state=0
      [    1.328225][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.329069][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.329846][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.330710][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006ce6 CMDR=0x20002352
      [    1.331538][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.332057][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.332603][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.334020][   T31] mmc_host mmc0: queue request: state=0
      [    1.334517][   T31] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.335376][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.336156][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.337033][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006cfe CMDR=0x20002352
      [    1.337840][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.340153][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.340689][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.345244][  T104] mmc_host mmc0: queue request: state=0
      [    1.345762][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000001a CMDR=0x20000157
      [    1.346636][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.347417][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 4
      [    1.348282][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006882 CMDR=0x20002352
      [    1.349111][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.351950][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.352489][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.354863][   T90] mmc_host mmc0: queue request: state=0
      [    1.355376][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.356253][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.357054][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.357919][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006ce8 CMDR=0x20002352
      [    1.358729][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.359247][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.359797][    C0] dwmmc_rockchip fe320000.mmc: list empty
      Starting syslogd: OK
      [    1.373505][   T62] mmc_host mmc0: queue request: state=0
      [    1.374008][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.374897][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.375696][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.376578][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006cea CMDR=0x20002352
      [    1.377400][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.379698][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.380223][    C0] dwmmc_rockchip fe320000.mmc: list empty
      Starting klogd: OK
      [    1.391849][   T94] mmc_host mmc0: queue request: state=0
      [    1.392393][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000006 CMDR=0x20000157
      [    1.393267][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.394048][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.394913][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006cec CMDR=0x20002352
      [    1.395702][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.398134][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.398660][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.404239][   T94] mmc_host mmc0: queue request: state=0
      [    1.404769][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.405661][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.406442][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.407307][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000cb00 CMDR=0x20002352
      [    1.408139][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.410425][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.410951][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.411668][   T41] mmc_host mmc0: queue request: state=0
      [    1.412166][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.413064][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.413866][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.414732][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000cb02 CMDR=0x20002352
      [    1.415523][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.416043][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.416638][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.417173][   T41] mmc_host mmc0: queue request: state=0
      [    1.417663][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.418521][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      Running sysctl: [    1.419327][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.420278][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000cce6 CMDR=0x20002352
      [    1.421105][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.421627][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.422174][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.422709][   T41] mmc_host mmc0: queue request: state=0
      [    1.423199][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.424055][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.424845][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.425708][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000ded6 CMDR=0x20002352
      [    1.426533][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.427052][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.427574][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.428093][   T41] mmc_host mmc0: queue request: state=0
      [    1.428596][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.429518][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.430340][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.431216][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062fc CMDR=0x20002352
      [    1.432019][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.432538][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.433105][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.433633][   T41] mmc_host mmc0: queue request: state=0
      [    1.434125][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.434985][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.435767][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.436659][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062fe CMDR=0x20002352
      [    1.437463][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.437981][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.438509][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    1.439181][   T41] mmc_host mmc0: queue request: state=0
      [    1.439680][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000003a CMDR=0x20000157
      [    1.440686][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.441512][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 8
      [    1.442393][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062c2 CMDR=0x20002352
      [    1.443198][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.446805][    C0] dwmmc
                                  OK
      [    1.513294][   T90] mmc_host mmc0: queue request: state=0
      [    1.513812][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.514681][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.515480][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.516371][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012ca0 CMDR=0x20002352
      [    1.517233][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.519499][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.520025][    C0] dwmmc_rockchip fe320000.mmc: list empty
      Initializing random number generator: [    1.524553][   T62] mmc_host mmc0: queue request: state=0
      [    1.525055][   T62] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.525982][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.526830][    C0] dwmmc_rockchip fe320000
                                                    OK
      Saving random seed: [    1.537691][  T104] mmc_host mmc0: queue request: state=0
      [    1.538211][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    1.539087][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    1.539869][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    1.540788][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00026004 CMDR=0x20002352
      [    1.541642][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    1.543831][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    1.544372][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.004936][  T104] mmc_host mmc0: queue request: state=0
      [    3.005453][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.006325][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.007123][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.008015][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0003a002 CMDR=0x20002352
      [    3.008868][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.011144][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.011670][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.012202][  T104] mmc_host mmc0: queue request: state=0
      [    3.012712][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.013571][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.014351][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.015214][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00036002 CMDR=0x20002352
      [    3.016002][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.016521][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.017114][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.017713][  T104] mmc_host mmc0: queue request: state=0
      [    3.018204][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.019061][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.019840][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.020745][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00032002 CMDR=0x20002352
      [    3.021570][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.022091][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.022611][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.023206][  T104] mmc_host mmc0: queue request: state=0
      [    3.023697][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.024591][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.025381][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.026246][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0002e002 CMDR=0x20002352
      [    3.027057][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.027575][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.028095][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.028644][  T104] mmc_host mmc0: queue request: state=0
      [    3.029137][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.029995][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.030787][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.031661][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0002a206 CMDR=0x20002352
      [    3.032481][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.033000][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.033527][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.034123][  T104] mmc_host mmc0: queue request: state=0
      [    3.034615][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.035471][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.036250][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.037135][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00026002 CMDR=0x20002352
      [    3.037938][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.038457][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.038991][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.039587][  T104] mmc_host mmc0: queue request: state=0
      [    3.040079][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.040964][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.041757][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.042631][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00022206 CMDR=0x20002352
      [    3.043426][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.043944][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.044504][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    3.045105][  T104] mmc_host mmc0: queue request: state=0
      [    3.045597][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    3.046453][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    3.047232][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    3.048094][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0001e002 CMDR=0x20002352
      [    3.048915][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    3.051227][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    3.051752][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.365254][   T83] mmc_host mmc0: queue request: state=0
      [    6.365768][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    6.366564][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.367348][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.368211][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00026004 CMDR=0x20002759
      [    6.374058][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.374633][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.375197][   T83] mmc_host mmc0: queue request: state=0
      [    6.375688][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.376504][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.377022][   T83] mmc_host mmc0: queue request: state=0
      [    6.377509][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.378294][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.379077][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.379940][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012ca0 CMDR=0x20002759
      [    6.380751][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.381289][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.381864][   T83] mmc_host mmc0: queue request: state=0
      [    6.382352][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.383135][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.383641][   T83] mmc_host mmc0: queue request: state=0
      [    6.384126][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    6.384930][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.385713][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.386574][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006322 CMDR=0x20002759
      [    6.387719][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.388246][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.388812][    T8] mmc_host mmc0: queue request: state=0
      [    6.389302][    T8] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.390086][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.390629][   T83] mmc_host mmc0: queue request: state=0
      [    6.391117][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.391901][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.392704][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.393568][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062de CMDR=0x20002759
      [    6.394353][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.399417][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.400002][   T83] mmc_host mmc0: queue request: state=0
      [    6.400551][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.401350][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.401861][   T83] mmc_host mmc0: queue request: state=0
      [    6.402346][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.403131][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.403914][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.404796][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062ae CMDR=0x20002759
      [    6.405587][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.406113][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.406682][   T83] mmc_host mmc0: queue request: state=0
      [    6.407169][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.407953][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.408484][   T83] mmc_host mmc0: queue request: state=0
      [    6.408972][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.409756][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.410537][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.411398][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062a4 CMDR=0x20002759
      [    6.412185][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.412773][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.413298][   T83] mmc_host mmc0: queue request: state=0
      [    6.413785][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.414568][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.415074][   T83] mmc_host mmc0: queue request: state=0
      [    6.415559][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    6.416363][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.417146][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.418009][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000628c CMDR=0x20002759
      [    6.419233][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.419758][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.420280][   T83] mmc_host mmc0: queue request: state=0
      [    6.420800][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.421590][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.422102][   T83] mmc_host mmc0: queue request: state=0
      [    6.422588][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.423372][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.424153][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.425033][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006282 CMDR=0x20002759
      [    6.425824][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.426348][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.426880][   T83] mmc_host mmc0: queue request: state=0
      [    6.427367][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.428151][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.428676][   T83] mmc_host mmc0: queue request: state=0
      [    6.429163][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.429946][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.430727][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.431589][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006270 CMDR=0x20002759
      [    6.432392][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.432916][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.433443][   T83] mmc_host mmc0: queue request: state=0
      [    6.433930][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.434713][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.435218][   T83] mmc_host mmc0: queue request: state=0
      [    6.435703][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.436509][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.437293][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.438154][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000625c CMDR=0x20002759
      [    6.438938][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.439461][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.439987][   T83] mmc_host mmc0: queue request: state=0
      [    6.440494][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.441283][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.441790][   T83] mmc_host mmc0: queue request: state=0
      [    6.442275][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    6.443058][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.443840][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.444720][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006254 CMDR=0x20002759
      [    6.445937][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.446463][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.446985][   T83] mmc_host mmc0: queue request: state=0
      [    6.447472][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.448255][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.448812][   T83] mmc_host mmc0: queue request: state=0
      [   ] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    6.479773][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.480575][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.481439][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006220 CMDR=0x20002759
      [    6.482521][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.483046][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.483569][   T83] mmc_host mmc0: queue request: state=0
      [    6.484056][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.484875][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.485388][   T83] mmc_host mmc0: queue request: state=0
      [    6.485874][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    6.486658][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.487 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.503202][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.504064][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006212 CMDR=0x20002759
      [    6.504869][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    6.505394][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.505928][   T83] mmc_host mmc0: queue request: state=0
      [    6.506416][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    6.507200][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    6.507706][   T83] mmc_host mmc0: queue request: state=0
      [    6.508191][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    6.508995][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    6.509778][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    6.510654][    C0] dwmmc_rockchip fe3
                                               [    7.492506][    C3] random: crng init done
      [    7.501064][   T83] mmc_host mmc0: queue request: state=0
      [    7.501581][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.502379][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [    7.503162][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.504026][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00026c02 CMDR=0x20002759
      [    7.504845][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.509847][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.510433][   T83] mmc_host mmc0: queue request: state=0
      [    7.510926][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [    7.511717][    C0] dwmmc_rockchip fe320000.mmc: list empty
      OK
      [    7.516228][   T94] mmc_host mmc0: queue request: state=0
      [    7.516800][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    7.517667][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.518449][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.519315][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006cf6 CMDR=0x20002352
      [    7.520104][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.522638][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.523181][    C0] dwmmc_rockchip fe320000.mmc: list empty
      Set permissions on /dev/tee*: [    7.532701][   T90] mmc_host mmc0: queue request: state=0
      [    7.533224][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.534103][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.534910][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.535776][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006ce0 CMDR=0x20002352
      [    7.536632][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.538894][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.539435][    C0] dwmmc_rockchip fe320000.mmc: list empty
      OK
      Create/set permissions on /data/tee: [    7.560032][   T94] mmc_host mmc0: queue request: state=0
      [    7.560585][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.561454][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.562257][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.563124][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00036006 CMDR=0x20002352
      [    7.563981][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.566241][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.566767][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.567370][   T94] mmc_host mmc0: queue request: state=0
      [    7.567862][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000040 CMDR=0x20000157
      [    7.568737][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.569518][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 8
      [    7.570384][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00036008 CMDR=0x20002352
      [    7.571207][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.572739][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.573262][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.573793][   T41] mmc_host mmc0: queue request: state=0
      [    7.574290][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.575148][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.575929][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.576818][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00036406 CMDR=0x20002352
      [    7.577664][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.578182][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.578707][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.585307][   T90] mmc_host mmc0: queue request: state=0
      [    7.585827][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.586703][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.587485][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.588382][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00036408 CMDR=0x20002352
      [    7.589228][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.591498][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.592024][    C0] dwmmc_rockchip fe320000.mmc: list empty
      OK
      Starting tee-supplicant: [    7.605068][   T94] mmc_host mmc0: queue request: state=0
      [    7.605586][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.606462][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.607243][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.608109][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012b4e CMDR=0x20002352
      [    7.609000][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.611269][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.611812][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.612491][   T94] mmc_host mmc0: queue request: state=0
      [    7.612983][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000008 CMDR=0x20000157
      [    7.613840][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.614621][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.615486][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012b50 CMDR=0x20002352
      [    7.616275][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.616817][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.617397][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.617920][   T94] mmc_host mmc0: queue request: state=0
      [    7.618410][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000018 CMDR=0x20000157
      [    7.619265][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.620060][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 3
      [    7.620926][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012b36 CMDR=0x20002352
      [    7.621758][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.622415][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.622937][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.623653][   T94] mmc_host mmc0: queue request: state=0
      [    7.624144][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000002a CMDR=0x20000157
      [    7.625033][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.625816][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 6
      [    7.626684][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012b58 CMDR=0x20002352
      [    7.627536][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.628751][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.629295][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.629832][   T90] mmc_host mmc0: queue request: state=0
      [    7.630326][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.631185][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.631965][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.632868][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012b82 CMDR=0x20002352
      [    7.633698][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.634218][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.634739][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.635369][   T90] mmc_host mmc0: queue request: state=0
      [    7.635861][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.636734][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.637515][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.638379][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012b84 CMDR=0x20002352
      [    7.639178][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.639698][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.640218][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.640938][   T41] mmc_host mmc0: queue request: state=0
      [    7.641436][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000006 CMDR=0x20000157
      [    7.642291][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.643075][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.643937][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012b86 CMDR=0x20002352
      [    7.644763][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.645282][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.645806][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.646968][   T41] mmc_host mmc0: queue request: state=0
      [    7.647459][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.648246][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.649044][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.649930][    C0] dwmmc_rockchip fe320000.mmc: start cowmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [    7.665122][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.665931][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.666804][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00011f6e CMDR=0x20002352
      [    7.667604][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.668122][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.668722][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.669248][   T41] mmc_host mmc0: queue request: state=0
      [    7.669734][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000018 CMDR=0x20000157
      [    7.670586][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.671369][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 3
      [    7.672252][    C0] dwmmc_rockchip fe320000.mmc: start comman 7.684886][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000000c  CMDR=0x20000157
      [    7.685759][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      Using device /dev/teepriv0.
      [    7.686571][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 2
      [    7.687613][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012a62 CMDR=0x20002352
      [    7.688428][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.688948][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.689469][    C0] dwmmc_rockchip fe320000.mmc: list empty
      D/TC:? 0 tee_ta_init_session_with_context:624 Re-open TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
      OK
      D/TC:? 0 tee_ta_close_session:529 csess 0x300dff30 id 1
      D/TC:? 0 tee_ta_close_session:548 Destroy session
      [    7.694630][  T104] mmc_host mmc0: queue request: state=0
      [    7.695144][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.696032][
                         Starting network: [    7.715076][   T41] mmc_host mmc0: queue request: state=0
      [    7.715579][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.716497][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.717298][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.718164][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006d08 CMDR=0x20002352
      [    7.718973][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.721278][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.721816][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.722493][   T41] mmc_host mmc0: queue request: state=0
      [    7.722981][   T41] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.723836][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.724656][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8
                                                                            [    7.735781][   T90] mmc_host mmc0: queue request: state=0
      [    7.736346][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.737218][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.738021][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.738886][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006d0e CMDR=0x20002352
      [    7.739742][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.742004][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.742545][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [    7.743994][   T90] mmc_host mmc0: queue request: state=0
      [    7.744512][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.745371][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.746168][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma
                                                                                              [    7.778013][   T90] mmc_host mmc0: queue request: state=0
      [    7.778532][   T90] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.779417][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.780200][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.781097][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006d12 CMDR=0x20002352
      [    7.781934][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.784208][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.784762][    C0] dwmmc_rockchip fe320000.mmc: list empty
      OK

      [    7.894815][  T104] mmc_host mmc0: queue request: state=0
      [    7.895333][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [    7.896200][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 100000000 => TMOUT[31:8]: 0x4c4b40
      [    7.896996][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [    7.897863][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006d04 CMDR=0x20002352
      [    7.898714][    C0] dwmmc_rockchip fe320000.mmc: drto_ms: 100
      [    7.901059][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [    7.901653][    C0] dwmmc_rockchip fe320000.mmc: list empty
      Welcome to Buildroot, type root or test to login
      buildroot login: [   10.718084][   T44] platform ff320000.syscon:io-domains: deferred probe pending
      [   10.718748][   T44] platform ff770000.syscon:io-domains: deferred probe pending
      [   10.719396][   T44] platform cpufreq-dt: deferred probe pending
      [   10.719922][   T44] platform sdio-pwrseq: deferred probe pending
      [   11.485490][  T104] mmc_host mmc0: queue request: state=0
      [   11.486010][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.486885][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.487697][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.488562][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00036006 CMDR=0x20002759
      [   11.489348][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.494232][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.494940][  T104] mmc_host mmc0: queue request: state=0
      [   11.495435][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.496294][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.496911][  T104] mmc_host mmc0: queue request: state=0
      [   11.497405][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000006 CMDR=0x20000157
      [   11.498262][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.499066][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.499930][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00026002 CMDR=0x20002759
      [   11.505625][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.506222][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.506865][  T104] mmc_host mmc0: queue request: state=0
      [   11.507360][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.508217][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.508832][  T104] mmc_host mmc0: queue request: state=0
      [   11.509325][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.510184][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.510988][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.511852][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00012ca0 CMDR=0x20002759
      [   11.512638][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.514353][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.515062][  T104] mmc_host mmc0: queue request: state=0
      [   11.515558][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.516457][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.517142][  T104] mmc_host mmc0: queue request: state=0
      [   11.517634][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.518424][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.519020][  T104] mmc_host mmc0: queue request: state=0
      [   11.519512][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [   11.520508][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.521296][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.522161][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006322 CMDR=0x20002759
      [   11.523498][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.524023][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.524663][  T104] mmc_host mmc0: queue request: state=0
      [   11.525156][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.526013][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.526624][  T104] mmc_host mmc0: queue request: state=0
      [   11.527117][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.527973][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.528770][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.529635][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000630a CMDR=0x20002759
      [   11.530420][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.531002][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.531603][  T104] mmc_host mmc0: queue request: state=0
      [   11.532096][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.532972][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.533573][  T104] mmc_host mmc0: queue request: state=0
      [   11.534065][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.534923][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.535726][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.536591][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062fc CMDR=0x20002759
      [   11.537375][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.537957][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.538558][  T104] mmc_host mmc0: queue request: state=0
      [   11.539050][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.539906][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.540517][  T104] mmc_host mmc0: queue request: state=0
      [   11.541010][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.541868][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.542670][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.543535][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062f4 CMDR=0x20002759
      [   11.544321][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.547480][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.548186][  T104] mmc_host mmc0: queue request: state=0
      [   11.548703][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.549564][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.550177][  T104] mmc_host mmc0: queue request: state=0
      [   11.550670][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.551460][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.552249][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.553141][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x000062ca CMDR=0x20002759
      [   11.553926][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.554875][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.555495][  T104] mmc_host mmc0: queue request: state=0
      [   11.555987][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.556864][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.557466][  T104] mmc_host mmc0: queue request: state=0
      [   11.557960][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.558817][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.559620][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.560484][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000629c CMDR=0x20002759
      [   11.561269][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.561845][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.562447][  T104] mmc_host mmc0: queue request: state=0
      [   11.562939][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.563795][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.564338][  T104] mmc_host mmc0: queue request: state=0
      [   11.564827][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.565684][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.566486][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.567350][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000628c CMDR=0x20002759
      [   11.568136][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.568712][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.569313][  T104] mmc_host mmc0: queue request: state=0
      [   11.569805][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.570662][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.571274][  T104] mmc_host mmc0: queue request: state=0
      [   11.571766][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000004 CMDR=0x20000157
      [   11.572642][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.573429][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.574292][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000627c CMDR=0x20002759
      [   11.575635][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.576232][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.576885][  T104] mmc_host mmc0: queue request: state=0
      [    1
      [   11.608193][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006254 CMDR=0x20002759
      [   11.609536][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.610134][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.610775][  T104] mmc_host mmc0: queue request: state=0
      [   11.611270][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.612127][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.612742][  T104] mmc_host mmc0: queue request: state=0
      [   11.613235][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000000e CMDR=0x20000157
      [   11.614094][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.614882][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 2
      [   11.615748][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x0000623c CMDR=0x20002759
      [   11.617322][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.617948][    C   C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.633106][  T104] mmc_host mmc0: queue request: state=0
      [   11.633598][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.634455][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.635068][  T104] mmc_host mmc0: queue request: state=0
      [   11.635560][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   11.636463][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   11.637252][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.638117][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006222 CMDR=0x20002759
      [   11.638902][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.639439][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.640038][  T104] mmc_host mmc0: queue request: state=0
      [   11.640549][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa00fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   11.652661][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006004 CMDR=0x20002759
      [   11.653447][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   11.654032][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   11.654561][   T83] mmc_host mmc0: queue request: state=0
      [   11.655049][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   11.655832][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   16.604935][   T94] mmc_host mmc0: queue request: state=0
      [   16.605451][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   16.606325][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   16.607137][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   16.608004][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006322 CMDR=0x20002759
      [   16.608789][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   16.613329][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   16.613963][   T83] mmc_host mmc0: queue request: state=0
      [   16.614454][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   16.615243][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   21.724931][   T94] mmc_host mmc0: queue request: state=0
      [   21.725450][   T94] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   21.726324][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   21.727134][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   21.728001][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006322 CMDR=0x20002759
      [   21.728786][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   21.731949][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   21.732529][   T83] mmc_host mmc0: queue request: state=0
      [   21.733019][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   21.733814][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   26.844953][   T83] mmc_host mmc0: queue request: state=0
      [   26.845470][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   26.846266][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   26.847050][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   26.847915][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006322 CMDR=0x20002759
      [   26.848745][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   26.853071][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   26.853705][   T83] mmc_host mmc0: queue request: state=0
      [   26.854198][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   26.854987][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   31.964932][  T104] mmc_host mmc0: queue request: state=0
      [   31.965451][  T104] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00000002 CMDR=0x20000157
      [   31.966318][    C0] dwmmc_rockchip fe320000.mmc: timeout_ns: 3000000000 => TMOUT[31:8]: 0xffffff
      [   31.967123][    C0] dwmmc_rockchip fe320000.mmc: sd sg_cpu: 0xffff8000099f5000 sg_dma: 0x1139000 sg_len: 1
      [   31.968000][    C0] dwmmc_rockchip fe320000.mmc: start command: ARGR=0x00006322 CMDR=0x20002759
      [   31.968794][    C0] dwmmc_rockchip fe320000.mmc: DMA complete
      [   31.971950][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [   31.972508][   T83] mmc_host mmc0: queue request: state=0
      [   31.972997][   T83] dwmmc_rockchip fe320000.mmc: start command: ARGR=0xaaaa0000 CMDR=0x2000014d
      [   31.973795][    C0] dwmmc_rockchip fe320000.mmc: list empty
      [

# BL31

      NOTICE:  BL31: Built : 19:39:33, Aug 22 2023
      INFO:    GICv3 with legacy support detected.
      INFO:    ARM GICv3 driver initialized in EL3
      INFO:    Maximum SPI INTID supported: 287
      INFO:    plat_rockchip_pmu_init(1624): pd status 3e
      INFO:    BL31: Initializing runtime services
      INFO:    BL31: cortex_a53: CPU workaround for 855873 was applied
      WARNING: BL31: cortex_a53: CPU workaround for 1530924 was missing!
      INFO:    BL31: Initializing BL32
      D/TC:0   get_aslr_seed:1589 No fdt
      D/TC:0   plat_get_aslr_seed:116 Warning: no ASLR seed
      D/TC:0   add_phys_mem:635 ROUNDDOWN((0xF8000000 + 0x071A0000), CORE_MMU_PGDIR_SIZE) type IO_NSEC 0xff000000 size  0x00200000
      D/TC:0   add_phys_mem:635 ROUNDDOWN((0xF8000000 + 0x06E00000), CORE_MMU_PGDIR_SIZE) type IO_SEC 0xfee00000 size 0x00200000
      D/TC:0   add_phys_mem:635 ROUNDDOWN((0xF8000000 + 0x07330000), CORE_MMU_PGDIR_SIZE) type IO_SEC 0xff200000 size 0x00200000
      D/TC:0   add_phys_mem:635 VCORE_UNPG_RX_PA type TEE_RAM_RX 0x30000000 size 0x000c2000
      D/TC:0   add_phys_mem:635 VCORE_UNPG_RW_PA type TEE_RAM_RW 0x300c2000 size 0x0013e000
      D/TC:0   add_phys_mem:635 TA_RAM_START type TA_RAM 0x30200000 size 0x01e00000
      D/TC:0   add_phys_mem:635 TEE_SHMEM_START type NSEC_SHM 0x32000000 size 0x00400000
      D/TC:0   add_va_space:675 type RES_VASPACE size 0x00a00000
      D/TC:0   add_va_space:675 type SHM_VASPACE size 0x02000000
      D/TC:0   dump_mmap_table:800 type TEE_RAM_RX   va 0x30000000..0x300c1fff pa 0x30000000..0x300c1fff size 0x000c2000   (smallpg)
      D/TC:0   dump_mmap_table:800 type TEE_RAM_RW   va 0x300c2000..0x301fffff pa 0x300c2000..0x301fffff size 0x0013e000   (smallpg)
      D/TC:0   dump_mmap_table:800 type SHM_VASPACE  va 0x30200000..0x321fffff pa 0x00000000..0x01ffffff size 0x02000000 (pgdir)
      D/TC:0   dump_mmap_table:800 type RES_VASPACE  va 0x32200000..0x32bfffff pa 0x00000000..0x009fffff size 0x00a00000 (pgdir)
      D/TC:0   dump_mmap_table:800 type TA_RAM       va 0x32c00000..0x349fffff pa 0x30200000..0x31ffffff size 0x01e00000 (pgdir)
      D/TC:0   dump_mmap_table:800 type NSEC_SHM     va 0x34a00000..0x34dfffff pa 0x32000000..0x323fffff size 0x00400000 (pgdir)
      D/TC:0   dump_mmap_table:800 type IO_SEC       va 0x34e00000..0x34ffffff pa 0xfee00000..0xfeffffff size 0x00200000 (pgdir)
      D/TC:0   dump_mmap_table:800 type IO_NSEC      va 0x35000000..0x351fffff pa 0xff000000..0xff1fffff size 0x00200000 (pgdir)
      D/TC:0   dump_mmap_table:800 type IO_SEC       va 0x35200000..0x353fffff pa 0xff200000..0xff3fffff size 0x00200000 (pgdir)
      D/TC:0   core_mmu_xlat_table_alloc:526 xlat tables used 1 / 5
      D/TC:0   core_mmu_xlat_table_alloc:526 xlat tables used 2 / 5
      I/TC:
      I/TC: No non-secure external DT
      D/TC:0 0 get_console_node_from_dt:72 No console directive from DTB
      I/TC: OP-TEE version: 3.21.0 (gcc version 11.3.1 20220712 (Arm GNU Toolchain 11.3.Rel1)) #1 Tue Aug 22 17:26:47 UTC 2023   aarch64
      I/TC: WARNING: This OP-TEE configuration might be insecure!
      I/TC: WARNING: Please check https://optee.readthedocs.io/en/latest/architecture/porting_guidelines.html
      I/TC: Primary CPU initializing
      D/TC:0 0 boot_init_primary_late:1457 Executing at offset 0 with virtual load address 0x30000000
      D/TC:0 0 call_preinitcalls:21 level 2 mobj_mapped_shm_init()
      D/TC:0 0 mobj_mapped_shm_init:463 Shared memory address range: 30200000, 32200000
      D/TC:0 0 call_initcalls:40 level 1 register_time_source()
      D/TC:0 0 call_initcalls:40 level 1 teecore_init_pub_ram()
      D/TC:0 0 call_initcalls:40 level 2 probe_dt_drivers_early()
      D/TC:0 0 call_initcalls:40 level 3 platform_init()
      D/TC:0 0 platform_secure_ddr_region:35 protecting region 1: 0x30000000-0x32000000
      D/TC:0 0 call_initcalls:40 level 3 check_ta_store()
      D/TC:0 0 check_ta_store:417 TA store: "early TA"
      D/TC:0 0 check_ta_store:417 TA store: "Secure Storage TA"
      D/TC:0 0 check_ta_store:417 TA store: "REE"
      D/TC:0 0 call_initcalls:40 level 3 early_ta_init()
      D/TC:0 0 early_ta_init:56 Early TA f04a0fe7-1f5d-4b9b-abf7-619b85b4ce8c size 52628 (compressed, uncompressed 170768)
      D/TC:0 0 call_initcalls:40 level 3 verify_pseudo_tas_conformance()
      D/TC:0 0 call_initcalls:40 level 3 tee_cryp_init()
      D/TC:0 0 call_initcalls:40 level 4 tee_fs_init_key_manager()
      D/TC:0 0 call_initcalls:40 level 5 probe_dt_drivers()
      D/TC:0 0 call_initcalls:40 level 6 mobj_init()
      D/TC:0 0 call_initcalls:40 level 6 default_mobj_init()
      D/TC:0 0 call_initcalls:40 level 6 ftmn_boot_tests()
      D/TC:0 0 ftmn_boot_tests:198 Calling simple_call()
      D/TC:0 0 ftmn_boot_tests:198 Return from simple_call()
      D/TC:0 0 ftmn_boot_tests:199 Calling two_level_call()
      D/TC:0 0 ftmn_boot_tests:199 Return from two_level_call()
      D/TC:0 0 ftmn_boot_tests:200 Calling chained_calls()
      D/TC:0 0 ftmn_boot_tests:200 Return from chained_calls()
      D/TC:0 0 ftmn_boot_tests:202 *************************************************
      D/TC:0 0 ftmn_boot_tests:203 **************  Tests complete  *****************
      D/TC:0 0 ftmn_boot_tests:204 *************************************************
      D/TC:0 0 call_initcalls:40 level 7 release_probe_lists()
      D/TC:0 0 call_finalcalls:59 level 1 release_external_dt()
      I/TC: Primary CPU switching to normal world boot
      INFO:    BL31: Preparing for EL3 exit to normal world
      INFO:    Entry point address = 0x200000
      INFO:    SPSR = 0x3c9
