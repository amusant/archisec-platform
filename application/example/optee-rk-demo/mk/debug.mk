-include mk/common.mk
ARM_TOOLCHAIN=$(realpath ../../../plat/arm-toolchain/)
#Don't use RK toolchain => python 2
RK_TOOLCHAIN=$(realpath  $(RK_DIR)/toolchains/)
export PATH:=$(ARM_TOOLCHAIN)/arm-gnu-toolchain-13.2.Rel1-x86_64-aarch64-none-linux-gnu/bin/:$(PATH)

ifndef GDB
#export PYTHONHOME:=$(ARM_TOOLCHAIN)/local/
#export PYTHONPATH:=$(ARM_TOOLCHAIN)/local/local/lib/python3.8/site-packages/
ifdef LD_LIBRARY_PATH
export LD_LIBRARY_PATH:=$(ARM_TOOLCHAIN)/local/lib:$(TOOLCHAIN_LIB_PATH):$(LD_LIBRARY_PATH)
else
export LD_LIBRARY_PATH:=$(ARM_TOOLCHAIN)/local/lib:$(TOOLCHAIN_LIB_PATH)
endif
GDB 		?= aarch64-none-linux-gnu-gdb
endif 
#****************************************************************************************************
#GDB
#****************************************************************************************************
GDB_PORT?=7000
   
GDB_SYMBOL_DIRS=$(RK_DIR)/optee_os $(RK_DIR)/trusted-firmware-a $(RK_DIR)/u-boot $(PWD)/gdb $(PWD)/bin
GDB_SYMBOL_ELFS=$(RK_DIR)/optee_os/out/arm/core/tee.elf  \
$(RK_DIR)/trusted-firmware-a/build/fvp/debug/bl2/bl2.elf \
 $(RK_DIR)/trusted-firmware-a/build/fvp/debug/bl1/bl1.elf \
  $(RK_DIR)/trusted-firmware-a/build/fvp/debug/bl31/bl31.elf \
  $(RK_DIR)/trusted-firmware-a/build/fvp/debug/bl2u/bl2u.elf $(RK_DIR)/linux/vmlinux $(RK_DIR)/u-boot/u-boot

PY_SOURCE_DIR= gdb gdb/gdb_tools gdb/tools gdb/label_lib gdb/vs_lib gdb/common
#****************************************************************************************************
export GDB_PORT:=$(GDB_PORT)
export TEE_ELF:=$(RK_DIR)/optee_os/out/arm/core/tee.elf
export OS_ELF:=$(RK_DIR)/linux/vmlinux
export HOST_ELF:=$(realpath $(TARGET_HOST))
export HOST_SE_ELF:=$(realpath $(TARGET_HOST_SE))
export ATTACK_ELF:=$(realpath $(TARGET_ATTACK))
export HOST_TA_ELF:=$(realpath bin/$(HOST_TA_UUID).elf)
export ATTACK_TA_ELF:=$(realpath bin/$(ATTACK_TA_UUID).elf)
export U_BOOT_ELF:=$(RK_DIR)/u-boot/u-boot
export U_BOOT_STRAP_ADDR:=0xfef65000
export GDB_SYMBOL_ELFS:= $(GDB_SYMBOL_ELFS)
export GDB_SYMBOL_DIRS:=$(GDB_SYMBOL_DIRS)
GDB_FLAGS=-ex 'py import sys' $(foreach dir,$(PY_SOURCE_DIR),-ex 'py sys.path.append("$(dir)")')\
	$(addprefix -d , $(PY_SOURCE_DIR)) 

#****************************************************************************************************
#config
#****************************************************************************************************
$(info $(LD_LIBRARY_PATH))	
#****************************************************************************************************
#Application GDB
#****************************************************************************************************
gdb-boot:
	$(GDB) $(GDB_FLAGS) -ex 'source debug_boot.py'
gdb-tee: 
	$(GDB) $(GDB_FLAGS) $(RK_DIR)/optee_os/out/arm/core/tee.elf 
gdb-source: 
	$(GDB) $(GDB_FLAGS) -ex 'source $(SOURCE)'
gdb-ta:
	$(GDB) $(GDB_FLAGS) -ex 'source debug_ta.py'
gdb-attack:
	$(GDB) $(GDB_FLAGS) -ex 'source debug_attack.py'
gdb-vscan:
	$(GDB) $(GDB_FLAGS) -ex 'source gdb/victim_scan/vscan.py'
	