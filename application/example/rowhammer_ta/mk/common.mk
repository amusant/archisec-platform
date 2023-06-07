
#****************************************************************
# GEM5
#****************************************************************
GEM5_PATH?=$(realpath $(PWD)/../../../../)
#****************************************************************
#OPTEE-TF-A
#****************************************************************
TFA_DIR:= $(realpath ../../plat/optee_tf-a/)
export M5_PATH = $(TFA_DIR):$(COMMON_SYSTEM):$(EXAMPLE_SYSTEM)
TEEC_EXPORT=$(TFA_DIR)//out-br/staging/usr
TFA_PRODUCTS = $(TFA_DIR)/binaries/fip.bin  $(TFA_DIR)/disks/rootfs.ext2 $(TFA_DIR)/semihosting/Image \
               $(TEEC_EXPORT)/lib/libteec.so 
TFA_HOSTROOT=$(TFA_DIR)/out-br/host
TOOLCHAIN_PATH=$(TFA_HOSTROOT)/bin:$(TFA_HOSTROOT)/usr/bin:$(TFA_HOSTROOT)/usr/sbin:$(TFA_DIR)/toolchain/local/bin
TOOLCHAIN_LIB_PATH=$(TFA_DIR)/toolchain/local/lib:$(TFA_HOSTROOT)/usr/lib:$(TFA_HOSTROOT)/lib
TFA_TARGETROOT=$(TFA_DIR)/out-br/target/
#****************************************************************
#targets
#****************************************************************
HOST_TA_UUID=a734eed9-d6a1-4244-aa50-7c99719e7b7b
ATTACK_TA_UUID=ca5ebff9-7267-48a4-828d-b3adaf127560
TARGET_HOST=bin/main
HOST_TA=bin/$(HOST_TA_UUID).ta
ATTACK_TA=bin/$(ATTACK_TA_UUID).ta
TARGET_ATTACK=bin/attack

#****************************************************************
#DISKS
#****************************************************************
TARGET_DISK=mounted_disk.ext2
TARGET_DISKS_DIR=mnt
ROOT_DISK = $(TFA_DIR)/disks/rootfs.ext2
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
#****************************************************************
#Export
#****************************************************************
export GEM5_PATH:=$(GEM5_PATH)
export TFA_DIR:=$(TFA_DIR)