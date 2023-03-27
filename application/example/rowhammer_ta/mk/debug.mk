-include Makefile
GDB 		= $(CROSS_COMPILE)gdb$(SUFFIX)

#***************************************************************************
#GDB
#***************************************************************************
GDB_PORT?=7000
BOOT_SYMBOL_FILES= $(TFA_DIR)/optee_os/out/arm/core/tee.elf $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl2/bl2.elf\
 $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl1/bl1.elf $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl31/bl31.elf\
  $(TFA_DIR)/trusted-firmware-a/build/fvp/debug/bl2u/bl2u.elf $(TFA_DIR)/linux/vmlinux $(TFA_DIR)/u-boot/u-boot
   
BOOT_SYMBOL_DIR=$(TFA_DIR)/optee_os $(TFA_DIR)/trusted-firmware-a $(TFA_DIR)/u-boot $(PWD)/gdb
GDB_FLAGS= -ex 'set confirm off'  $(addprefix -ex 'dir ,$(addsuffix ',$(BOOT_SYMBOL_DIR)))\
	$(subst >, ,$(addprefix -ex 'add-symbol-file ,$(addsuffix ',$(BOOT_SYMBOL_FILES)))) \
	-ex 'add-symbol-file $(TFA_DIR)/u-boot/u-boot 0xfef65000 '\
	-ex 'set remote Z-packet on'

#***************************************************************************
#Application GDB
#***************************************************************************
tee_gdb: 
	cd $(M5OUT_DIR) && $(GDB) $(GDB_FLAGS) $(TFA_DIR)/optee_os/out/arm/core/tee.elf -ex 'set $$gdb_port=$(GDB_PORT)' -ex 'eval "target remote localhost:%u",$$gdb_port'
target_gdb: 
	cd $(M5OUT_DIR) && $(GDB) -ex 'dir $(PWD)/gdb' -ex 'set remote Z-packet on' -ex 'set $$gdb_port=$(GDB_PORT)' -ex 'eval "target remote localhost:%u",$$gdb_port' -ex 'source $(SOURCE)'