
#****************************************************************
# GEM5
#****************************************************************
GEM5_PATH?=$(realpath $(PWD)/../../../../gem5/)
#****************************************************************
#OPTEE-RK
#****************************************************************
RK_DIR:= $(realpath ../../../plat/optee-rk/)
export M5_PATH = $(RL_DIR):$(COMMON_SYSTEM):$(EXAMPLE_SYSTEM)
TEEC_EXPORT=$(RK_DIR)/out-br/staging/usr
ROOT_IMAGE = $(RK_DIR)/out/rockpi4.img
BASE_EXT2_IMAGE=$(RK_DIR)/out-br/images/rootfs.ext2
BOOTLOADER_SRC= config/rockchip/rk33xx/rk3399/bootrom.bin
LINUX_ELF=$(RK_DIR)/linux/vmlinux
OPTEE_ELF=$(RK_DIR)/optee_os/out/arm/core/tee.elf
RK_PRODUCTS =  $(LINUX_ELF) $(BASE_EXT2_IMAGE) \
               $(TEEC_EXPORT)/lib/libteec.so $(OPTEE_ELF)
RK_HOSTROOT=$(RK_DIR)/out-br/host
TOOLCHAIN_DIR=$(RK_DIR)/toolchains/
TOOLCHAIN_PATH=$(RK_HOSTROOT)/bin:$(RK_HOSTROOT)/usr/bin:$(RK_HOSTROOT)/usr/sbin:$(RK_DIR)/toolchains/aarch64/bin
TOOLCHAIN_LIB_PATH=$(TOOLCHAIN_DIR)/local/lib:$(RK_HOSTROOT)/usr/lib:$(RK_HOSTROOT)/lib
BUILDROOT_STAGING_ROOT=$(RK_DIR)/out-br/staging/
#****************************************************************
#targets
#****************************************************************
BENCHMARK_TARGET_LIST=stream FFT FMM LU BARNES\
	OCEAN RADIOSITY RADIX\
	WATER-SPATIAL
#****************************************************************
#DISKS
#****************************************************************
TARGET_DISK=system/mmc/user.ext2
TARGET_DISKS_DIR=mnt
TARGET_DISK_SIZE=835M
TARGET_IMG= system/mmc/rockpi4.img
#****************************************************************
#Tools
#****************************************************************
PWD=$(shell pwd)
TIMESTAMP?=$(shell date +%Y%m%d%H%M%S)
$(info timestamp $(TIMESTAMP))
CP= cp
RM = rm
MV= mv
RMDIR= rmdir
MKDIR= mkdir
LN= ln
#****************************************************************
#Export
#****************************************************************
export GEM5_PATH:=$(GEM5_PATH)
export RK_DIR:=$(RK_DIR)