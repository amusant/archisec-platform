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

PY_SOURCE_DIR= gdb 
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
export GDB_FLAGS=
export GDB_CALL=$(GDB) 
GDB_PYTHONPATH:=gdb/:./
#****************************************************************************************************
#config
#****************************************************************************************************
$(info $(LD_LIBRARY_PATH))	
#****************************************************************************************************
#Application GDB
#****************************************************************************************************
gdb-boot:
	PYTHONPATH=$(GDB_PYTHONPATH) $(GDB_CALL) $(GDB_FLAGS) -ex 'source gdb/debug_boot.py' 
 
gdb-source: 
	PYTHONPATH=$(GDB_PYTHONPATH) $(GDB_CALL) -ex 'source $(SOURCE)'
gdb-tee-time:
	PYTHONPATH=$(GDB_PYTHONPATH) $(GDB_CALL) -ex 'source gdb/tee_time/tee_time.py'

gdb-args:
	PYTHONPATH=$(GDB_PYTHONPATH) $(GDB_CALL) $(ARGS)

gdb-pip:
	$(GDB_TOOLCHAIN_DIR)/bin/pip install $(INSTALL)
	