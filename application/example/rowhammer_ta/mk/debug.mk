-include mk/gcc.mk
GDB 		= $(CROSS_COMPILE)gdb$(SUFFIX)

#***************************************************************************
#GDB
#***************************************************************************
GDB_PORT?=7000
   
GDB_SYMBOL_DIR=$(TFA_DIR)/optee_os $(TFA_DIR)/trusted-firmware-a $(TFA_DIR)/u-boot $(PWD)/gdb
GDB_SYMBOL_ELFS=$(TFA_DIR)/optee_os/out/arm/core/tee.elf  \
$(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl2/bl2.elf \
 $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl1/bl1.elf \
  $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl31/bl31.elf \
  $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl2u/bl2u.elf $(TFA_DIR)/linux/vmlinux $(TFA_DIR)/u-boot/u-boot

PY_SOURCE_DIR= gdb gdb/gdb_tools gdb/tools gdb/label_lib
#***************************************************************************
export GDB_PORT:=$(GDB_PORT)
export TEE_ELF:=$(TFA_DIR)/optee_os/out/arm/core/tee.elf
export OS_ELF:=$(TFA_DIR)/linux/vmlinux
export HOST_ELF:=$(TARGET_HOST)
export ATTACK_ELF:=$(ATTACK_HOST)
export HOST_TA_ELF:=bin/$(HOST_TA_UUID).elf
export ATTACK_TA_ELF:=bin/$(ATTACK_TA_UUID).elf
export U_BOOT_ELF:=$(TFA_DIR)/u-boot/u-boot
export U_BOOT_STRAP_ADDR:=0xfef65000
export GDB_SYMBOL_ELFS:= $(GDB_SYMBOL_ELFS)
GDB_FLAGS=-ex 'py import sys' $(foreach dir,$(PY_SOURCE_DIR),-ex 'py sys.path.append("$(dir)")')\
	$(addprefix -d , $(PY_SOURCE_DIR)) 

#***************************************************************************
#config
#***************************************************************************
	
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
attack_gdb:
	$(GDB) $(GDB_FLAGS) -ex 'source debug_attack.py'