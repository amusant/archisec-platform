
# Demo of thz Optee-rk platform
It emulates a rockpi4b with a RK3399.

It uses pydevices from gem5 to load device description at runtimes.
This descriptions are provided in the ``config`` folder as ``.py``.
the demo uses an attack  against a sign  application as a test.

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

Connecting with C232HM-DDHSL-0 :

    # C232HM-DDHSL-0 and C232HM-EDSL-0
    # 2		Orange	ADBUS0	RX
    # 3		Yellow  ADBUS1	TX

# Debugging 
You can also debug everything that is not dynamically loaded: Trusted firmware, OP-TEE, U-boot and Linux

    make gdb-boot

To debug the attack binary you can use, :

    make gdb-attack


# Trusted application
Most of the configuration has to be done in ``Makefile`` they are however other file that can't prevent a built TA from working :
- ``ta_mk/***_ta_header_defines.h`` contains information that are stored inside the application header and describe how the TA is loaded.
- The ``TA_BINARY`` From the ``Makefile`` have to agree with the ``TA_UUID`` define from ``ta_mk/****_ta_header_defines.h`` 


# Testing attack

You can test attack on the real board with ths command
    insmod /mnt/attack_mod.ko
    mknod /dev/uncached_ram c 511 0
    taskset 0x10 /mnt/attack --auto-x --victim-thread 5 --assoc 16 --real-time --reverse
# Contact
> Quentin Forcioli : <quentin.forcioli@telecom-paris.fr>