
-include mk/debug.mk #contains common.mk
#*******************************************************
#Configuration
#*******************************************************
SOC_CONFIG?=default#O3,atomic,hpi,...
GEM5_MODE?=opt #debug (if you want to debug gem5)
AUTO_GDB_SOURCE?=
AUTO_GDB_CMD?=
AUTO_GDB_NAME?=
#*******************************************************
M5OUT_DIR?=m5out/$(SOC_CONFIG)-default/

#*******************************************************
#Automatic Variable
#*******************************************************
CONFIG_FILE=config/common/arm/main/main.py


CONFIG_CPUS_OPTIONS= --soc-family rockpi4 --soc-config $(SOC_CONFIG) \
 		--add-l1 --add-l2 --autolock-cache
CONFIG_MEM_OPTIONS= 
CONFIG_TRUSTED_MEM_OPTIONS= --trusted-mem-type SimpleMemory
CONFIG_ROWHAMMER_OPTIONS= --rowhammer-enable --rowhammer-threshold 50000\
						--rowhammer-rand-seed 0 --rowhammer-enable-corruption
CONFIG_SEMIHOSTING_OPTIONS=--semi-enable --semi-path system/semihosting/
CONFIG_DISK_OPTIONS=--disk-image $(TARGET_IMG) --disk-mode=virtual

CONFIG_AUTO_GDB_OPTIONS=--auto-gdb-binary=$(GDB_CALL) \
--auto-gdb-source=$(AUTO_GDB_SOURCE) --auto-gdb-cmd=$(AUTO_GDB_CMD) \
--auto-gdb-name=$(AUTO_GDB_NAME)
#--dram-layout :DRAM row placement file for adjacency computatio (not needed)

RESTORE_CPT?=
ifeq ($(RESTORE_CPT),)
RESTORE_CPT_OPTION=--from-bootpoint
else
RESTORE_CPT_OPTION=--from-cpt=$(RESTORE_CPT)
endif

CONFIG_ALL_SYSTEM_OPTIONS=$(CONFIG_TRUSTED_MEM_OPTIONS) $(CONFIG_ROWHAMMER_OPTIONS) \
				$(CONFIG_CPUS_OPTIONS) $(CONFIG_MEM_OPTIONS) $(CONFIG_DISK_OPTIONS)\
				$(CONFIG_SEMIHOSTING_OPTIONS) $(CONFIG_AUTO_GDB_OPTIONS)

CONFIG_OPTIONS= --fast_mode --readfile=m5.rcS  \
				$(CONFIG_ALL_SYSTEM_OPTIONS) $(RESTORE_CPT_OPTION)
				
BOOTPOINT=m5out/boot/bootpoint/m5.cpt
BOOTROM_SRC=$(BOOTLOADER)
BOOTROM=system/binaries/rk3399_bootrom.bin


#******************************************************
#Export for gem5.mk
#******************************************************
export M5OUT_DIR:=$(M5OUT_DIR)
export CONFIG:=$(CONFIG_FILE)
$(info m5out $(M5OUT_DIR))
-include mk/gem5.mk
export DEBUG_FLAGS:=$(DEBUG_FLAGS)
#*******************************************************
$(BOOTROM):$(BOOTROM_SRC)
	mkdir -p system/binaries
	rm -f $(BOOTROM)
	ln -s ../../$(BOOTROM_SRC) $(BOOTROM)

#***********************************************
#BOOTPOINT (quiet boot)
#***********************************************
bootpoint :$(BOOTPOINT) $(BOOTROM)
$(BOOTPOINT):$(RK_PRODUCTS) $(BOOT_SCR) |$(DEPS) $(BOOTROM) 
	make -f mk/gem5.mk fast CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --build-bootpoint" M5OUT_DIR="m5out/boot"
backup_m5out: |$(DEPS) $(BOOTROM)
	make -f mk/gem5.mk fast CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --backup-all-m5out" M5OUT_DIR="m5out/boot"
create_m5out: |$(DEPS) $(BOOTROM)
	make -f mk/gem5.mk fast CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --backup-all-m5out" 
#*******************************************************
#RULE TEST BOOT (w8gdb=Wait GDB)
#*******************************************************
gem5_boot: $(DEPS) $(BOOTROM)
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --build-bootpoint"
gem5_boot_w8gdb: $(BOOTROM)
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --run-fs --wait_for_gdb --build-bootpoint"	
#*******************************************************
#RULE MAIN (w8gdb=Wait GDB)
#*******************************************************
gem5: $(BOOTPOINT) 
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --run-fs "

gem5_w8gdb: $(BOOTPOINT)
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --run-fs  --wait_for_gdb"
