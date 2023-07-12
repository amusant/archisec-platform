
# Attack on OPTEE secure sign
THIS README IS OUTDATED

This script automatically compile :
* A Victim/Host Linux program (called ``bin/main`` by default)
* Its Trusted Application (designated by a specific UUID)
* A Attack Linux program (called ``bin/attack`` by default)
* Its Trusted Application (designated by a specific UUID)

It also automatically load them in a disk image called ``mounted_disk.ext2``.
It uses the provided ``optee_main.py`` (and its sub-part in ``config/``) as a configuration.

# Dependencies

This uses the OP-TEE trusted firmware that can be built using the lib ``optee_tf-a``:
you can build it by using :
    cd ../../lib/optee_tf-a/
    make

``optee_tf-a`` provide everything needed:
* compilers (automatically downloaded from ARM) : ``aarch64-none-linux-gnu-gcc``
* dev-kits and libraries
* bootrom
# Building 

You can use the default make commands to build this example(it build the disk image):
    make 
# Makefile : 
There is one main makefile ``Makefile`` and a folder ``mk/`` that contains all the included and sub-make part to build and run example on gem5.

After this some quikc expl

# Folders:

The example is composed of the following folders:

- ``config``: contains the gem5 configuration files that are split in different parts
- ``res`` : this is where results are stored (this folder is ignored by git)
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
# Bootpint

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



# Debugging 
You can also debug everything that is not dynamically loaded: Trusted firmware, OP-TEE, U-boot and Linux

    make gdb-boot

To debug the attack binary you can use, :

    make gdb-attack
# Trusted application
Most of the configuration has to be done in ``Makefile`` they are however other file that can't prevent a built TA from working :
- ``ta_mk/***_ta_header_defines.h`` contains information that are stored inside the application header and describe how the TA is loaded.
- The ``TA_BINARY`` From the ``Makefile`` have to agree with the ``TA_UUID`` define from ``ta_mk/****_ta_header_defines.h`` 

## Debuging Attack
 ddddd

## Victim scan
List of victim scan demo in ``m5out_ll``
### SE_mode

Launching gem5 in SE mode:

    make gem5_w8gdb SIM_MODE=se GEM5_MODE=opt  DEBUG_FLAGS=SyscallVerbose M5OUT_DIR=m5out_ll/scan-se

And then using victim-scan:

     make gdb-source SOURCE=victim_scan_v2.py GDB_PORT=7000  


### FS_mode

Launching gem5 in FS mode using the SE binary:

    make gem5_w8gdb SIM_MODE=fs GEM5_MODE=opt  M5OUT_DIR=m5out_ll/scan-fs-linux

And then using victim-scan:

     make gdb-source SOURCE=victim_scan_v2.py GDB_PORT=7000  

### TA_mode

Launching gem5 in FS mode using the TA victim that uses OP-TEE crypto-services:

    make gem5_w8gdb SIM_MODE=fs GEM5_MODE=opt  M5OUT_DIR=m5out_ll/scan-fs-ta

And then using victim-scan:

     make gdb-source SOURCE=victim_scan_v2.py GDB_PORT=7000  
    
### TA_linux

Launching gem5 in FS mode using the TA victim that doesn't uses OP-TEE crypto-services:

    make gem5_w8gdb SIM_MODE=fs GEM5_MODE=opt  M5OUT_DIR=m5out_ll/scan-ta-linux

And then using victim-scan:

     make gdb-source SOURCE=victim_scan_v2.py GDB_PORT=7000  

# Contact
> Quentin Forcioli : <quentin.forcioli@telecom-paris.fr>