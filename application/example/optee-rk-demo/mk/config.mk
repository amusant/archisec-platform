
-include mk/common.mk
#*******************************************************
#Configuration
#*******************************************************
CPU_COUNT?=4
CPU_TYPE?=fast#O3,atomic,hpi,...
MEM_SIZE?=8GB 
GEM5_MODE?=opt #debug (if you want to debug gem5)
#*******************************************************
M5OUT_DIR?=m5out/$(CPU_TYPE)-$(TIMESTAMP)/

#*******************************************************
#Automatic Variable
#*******************************************************
CONFIG_FILE=optee_main.py


CONFIG_CPUS_OPTIONS= --cpu $(CPU_TYPE) --add-l1 --add-l2
CONFIG_MEM_OPTIONS= --mem-type DDR3_1600_8x8 
CONFIG_TRUSTED_MEM_OPTIONS= --trusted-mem-type SimpleMemory
CONFIG_ROWHAMMER_OPTIONS= --rowhammer-enable --rowhammer-threshold 50000\
						--rowhammer-rand-seed 0 --rowhammer-enable-corruption
CONFIG_SEMIHOSTING_OPTIONS=--semi-enable --semi-path system/semihosting/
CONFIG_DISK_OPTIONS=--secondary-disk=$(TARGET_DISK) --root-img=$(ROOT_IMAGE)

#--dram-layout :DRAM row placement file for adjacency computatio (not needed)

CONFIG_ALL_SYSTEM_OPTIONS=$(CONFIG_TRUSTED_MEM_OPTIONS) $(CONFIG_ROWHAMMER_OPTIONS) \
				$(CONFIG_CPUS_OPTIONS) $(CONFIG_MEM_OPTIONS) $(CONFIG_DISK_OPTIONS)\
				$(CONFIG_SEMIHOSTING_OPTIONS)

CONFIG_OPTIONS= --fast_mode --readfile=bash.rcS  \
				$(CONFIG_ALL_SYSTEM_OPTIONS)
				
BOOTPOINT=m5out/boot/bootpoint/m5.cpt

#******************************************************
#Export for gem5.mk
#******************************************************
export M5OUT_DIR:=$(M5OUT_DIR)
export CONFIG:=$(CONFIG_FILE)
$(info m5out $(M5OUT_DIR))
-include mk/gem5.mk
export DEBUG_FLAGS:=$(DEBUG_FLAGS)
#*******************************************************
#PREREQUISITES (FULL SYSTEM)
#*******************************************************

DEPS=system/binaries/FlashBoot system/semihosting/rockpi4.img system/binaries/FlashData \
 system/binaries/rk3399_usbplug_v1.1 system/binaries/rk3399_ddr_800MHz_v \
system/binaries/bl31_0x00040000.bin system/binaries/bl31_0xff8c0000.bin\
system/binaries/bl31_0xff3b0000.bin system/binaries/tee_0x30000000.bin\
system/binaries/u-boot-nodtb.bin system/binaries/bl31_0xff3b0000.bin system/binaries/u-boot.dtb\
system/binaries/u-boot-dtb.bin system/binaries/u-boot-spl.bin system/binaries/u-boot-tpl.bin


system/binaries/%: $(RK_DIR)/out/%
	$(MKDIR) -p system/binaries/
	rm -f $@
	ln -s $< $@
system/binaries/%: $(RK_DIR)/u-boot/%
	$(MKDIR) -p system/binaries/
	rm -f $@
	ln -s  $< $@
system/binaries/%: $(RK_DIR)/u-boot/spl/%
	$(MKDIR) -p system/binaries/
	rm -f $@
	ln -s  $< $@
system/binaries/%: $(RK_DIR)/u-boot/tpl/%
	$(MKDIR) -p system/binaries/
	rm -f $@
	ln -s  $< $@
system/semihosting/%: $(RK_DIR)/out/%
	$(MKDIR) -p system/semihosting/
	rm -f $@
	ln -s  $< $@


#***********************************************
#BOOTPOINT (quiet boot)
#***********************************************
bootpoint :$(BOOTPOINT) 
$(BOOTPOINT): |$(DEPS)
	make -f mk/gem5.mk opt CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --build-bootpoint"
#*******************************************************
#RULE (w8gdb=Wait GDB)
#*******************************************************
gem5: $(BOOTPOINT) 
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --from-bootpoint"
gem5_boot: $(DEPS)
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS)"
gem5_bootgdb: $(DEPS)
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --wait_for_gdb "
gem5_w8gdb: $(BOOTPOINT)
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --from-bootpoint --wait_for_gdb"
gem5_boot_w8gdb: 
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --wait_for_gdb --build-bootpoint"