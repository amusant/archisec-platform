
#****************************************************************
# GEM5
#****************************************************************
GEM5_PATH?=$(realpath $(PWD)/../../../../gem5/)
#****************************************************************
#OPTEE-RK
#****************************************************************
RK_MAIN_DIR:=$(realpath ../../../plat/optee-rk/)
RK_DIR:= $(RK_MAIN_DIR)/rk-build-optee-4.4.0/
LINUX_ELF=$(RK_DIR)/linux/vmlinux
RK_HOSTROOT=$(RK_DIR)/out-br/host
TOOLCHAIN_PATH=$(RK_HOSTROOT)/bin:$(RK_HOSTROOT)/usr/bin:$(RK_HOSTROOT)/usr/sbin:$(RK_DIR)/toolchains/aarch64/bin
TOOLCHAIN_LIB_PATH=$(RK_DIR)/toolchain/local/lib:$(RK_HOSTROOT)/usr/lib:$(RK_HOSTROOT)/lib
#****************************************************************
#targets
#****************************************************************
TARGET_BIN_FOLDER?=bin
TARGET_ATTACK=$(TARGET_BIN_FOLDER)/attack
TARGET_HOST_SE=$(TARGET_BIN_FOLDER)/main_se
TARGET_ATTACK_MOD=$(TARGET_BIN_FOLDER)/attack_mod.ko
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
