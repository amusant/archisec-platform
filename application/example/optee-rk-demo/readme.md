
# Attack on OPTEE secure sign
THIS README IS OUTDATED

## Demo uart2: message
    U-Boot TPL 2022.10 (Jul 19 2023 - 16:38:30)
    lpddr4_set_rate: change freq to 400MHz 0, 1
    Channel 0: LPDDR4, 400MHz
    BW=32 Col=10 Bk=8 CS0 Row=16/15 CS=1 Die BW=16 Size=2048MB
    Channel 1: LPDDR4, 400MHz
    BW=32 Col=10 Bk=8 CS0 Row=16/15 CS=1 Die BW=16 Size=2048MB
    256B stride
    lpddr4_set_rate: change freq to 800MHz 1, 0
    Trying to boot from BOOTROM
    Returning to boot ROM...

    U-Boot SPL 2022.10 (Jul 19 2023 - 16:38:30 +0200)
    Trying to boot from MMC1


    U-Boot 2022.10 (Jul 19 2023 - 16:38:30 +0200)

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
    .. Looking for /boot/Image.gz in mmc 1:5
    .. Found
    .. Loading kernel
    12977565 bytes read in 674 ms (18.4 MiB/s)
    Uncompressed size: 38646272 = 0x24DB200
    .. Loading DTB: mmc 1:5 /boot/rk3399-rock-pi-4b.dtb
    61053 bytes read in 13 ms (4.5 MiB/s)
    .. Booting kernel
    Moving Image from 0x2080000 to 0x2200000, end=4780000
    ## Flattened Device Tree blob at 01f00000
       Booting using the fdt blob at 0x1f00000
       Loading Device Tree to 00000000f1f44000, end 00000000f1f55e7c ... OK

    Starting kernel ...

    I/TC: Secondary CPU 1 initializing
    I/TC: Secondary CPU 1 switching to normal world boot
    I/TC: Secondary CPU 2 initializing
    I/TC: Secondary CPU 2 switching to normal world boot
    I/TC: Secondary CPU 3 initializing
    I/TC: Secondary CPU 3 switching to normal world boot
    I/TC: Secondary CPU 4 initializing
    D/TC:4   select_vector_wa_spectre_v2:631 SMCCC_ARCH_WORKAROUND_1 (0x80008000) available
    D/TC:4   select_vector_wa_spectre_v2:633 SMC Workaround for CVE-2017-5715 used
    I/TC: Secondary CPU 4 switching to normal world boot
    I/TC: Secondary CPU 5 initializing
    D/TC:5   select_vector_wa_spectre_v2:631 SMCCC_ARCH_WORKAROUND_1 (0x80008000) available
    D/TC:5   select_vector_wa_spectre_v2:633 SMC Workaround for CVE-2017-5715 used
    I/TC: Secondary CPU 5 switching to normal world boot
    [    0.000000] Linux version 6.2.0-rc3-gaed8040f4aca (qlala@Qlala-PC) (aarch64-linux-gnu-gcc (Arm GNU   Toolchain 11.3.Rel1) 11.3.1 20220712, GNU ld (Arm GNU Toolchain 11.3.Rel1) 2.38.20220708) #1 SMP PREEMPT Fri  Jun  9 15:25:12 CEST 2023
    [    0.000000] Kernel command line: console=ttyS2,1500000 root=PARTUUID=17d61bff-8fdc-4089-b675-9be21b9f6ac7    loglevel=6 rootwait
    [    0.006959] cacheinfo: Unable to detect cache hierarchy for CPU 0
    [    0.019125] cacheinfo: Unable to detect cache hierarchy for CPU 1
    [    0.020967] cacheinfo: Unable to detect cache hierarchy for CPU 2
    [    0.022752] cacheinfo: Unable to detect cache hierarchy for CPU 3
    [    0.026039] cacheinfo: Unable to detect cache hierarchy for CPU 4
    [    0.029256] cacheinfo: Unable to detect cache hierarchy for CPU 5
    [    0.053995] audit: type=2000 audit(0.048:1): state=initialized audit_enabled=0 res=1
    [    0.106187] gpio gpiochip0: Static allocation of GPIO base is deprecated, use dynamic allocation.
    [    0.107043] gpio gpiochip1: Static allocation of GPIO base is deprecated, use dynamic allocation.
    [    0.107687] gpio gpiochip2: Static allocation of GPIO base is deprecated, use dynamic allocation.
    [    0.108321] gpio gpiochip3: Static allocation of GPIO base is deprecated, use dynamic allocation.
    [    0.108928] gpio gpiochip4: Static allocation of GPIO base is deprecated, use dynamic allocation.
    [    0.117504] KASLR disabled due to lack of seed
    [    0.126393] SCSI subsystem initialized
    [    0.133387] VFS: Disk quotas dquot_6.6.0
    [    0.157569] Initialise system trusted keyrings
    [    0.158481] NFS: Registering the id_resolver key type
    [    0.158511] Key type id_resolver registered
    [    0.158517] Key type id_legacy registered
    [    0.222053] Key type asymmetric registered
    [    0.222062] Asymmetric key parser 'x509' registered
    [    0.331449] cacheinfo: Unable to detect cache hierarchy for CPU 0
    [    0.391101] dw_wdt ff848000.watchdog: No valid TOPs array specified
    I/TC: Reserved shared memory is enabled
    I/TC: Dynamic shared memory is disabled
    I/TC: Normal World virtualization support is disabled
    I/TC: Asynchronous notifications are disabled
    D/TC:? 0 tee_ta_init_pseudo_ta_session:296 Lookup pseudo TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
    D/TC:? 0 tee_ta_init_pseudo_ta_session:309 Open device.pta
    D/TC:? 0 tee_ta_init_pseudo_ta_session:326 device.pta : 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
    D/TC:? 0 tee_ta_close_session:529 csess 0x300e0050 id 1
    D/TC:? 0 tee_ta_close_session:548 Destroy session
    [    0.434021] Key type dns_resolver registered
    [    0.445090] Loading compiled-in X.509 certificates
    [    0.527456] rk808 0-001b: failed to read the chip id at 0x17
    [    0.555733] dw-apb-uart ff1a0000.serial: forbid DMA for kernel console
    [    0.839616] EXT4-fs (mmcblk0p5): warning: mounting unchecked fs, running e2fsck is recommended
    Starting syslogd: OK
    Starting klogd: OK
    Running sysctl: OK
    Initializing random number generator: OK
    Saving random seed: [    6.241371] random: crng init done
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
    buildroot login:


