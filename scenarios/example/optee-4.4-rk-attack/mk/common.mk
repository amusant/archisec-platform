
#****************************************************************
# GEM5
#****************************************************************
GEM5_PATH?=$(realpath $(PWD)/../../../../gem5/)
#****************************************************************
#OPTEE-RK
#****************************************************************
RK_MAIN_DIR:=$(realpath ../../../plat/optee-rk/)
RK_DIR:= $(RK_MAIN_DIR)/rk-build-optee-4.4.0/
export M5_PATH = $(RL_DIR):$(COMMON_SYSTEM):$(EXAMPLE_SYSTEM)
TEEC_EXPORT=$(RK_DIR)/out-br/staging/usr
ROOT_IMAGE = $(RK_DIR)/out/rockpi4.img
BOOTLOADER= config/common/arm/soc_families/rockchip/rk33xx/rk3399/bootrom.bin
LINUX_ELF=$(RK_DIR)/linux/vmlinux
OPTEE_ELF=$(RK_DIR)/optee_os/out/arm/core/tee.elf
RK_PRODUCTS =  $(LINUX_ELF) $(ROOT_IMAGE) $(BOOTLOADER)\
               $(TEEC_EXPORT)/lib/libteec.so $(OPTEE_ELF)
BOOT_SCR = system/boot.scr
BOOTCONFIG = $(BOOT_SCR)
RK_HOSTROOT=$(RK_DIR)/out-br/host
TOOLCHAIN_PATH=$(RK_HOSTROOT)/bin:$(RK_HOSTROOT)/usr/bin:$(RK_HOSTROOT)/usr/sbin:$(RK_DIR)/toolchains/aarch64/bin
TOOLCHAIN_LIB_PATH=$(RK_DIR)/toolchain/local/lib:$(RK_HOSTROOT)/usr/lib:$(RK_HOSTROOT)/lib
#****************************************************************
#targets
#****************************************************************
HOST_TA_UUID=a734eed9-d6a1-4244-aa50-7c99719e7b7b
TARGET_HOST=bin/main
HOST_TA=bin/$(HOST_TA_UUID).ta
TARGET_ATTACK=bin/attack
TARGET_HOST_SE=bin/main_se
ATTACK_MOD=bin/attack_mod.ko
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