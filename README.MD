# Archisec platform
This sub-folder contains template projects and working example for gem5. The example are focusing on ARM for the moment.
This folder can be placed in any gem5 folder to use its simulator has base for any of the example of the archisec platform.

# Scenario
Inside the 'scenario' folder you can find 3 things :
* ``example`` : These are examples that woks on gem5 to demonstrate somethings (attack functionality ...). They are supposed to have a readme to explain how they work.
* ``template`` : These are template project you can use to build your own example. You should copy them directly inside the example folder to build your example, please don't modify them directly.
* ``libs``: These are application, tools ,executable, etc. shared between multiple example and that are
designed to run insigned the simulation as an element of a specific workload necesary for a scenario.


# Platforms
In ``plat`` you can find typical package that allow to build a software platform. They are used by the template/example.
If the template you are developing needs a consequent amount of codes to works, you should consider making a library that will be shared by all the examples that will be built upon your template.
## Content
* ``arm-toolchain``: automatically import and build the needed tool for ARM compilers.
* ``arm-gnu-toolchain``: automatic imported for updated ARM compilers and binaries and typical debugging tools (e.g. Python)
* ``optee_tf-a``: a ground up build of OP-TEE for the default implementation in gem5 (using Trusted Firmware A)
* ``optee-rk``: a build of OP-TEE for the rk3399 more specifically the rock pi 4, it can build different optee version for comparison.
* ``basic_kernel``: a basic kernel to run baremetal program on the raspberry pi and gem5.

# Common
Common contains mostly Python scripts which handles SoC configuration with gem5, GDB tools and
Data processing.
# Configs
The common configs are stored inside the ``common/configs``.

# GDB script
These are element to facilitae
# Data processing scripts and tools



# Systems
The system folder ``common/system/``  contains *disk images*, *binaries files* and other things that have in common that they are needed to set up a *system* and that are downloaded.
The sub-folder corresponding to the architecture(``common/system/arm``, ``common/system/riscv``, ...)you are using should be added to the M5_PATH. 
This subfolder will be called the "*architecture specific system folder*", "*system folder corresponding to your architecture*" or alike.


## System folder inside examples and templates
>Any folder that is added to the ``M5_PATH`` should have the binaries, disk image and boot-script files stored inside the right folder, if you want to gem5 to automatically find them :
>* kernel, dtb and bootloaders go inside a ``binaries`` sub-folder
>* disk images go inside a ``disks`` sub-folder
>* boot scripts go inside a ``boot`` sub-folder




# Ignored file types
* log file : ``*.log``
* object files : ``*.o``
* compiled binary : ``*.bin`` ,``*.elf``, ``*.a``, ``.pyc`` , ``common/system/arm/binaries``
* m5out
* disk image : ``*.img``


