
#****************************************************************
# GEM5
#****************************************************************
GEM5_PATH?=$(realpath $(PWD)/../../../../gem5/)
#****************************************************************
#OPTEE-RK
#****************************************************************
RK_MAIN_DIR?=$(realpath ../../../plat/optee-rk/)
RK_DIR?= $(RK_MAIN_DIR)/rk-build-optee-4.4.0/

TEEC_EXPORT=$(RK_DIR)/out-br/staging/usr

LINUX_ELF=$(RK_DIR)/linux/vmlinux
OPTEE_ELF=$(RK_DIR)/optee_os/out/arm/core/tee.elf


RK_HOSTROOT=$(RK_DIR)/out-br/host
TOOLCHAIN_PATH=$(RK_HOSTROOT)/bin:$(RK_HOSTROOT)/usr/bin:$(RK_HOSTROOT)/usr/sbin:$(RK_DIR)/toolchains/aarch64/bin
TOOLCHAIN_LIB_PATH=$(RK_DIR)/toolchain/local/lib:$(RK_HOSTROOT)/usr/lib:$(RK_HOSTROOT)/lib
#****************************************************************
#targets
#****************************************************************
TARGET_BIN_FOLDER?=bin/
HOST_TA_UUID=a734eed9-d6a1-4244-aa50-7c99719e7b7b
TARGET_HOST=$(TARGET_BIN_FOLDER)/main
TARGET_HOST_TA=$(TARGET_BIN_FOLDER)/$(HOST_TA_UUID).ta
TARGET_HOST_SE=$(TARGET_BIN_FOLDER)/main_se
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
export RK_DIR:=$(RK_DIR)
