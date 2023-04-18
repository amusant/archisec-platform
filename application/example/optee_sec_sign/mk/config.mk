
-include mk/common.mk
#*******************************************************
#Configuration
#*******************************************************
CPU_COUNT?=4
CPU_TYPE?=atomic#O3,atomic,hpi,...
MEM_SIZE?=8GB 
GEM5_MODE?=opt #debug (if you want to debug gem5)
#*******************************************************
M5OUT_DIR?=m5out/$(CPU_TYPE)-$(TIMESTAMP)/

#*******************************************************
#Automatic Variable
#*******************************************************
CONFIG_FILE=optee_main.py


CONFIG_CPUS_OPTIONS= --num-cores $(CPU_COUNT) --cpu-freq 1GHz --cpu $(CPU_TYPE)
CONFIG_MEM_OPTIONS= --mem-type DDR3_1600_8x8  --mem-size 8GB 
CONFIG_TRUSTED_MEM_OPTIONS= --trusted-mem-type SimpleMemory
CONFIG_ROWHAMMER_OPTIONS= --rowhammer-enable --rowhammer-threshold 50000\
						--rowhammer-rand-seed 0 --rowhammer-enable-corruption

#--dram-layout :DRAM row placement file for adjacency computatio (not needed)

CONFIG_OPTIONS= --fast_mode\
				$(CONFIG_TRUSTED_MEM_OPTIONS) $(CONFIG_ROWHAMMER_OPTIONS) \
				$(CONFIG_CPUS_OPTIONS) $(CONFIG_MEM_OPTIONS)\
				--semi-enable --semi-path system/semihosting/ \
				--disk-image=$(ROOT_DISK) --secondary-disk=$(TARGET_DISK) \
				--readfile=bash.rcS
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
#PREREQUISITES
#*******************************************************
system/semihosting/devtree.dtb: mk/config.mk $(TFA_PRODUCTS) $(GEM5_CL)
	$(MKDIR) -p system/semihosting
	$(GEM5_CL) -v --outdir=m5out/tmp/ $(CONFIG_FILE) $(CONFIG_OPTIONS) --dtb-gen 
	$(MV) m5out/tmp/system.dtb system/semihosting/devtree.dtb
system/semihosting/Image: $(TFA_PRODUCTS)
	$(MKDIR) -p system/semihosting
	rm -f system/semihosting/Image 
	ln -s $(TFA_DIR)/semihosting/Image system/semihosting/Image 
#***********************************************
#BOOTPOINT (quiet boot)
#***********************************************
bootpoint :$(BOOTPOINT) 
$(BOOTPOINT): system/semihosting/Image |system/semihosting/devtree.dtb 
	make -f mk/gem5.mk opt CONFIG_ARGS="$(CONFIG_OPTIONS) --build-bootpoint"
#*******************************************************
#RULE (w8gdb=Wait GDB)
#*******************************************************
gem5: $(BOOTPOINT) 
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --from-bootpoint"
gem5_boot: 
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS)"
gem5_w8gdb: $(BOOTPOINT)
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --from-bootpoint --wait_for_gdb"
gem5_boot_w8gdb: 
	make -f mk/gem5.mk $(GEM5_MODE) CONFIG_ARGS="$(CONFIG_OPTIONS) --wait_for_gdb --build-bootpoint"