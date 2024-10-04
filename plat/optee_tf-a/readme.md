# OP-TEE and arm Trusted firmware A
This is a makefile with some configuration file that will automatically download optee-3.12 and build it with buildroot, trusted-firmware and linux.

# Output
The ``makefile`` script produce different output that are located in :
* ``binaries`` for all binaries and bootrom.
* ``disks`` for all disk images
* ``semihosting`` for Linux and other things that use u-boot semihosting implementation to be dynamically updated.
# Dependencies
This script uses ``aarch64-linux-gnu-gcc`` and ``arm-linux-gnueabihf-gcc`` to build op-tee, linux and tfa.
It probably require also  ``python-crypto`` and ``python3-crypto``.
It also require being able to build ``gem5``.

# Building 
You can use the default make commands to build this example :
    
    make all



# Dependencies on Ubuntu
You can use make to apt install dependencies on ubuntu:

    make dependencies-ubuntu

if you only want compile time dependencies:

    make build-depedancies-ubuntu

If you only want python dependencies:

    make python-depedancies-ubuntu

# Cleanup
To clean the repository you can use  (it won't clean the sources):

    make clean

To clean the sources and the build run :

     make clean_all

# Configuration
The library come with configuration file, to be able to launch the firmware on gem5

## U-boot
    u-boot.config

    u-boot_config

## Buildroot
config file:

    out-br.config

make command:
    make buildroot_config

out_br:
    make buildroot_out-br_config

### Possible issue:
Checkout a more recent version (2022.11.)

## Linux
To access the linux menuconfig, you can use:

    make linux-config

## env.sh
Source it to use the kernel compilation environment:

    source env.sh

## Installing the python lib needed for ARM GDB:
You can use:

    make toolchain_python

Forcing an older GCC version often fixes issue:

    make toolchain_python CC=gcc-10
# Contact
> Quentin Forciol : <quentin.forcioli@telecom-paris.fr>