# Building 

You can use the default make commands to build this example(it build the disk image):
    make disk
# Makefile : 

# Folders:

The example is composed of the following folders:

- ``config``: contains the gem5 configuration files that are split in different parts
- ``obj`` : contains object files for building binaries
- ``obj`` : contains library files for building binaries
- ``mk`` : contains makefile for building and running example.
- ``bin`` : contains the target binaries
- ``system`` : this is the system folder need by gem5 (it contains the ``semihosting`` folder used by u-boot)
- ``ta_mk`` : makefile dir for the Trusted Application (contains specific sources for making the TA)
- ``mnt`` : folder that will become the root of the secondary disk (which is mounted on ``/mnt`` in the simulation)


# Sources

Sources are located in ``src/`` or ``include/`` :

- ``src/host `` : Source for building Host on Linux
- ``src/attack `` : Source for building the Attack
- ``src/host-ta `` : Source for building the host Trusted application
- ``src/host-se `` : Source for building the host on SystemCall Emulation
- ``include/`` : Common include files (included in the 3 targets)
- ``include/attack`` : Include files for the attack.
- ``include/host`` : Include files for the host/victim


# Cleanup
To clean the repository you can use :

    make clean
# Bootpoint

To accelerate the simulation, the example is run from a **bootpoint** that is automically generated.
It's a checkpoint stored in ``m5out/boot``.
You can forcefuly generate it using:

    make bootpoint
# Launching the example

The example is automatically launch from the **bootpoint**.
The main part of the example is ``bash.rcS``: It is a bash scripts that is provided to the simulation through gem5.
It's the main thing that is run and it is what will then call all the other binaries (Host and Attack).


You can automatically launch the example using :

    make gem5

The following command will launch the example but will then wait for a connected GDB before starting:

    make gem5_w8gdb

If you change the architecture and or you face problem with the checkpoint. You should delete the m5out directory:

    make clean_m5out


# Connecting to physical board
C232HM-DDHSL-0 and C232HM-EDSL-0:
* 2		Orange	ADBUS0	RX
* 3		Yellow  ADBUS1	TX

# Debugging 
You can also debug everything that is not dynamically loaded: Trusted firmware, OP-TEE, U-boot and Linux

    make gdb-boot

To debug the attack binary you can use, :

    make gdb-attack
# Trusted application
Most of the configuration has to be done in ``Makefile`` they are however other file that can't prevent a built TA from working :
- ``ta_mk/***_ta_header_defines.h`` contains information that are stored inside the application header and describe how the TA is loaded.
- The ``TA_BINARY`` From the ``Makefile`` have to agree with the ``TA_UUID`` define from ``ta_mk/****_ta_header_defines.h`` 



# Contact
> Quentin Forcioli : <quentin.forcioli@telecom-paris.fr>