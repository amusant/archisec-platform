#CROSS_COMPILE_DIR = /usr/local/bin
#*******************************************************
#compatibility mode for windows and linux
#*******************************************************
ARCH          ?= aarch64
CROSS_COMPILE ?= aarch64-none-linux-gnu-
SUFFIX:=
test:= $(shell $(CROSS_COMPILE)gcc.exe --version 2>/dev/null)
ifdef test
test:= $(shell $(CROSS_COMPILE)gcc --version 2>/dev/null)
$(info Windows toolchain found)
ifdef test  
$(info linux toolchain also found : choosing it)
else
SUFFIX:=.exe
endif
else
$(info Windows toolchain not found)
SUFFIX:=
endif
#****************************************
#runable
#****************************************
AS          = $(CROSS_COMPILE)as$(SUFFIX)
LD          = $(CROSS_COMPILE)ld$(SUFFIX)
CC          = $(CROSS_COMPILE)gcc$(SUFFIX)
CXX         = $(CROSS_COMPILE)g++$(SUFFIX)
CPP         = $(CROSS_COMPILE)cpp$(SUFFIX)
AR          = $(CROSS_COMPILE)ar$(SUFFIX)
NM          = $(CROSS_COMPILE)nm$(SUFFIX)
STRIP       = $(CROSS_COMPILE)strip$(SUFFIX)
OBJCOPY     = $(CROSS_COMPILE)objcopy$(SUFFIX)
OBJDUMP     = $(CROSS_COMPILE)objdump$(SUFFIX)
RANLIB      = $(CROSS_COMPILE)ranlib$(SUFFIX)
GDB 		= $(CROSS_COMPILE)gdb$(SUFFIX)

LIB_DIR		 = $(CROSS_COMPILE)/lib

CP= cp
RM = rm
MV= mv
RMDIR= rmdir
MKDIR= mkdir
PWD=$(shell pwd)

#*************************************************************
GEM5_PYTHONPATH = $(realpath $(GEM5_PATH)/configs/)
GEM5_PATH?=$(PWD)/../../../../


GEM5 = build/ARM/gem5.opt
GEM5_DBG_CL=$(GEM5_PATH)/build/ARM/gem5.debug
GEM5_CL=$(GEM5_PATH)/$(GEM5)


DEFAULT_PYTHONPATH=$(realpath $(PWD)/../../../common/configs/):$(realpath $(GEM5_PATH)/configs/)
COMPAT_PYTHONPATH=$(realpath $(GEM5_PATH)/configs/example/):$(realpath $(GEM5_PATH)/configs/example/arm/)
export PYTHONPATH:=$(PYTHONPATH):$(PWD)/:$(PWD)/config/:$(DEFAULT_PYTHONPATH):$(COMPAT_PYTHONPATH)
COMMON_SYSTEM=$(realpath $(PWD)/../../../common/system/arm/)
EXAMPLE_SYSTEM=$(realpath $(PWD)/system/)

COMMON_DEFINE = 
ARM_BASE_DEFINE =			


