-include mk/common.mk
GDD_ARM_TOOLCHAIN_VERSION=arm-14.2.rel1-build
GDB_TOOLCHAIN_DIR=$(realpath ../../../plat/arm-gnu-toolchain/$(GDD_ARM_TOOLCHAIN_VERSION)/)
#Don't use RK toolchain => python 2
RK_TOOLCHAIN=$(realpath  $(RK_DIR)/toolchains/)


ifndef GDB
#DEFAULT GDB from updated toolchain

ifdef LD_LIBRARY_PATH
GDB_LIBRARY_PATH=$(GDB_TOOLCHAIN_DIR)/lib:$(TOOLCHAIN_LIB_PATH):$(LD_LIBRARY_PATH)
else
GDB_LIBRARY_PATH=$(GDB_TOOLCHAIN_DIR)/lib:$(TOOLCHAIN_LIB_PATH)
endif
#exporting env
export PATH:=$(GDB_TOOLCHAIN_DIR)/bin/:$(PATH)
export LD_LIBRARY_PATH:=$(GDB_LIBRARY_PATH)
GDB 		?=  aarch64-none-linux-gnu-gdb-py
endif 
#****************************************************************************************************
#GDB
#****************************************************************************************************
GDB_PORT?=7000
   
GDB_SYMBOL_DIRS=$(RK_DIR)/optee_os $(RK_DIR)/trusted-firmware-a $(RK_DIR)/u-boot $(PWD)/gdb $(PWD)/bin
GDB_SYMBOL_ELFS=$(OPTEE_ELF)  \
  $(RK_DIR)/trusted-firmware-a/build/rk3399/debug/bl31/bl31.elf \
  $(LINUX_ELF) $(RK_DIR)/u-boot/u-boot

PY_SOURCE_DIR= gdb gdb/gdb_tools gdb/tools gdb/label_lib gdb/vs_lib gdb/common
#****************************************************************************************************
export GDB_PORT:=$(GDB_PORT)
export TEE_ELF:=$(OPTEE_ELF)
export OS_ELF:=$(LINUX_ELF)
export BL31_ELF:=$(RK_DIR)/trusted-firmware-a/build/rk3399/debug/bl31/bl31.elf
export HOST_ELF:=$(realpath $(TARGET_HOST))
export HOST_SE_ELF:=$(realpath $(TARGET_HOST_SE))
export ATTACK_ELF:=$(realpath $(TARGET_ATTACK))
export HOST_TA_ELF:=$(realpath bin/$(HOST_TA_UUID).elf)
export ATTACK_TA_ELF:=$(realpath bin/$(ATTACK_TA_UUID).elf)
export U_BOOT_ELF:=$(RK_DIR)/u-boot/u-boot
export GDB_SYMBOL_ELFS:= $(GDB_SYMBOL_ELFS)
export GDB_SYMBOL_DIRS:=$(GDB_SYMBOL_DIRS)
export GDB_FLAGS=-ex 'py import sys' $(foreach dir,$(PY_SOURCE_DIR),-ex 'py sys.path.append("$(dir)")')\
	$(addprefix -d , $(PY_SOURCE_DIR)) 
export GDB_CALL=$(GDB) $(GDB_FLAGS)
#****************************************************************************************************
#config
#****************************************************************************************************
$(info $(LD_LIBRARY_PATH))	
#****************************************************************************************************
#Application GDB
#****************************************************************************************************
gdb-boot:
	$(GDB_CALL) -ex 'source debug_boot.py'
gdb-tee: 
	$(GDB_CALL) $(RK_DIR)/optee_os/out/arm/core/tee.elf 
gdb-source: 
	$(GDB_CALL) -ex 'source $(SOURCE)'
gdb-ta:
	$(GDB_CALL) -ex 'source debug_ta.py'
gdb-m5env:
	$(GDB_CALL) -ex 'source m5env.py'
gdb-attack:
	$(GDB_CALL) -ex 'source debug_attack.py'
gdb-vscan:
	$(GDB_CALL) -ex 'source gdb/tee_time/vscan.py'
gdb-tee-time:
	$(GDB_CALL) -ex 'source gdb/tee_time/tee_time.py'

gdb-monitor:
	$(GDB_CALL) -ex 'source gdb/tee_time/attack_monitor.py'

gdb-pip:
	$(GDB_TOOLCHAIN_DIR)/bin/pip install $(INSTALL)
	