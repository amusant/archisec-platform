# Building script to create a disk image for Rockchip platform (RK3399)

This script is a key tool to build a platform for RK3399.
It assemble all the element to create an environement from which it is possible to compile
an application and run it on a RK3399.
This script creates a SD-mount bootrom for the RK3399 with OP-TEE enabled.
It uses buildroot for the disk root image. 
Linux is loaded using u-boot. U-boot will load a uboot script in the root disk partition
in the path  ``/boot/boot.scr``

# Requirement

This script use its local toolchains. You have to call:

    make toolchains

This command download and install for this platform environement: ``GCC-10.3-2021``



You also need python3.6 to use GDB.
It can be build for this environement using: 

    make toolchains_python

You can install other pip package for this python3.6 environement using:

    make toolchains_pip install="new-pip-package other-pip-package etc"


If you encounter error during u-boot compilation.
It might be due to an incorrect openssl version.
This can be fixed by adding a dedicated openssl version for this compilation environement,
using:

    make toolchains_openssl

# Building 
You can use the default make commands to build this example :
    
    make all

If you the script fails because of ``$PATH`` length you can use:

    make all_wsl

Which replaces your path with a shorter simplified version.

The final product of this script is image :``out/rockpi4.img``.
This image lack a correct uboot script ``boot.scr``.
This script is added by example script such as ``optee-rk-demo``.

# Components


# Clean

To clean this platform you can use:

    make clean_all