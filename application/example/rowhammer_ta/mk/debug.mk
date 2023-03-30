-include mk/gcc.mk
GDB 		= $(CROSS_COMPILE)gdb$(SUFFIX)

#***************************************************************************
#GDB
#***************************************************************************
GDB_PORT?=7000
   
GDB_SYMBOL_DIR=$(TFA_DIR)/optee_os $(TFA_DIR)/trusted-firmware-a $(TFA_DIR)/u-boot $(PWD)/gdb

PY_SOURCE_DIR= gdb gdb/gdb_tools gdb/tools gdb/label_lib
#***************************************************************************
export GDB_PORT:=$(GDB_PORT)
export TEE_BIN:=$(TFA_DIR)/optee_os/out/arm/core/tee.elf
export OS_BIN:=$(TFA_DIR)/linux/vmlinux
export HOST_BIN:=$(TARGET_HOST)
export ATTACK_BIN:=$(ATTACK_HOST)
export HOST_TA_BIN:=$(TARGET_HOST)
export ATTACK_TA_BIN:=$(ATTACK_HOST)
export U_BOOT_BIN:=$(TFA_DIR)/u-boot/u-boot
export U_BOOT_STRAP_ADDR:=0xfef65000
GDB_FLAGS=-ex 'py import sys' $(foreach dir,$(PY_SOURCE_DIR),-ex 'py sys.path.append("$(dir)")')\
	$(addprefix -d , $(PY_SOURCE_DIR))

#***************************************************************************
#config
#***************************************************************************
$(M5OUT_DIR)/gdb.config:
	dir
#***************************************************************************
#Application GDB
#***************************************************************************
boot_gdb:
	$(GDB) $(GDB_FLAGS)
tee_gdb: 
	$(GDB) $(GDB_FLAGS) $(TFA_DIR)/optee_os/out/arm/core/tee.elf 
target_gdb: 
	$(GDB) $(GDB_FLAGS) -ex 'source $(SOURCE)'
victim_gdb:
	$(GDB) $(GDB_FLAGS) -ex 'source debug_victim.py'