#****************************************************************
#OPTEE-TF-A
#****************************************************************
TFA_DIR=../../lib/optee_tf-a/
export M5_PATH = $(TFA_DIR):$(COMMON_SYSTEM):$(EXAMPLE_SYSTEM)
#****************************************************************
#targets
#****************************************************************
TARGET=bin/main
TARGET_DISK=mounted_disk.ext2
ORIGINAL_TEMPLATE_DIR=../../template/linux_optee_on_aarch64/
#****************************************************************
#LIBS & DISKS
#****************************************************************
LIBS = #no libs
ROOT_DISK = $(TFA_DIR)/disks/rootfs.ext2
#****************************************************************
#src dir & object
#****************************************************************
LIB_DIR:=$(LIB_DIR) $(wildcard ../../lib/*)
LIB_LIST=$(addsuffix .a,$(addprefix lib/,$(LIBS)))
INCLUDE_DIR=inc include $(addsuffix /include,$(LIB_DIR)) $(addsuffix /inc,$(LIB_DIR))
SRC_LIST_C=$(wildcard src/*.c) $(wildcard src/*/*.c) $(wildcard src/*/*/*.c) $(wildcard src/*/*/*/*.c)
OBJ_LIST=$(patsubst %.c,%.o,$(patsubst src/%,obj/%,$(SRC_LIST_C)))
OBJ_LD_LIST= $(OBJ_LIST)
COMMON_DEP =Makefile $(wildcard $(addsuffix /*,$(INCLUDE_DIR)))
#*********************************************************************
#folder structure
#*********************************************************************
$(shell $(MKDIR) -p bin)
#*********************************************************************
#images directory
#*********************************************************************
TARGET_DISKS_DIR=mnt
TARGET_DISKS_MNT=$(TARGET_DISKS_DIR)_mnt
#*********************************************************************
#User configuration 
#*********************************************************************
ifndef CPU_COUNT
CPU_COUNT=1
endif

#***************************************************
#tunable flags
#***************************************************
OPTI=-g -O2
WARNING = -Wall
ARCH= -mabi=lp64 -march=armv8.1-a
#*****************************************************
#GEM5
#*****************************************************
CONFIG_FILE=baremetal.py
GEM5_OPTIONS= -v
GEM5_DEBUG_FLAGS= --debug-flags=Exec,PMUVerbose,Faults,Arm,Cache
GEM5_RELEASE_FLAGS=--debug-flags=Exec
GEM5_QUIET_FLAGS=
GEM5_GDB_FLAGS=--debug-flags=Faults,ITS,Interrupt,GIC,IntrControl
CONFIG_CPUS_OPTIONS= --num-cores 1 --cpu-freq 1GHz --cpu atomic
CONFIG_MEM_OPTIONS= --mem-type DDR3_1600_8x8 --mem-size 4GB
CONFIG_OPTIONS= --machine-type=VExpress_GEM5_Foundation_V2 \
				--workload ArmTrustedFirmware\
				$(CONFIG_CPUS_OPTIONS) $(CONFIG_MEM_OPTIONS)\
				--semi-enable --semi-path system/semihosting/ \
				--disk-image=$(ROOT_DISK) --secondary-disk=$(TARGET_DISK)


CONFIG_OPTIONS_GDB= --param 'system.cpu_cluster[0].cpus[0].wait_for_remote_gdb = True' 'system.cpu_cluster[0].cpus[1].wait_for_remote_gdb = True' --checkpoint
ifeq (,$(wildcard m5out/cpt.*))
	CONFIG_RESTORE_CHECKPOINT=
else
	CONFIG_RESTORE_CHECKPOINT=--restore=$(wildcard m5out/cpt.*)
endif
CONFIG_AUTO_OPTIONS= --readfile=bash.rcS $(CONFIG_RESTORE_CHECKPOINT)

CONFIG_FILE_PATH=$(CONFIG_FILE)
CHECKPOINT_DIR=$(wildcard m5out/cpt.*)
#***************************************************************************
#GDB
#***************************************************************************
# > for the load address
BOOT_SYMBOL_FILES= $(TFA_DIR)/optee_os/out/arm/core/tee.elf $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl2/bl2.elf\
 $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl1/bl1.elf $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl31/bl31.elf\
  $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl2u/bl2u.elf $(TFA_DIR)/linux/vmlinux $(TFA_DIR)/u-boot/u-boot
   
BOOT_SYMBOL_DIR=$(TFA_DIR)/optee_os $(TFA_DIR)/trusted-firmware-a

GDB_FLAGS= -ex 'set confirm off'  $(addprefix -ex 'dir ,$(addsuffix ',$(BOOT_SYMBOL_DIR)))\
	$(subst >, ,$(addprefix -ex 'add-symbol-file ,$(addsuffix ',$(BOOT_SYMBOL_FILES)))) \
	-ex 'set remote Z-packet on'
	
#***************************************************************************
#AUTO FLAGS
#***************************************************************************
DEFINE= $(KERNEL_DEFINE) $(COMMON_DEFINE) $(ARM_BASE_DEFINE)
INCLUDES=$(addprefix -I,$(INCLUDE_DIR)) 
CFLAGS       = $(OPTI) $(INCLUDES) $(WARNING) -std=c11 $(ARCH)
CXXFLAGS     = $(OPTI) $(INCLUDES) $(WARNING) -fno-exceptions $(ARCH)
ASFLAGS      = -EL $(INCLUDES) $(WARNING)
INCLUDE_LIB_DIR = $(addprefix -L,$(LIB_DIR))
INCLUDE_LIB =    -Xlinker --start-group  $(addprefix -l,$(notdir $(LIBS))) -lc -Xlinker --end-group -lm -lgcc
LD_FLAGS = $(INCLUDE_LIB_DIR) $(COMMON_DEFINE)
#***************************************************************************				 
#rules	
#***************************************************************************
.PHONY: lib lib/%.a phony_rule clean gem5_export update_makefile

default: $(TARGET) $(TARGET_DISK)
system_semihosting: system/semihosting/devtree.dtb system/semihosting/Image
empty:
all: $(OBJ_LIST) $(TARGET) $(TARGET_DISK)
#rool for updating makefile
update_makefile:
ifeq ($(PWD),$(realpath $(PWD)/$(ORIGINAL_TEMPLATE_DIR)))
		$(info original directory)
else
		$(info updating)
		$(MV) -f $(PWD)/Makefile $(PWD)/Makefile.old
		$(CP) -f $(PWD)/$(ORIGINAL_TEMPLATE_DIR)/Makefile $(PWD)/Makefile
endif
#***************************************************************************				 
#terminal
#***************************************************************************
terminal:
	telnet localhost 3456
m5term:
	$(GEM5_PATH)/util/term/m5term 3456
m5term_tee:
	$(GEM5_PATH)/util/term/m5term 3457
#***************************************************************************				 
#gem5
#***************************************************************************
gem5_boot:  gem5_export system_semihosting $(TARGET_DISK)
	$(GEM5_CL) $(GEM5_RELEASE_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) 
gem5_boot_q:  gem5_export system_semihosting $(TARGET_DISK)
	$(GEM5_CL) $(GEM5_QUIET_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) 
gdb_gem5_boot_q:
	gdb  -ex 'dir $(GEM5_PATH)' --args $(GEM5_CL) $(GEM5_QUIET_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) 
gem5:  $(TARGET_DISK) gem5_export 
	$(GEM5_CL) $(GEM5_RELEASE_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) $(CONFIG_AUTO_OPTIONS)
gem5_q:  $(TARGET_DISK) gem5_export 
	$(GEM5_CL) $(GEM5_QUIET_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) $(CONFIG_AUTO_OPTIONS)
gem5_d:  $(TARGET_DISK) gem5_export 
	$(GEM5_CL) $(GEM5_DEBUG_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) $(CONFIG_AUTO_OPTIONS)
gem5_dd:  $(TARGET_DISK) gem5_export 
	$(GEM5_DBG_CL) $(GEM5_DEBUG_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) $(CONFIG_AUTO_OPTIONS)
gem5_i: $(TARGET_DISK) gem5_export 
	$(GEM5_CL) -i $(CONFIG_FILE_PATH)  $(CONFIG_OPTIONS)
gem5_h:
	$(GEM5_CL) $(CONFIG_FILE_PATH) --help
gem5_cl:
	$(GEM5_CL) $(CONFIG_FILE_PATH) $(CL)
#***************************************************************************				 
#gem5 gdb debug
#***************************************************************************
gem5_boot_gdb:  gem5_export system_semihosting $(TARGET_DISK)
	$(GEM5_CL) $(GEM5_GDB_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) $(CONFIG_OPTIONS_GDB)  $(CONFIG_RESTORE_CHECKPOINT)
gdb_gem5_boot_gdb:  gem5_export system_semihosting $(TARGET_DISK)
	gdb  -ex 'dir $(GEM5_PATH)' --args $(GEM5_DBG_CL)  $(GEM5_GDB_FLAGS) $(GEM5_OPTIONS) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) $(CONFIG_OPTIONS_GDB)
tee_gdb:  gem5_export
	$(GDB) $(GDB_FLAGS) $(TFA_DIR)/optee_os/out/arm/core/tee.elf -ex 'target remote localhost:7000'
tee_gdb_cpu1:  gem5_export
	$(GDB) $(GDB_FLAGS) $(TFA_DIR)/optee_os/out/arm/core/tee.elf -ex 'target remote localhost:7001'
tee_gdb_cpu2:  gem5_export
	$(GDB) $(GDB_FLAGS) $(TFA_DIR)/optee_os/out/arm/core/tee.elf -ex 'target remote localhost:7002'
tee_gdb_cpu3:  gem5_export
	$(GDB) $(GDB_FLAGS) $(TFA_DIR)/optee_os/out/arm/core/tee.elf -ex 'target remote localhost:7003'

#****************************************************************************
#building target excecutable (the mounted-copy is automatically rename main)
#****************************************************************************
$(TARGET): $(OBJ_LIST) $(COMMON_DEP) $(LIB_LIST)
	$(CC) $(LD_FLAGS) -o $@  $(OBJ_LD_LIST) $(INCLUDE_LIB)
	$(MKDIR) -p $(TARGET_DISKS_DIR)
	$(CP) $(TARGET) $(TARGET_DISKS_DIR)/main

$(TARGET_DISK): $(TARGET) $(wildcard $(TARGET_DISKS_DIR)/*) Makefile optee_hello_world
	rm -f $(TARGET_DISK)
	mke2fs -b 1024 -L "OPTEE-archisec" -d $(TARGET_DISKS_DIR) -r 1 -m 5 -t ext2 -N 0 -O ^64bit $(TARGET_DISK) 32M
	
$(GEM5_CL):
	scons -C ../../../../ $(GEM5) -j10
optee_hello_world:
	make -C hello_world CROSS_COMPILE=$(CROSS_COMPILE) \
	LDADD=" -lteec -L$(realpath $(TFA_DIR)/buildroot/output/staging/usr)/lib --sysroot=$(realpath $(TFA_DIR)/buildroot/output/staging/)" \
	TA_DEV_KIT_DIR=$(realpath $(TFA_DIR)/optee_os/out/arm/export-ta_arm64) \
	TEEC_EXPORT=$(realpath $(TFA_DIR)/buildroot/output/staging/usr) 
	cp -r hello_world $(TARGET_DISKS_DIR) 
optee_hello_world_clean:
	make -C hello_world CROSS_COMPILE=$(CROSS_COMPILE) \
	TA_DEV_KIT_DIR=$(realpath $(TFA_DIR)/optee_os/out/arm/export-ta_arm64) \
	TEEC_EXPORT=$(realpath $(TFA_DIR)/buildroot/output/staging/usr) clean
	cp -r hello_world $(TARGET_DISKS_DIR) 

lib: $(LIB_LIST) $(COMMON_DEP)
#**********************************************
#SEMIHOSTING
#**********************************************
system/semihosting/devtree.dtb: Makefile
	$(MKDIR) -p system/semihosting
	$(GEM5_CL) $(CONFIG_FILE_PATH) $(CONFIG_OPTIONS) --dtb-gen 
	mv m5out/system.dtb system/semihosting/devtree.dtb
system/semihosting/Image:
	$(MKDIR) -p system/semihosting
	rm -f system/semihosting/Image 
	ln -s ../../$(TFA_DIR)/semihosting/Image system/semihosting/Image 

#**********************************************
#object files
#**********************************************
lib/%.a: phony_rule
	$(MAKE) -C ../../$(dir $@)
	
obj/%.o: $(BASIC_KERNEL_DIR)/boot/%.S $(COMMON_DEP)
	$(CC) $(CFLAGS) $(DEFINE) -o $@ -c $< 
obj/%.o: $(BASIC_KERNEL_DIR)/boot/%.c $(COMMON_DEP)
	$(CC) $(CFLAGS) $(DEFINE) -o $@ -c $< 
obj/%.o: src/%.c $(COMMON_DEP)
	$(MKDIR) -p $(dir $@)
	$(CC) $(CFLAGS) $(DEFINE) -o $@ -c $< 
#**********************************************
#cleaning
#**********************************************

clean_obj/%.o: 
	$(RM) -f $(subst clean_, ,$@)
clean_bin/%: 
	$(RM) -f $(subst clean_, ,$@)
clean_m5out:
	$(RM) -fr m5out
clean:
	$(RM) -fr bin
	$(RM) -fr obj
	$(RM) -fr m5out
	$(RM) -f $(TARGET_DISK)
	$(RM) -fr mnt

