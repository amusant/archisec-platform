
-include mk/common.mk
#*******************************************************
#Configuration
#*******************************************************
CPU_COUNT?=4
CPU_TYPE?=hpi#O3,atomic,hpi,...
MEM_SIZE?=8GB 
GEM5_MODE?=opt #debug (if you want to debug gem5)
SIM_MODE?=fs #se or fs
#*******************************************************
M5OUT_DIR?=m5out/$(CPU_TYPE)-$(TIMESTAMP)/

#******************************************************
#SYSTEM CALL MODE
#******************************************************
SE_WORKLOAD=$(TARGET_HOST_SE)
SE_ARGS?=--standalone
SE_ATTACK=$(TARGET_ATTACK)
SE_ATTACK_ARGS?=0x614c0 0x6840 --no-signal
SE_LD_ROOT=$(TFA_TARGETROOT)
#*******************************************************
#Automatic Variable
#*******************************************************
CONFIG_FILE=config/optee_vexpress/optee_main.py


CONFIG_CPUS_OPTIONS= --num-cores $(CPU_COUNT) --cpu-freq 1GHz --cpu $(CPU_TYPE) --add-l2
CONFIG_MEM_OPTIONS= --mem-type DDR3_1600_8x8  --mem-size 8GB 
CONFIG_TRUSTED_MEM_OPTIONS= --trusted-mem-type SimpleMemory
CONFIG_ROWHAMMER_OPTIONS= --rowhammer-enable --rowhammer-threshold 50000\
						--rowhammer-rand-seed 0 --rowhammer-enable-corruption
CONFIG_SE_OPTIONS=--se-ld-root $(SE_LD_ROOT) --se-binary $(SE_WORKLOAD) --se-args='$(SE_ARGS)' --se-binary $(SE_ATTACK) --se-args='$(SE_ATTACK_ARGS)'
CONFIG_SEMIHOSTING_OPTIONS=--semi-enable --semi-path system/semihosting/
CONFIG_DISK_OPTIONS=--disk-image=$(ROOT_DISK) --secondary-disk=$(TARGET_DISK)

#--dram-layout :DRAM row placement file for adjacency computatio (not needed)

CONFIG_ALL_SYSTEM_OPTIONS=$(CONFIG_TRUSTED_MEM_OPTIONS) $(CONFIG_ROWHAMMER_OPTIONS) \
				$(CONFIG_CPUS_OPTIONS) $(CONFIG_MEM_OPTIONS)\
				$(CONFIG_SE_OPTIONS) $(CONFIG_DISK_OPTIONS)\
				$(CONFIG_SEMIHOSTING_OPTIONS)

CONFIG_OPTIONS= --fast_mode --readfile=bash.rcS --mode $(SIM_MODE) \
				$(CONFIG_ALL_SYSTEM_OPTIONS)
				
BOOTPOINT=m5out/boot/bootpoint/m5.cpt

#******************************************************
#Export for gem5.mk
#******************************************************
export M5OUT_DIR:=$(M5OUT_DIR)
export CONFIG:=$(CONFIG_FILE)
$(info m5out $(M5OUT_DIR))
export DEBUG_FLAGS:=$(DEBUG_FLAGS)
#*******************************************************
#PREREQUISITES (FULL SYSTEM)
#*******************************************************
$(TARGET_DISK):
	make -f mk/disk.mk
system/semihosting/devtree.dtb: $(TFA_PRODUCTS) $(GEM5_CL) #mk/config.mk
	$(MKDIR) -p system/semihosting
	make -f mk/gem5.mk opt FLAGS="--outdir=m5out/tmp/" CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --dtb-gen"
	$(MV) m5out/tmp/system.dtb system/semihosting/devtree.dtb
system/semihosting/Image: $(TFA_PRODUCTS)
	$(MKDIR) -p system/semihosting
	rm -f system/semihosting/Image 
	ln -s $(TFA_DIR)/semihosting/Image system/semihosting/Image 
#***********************************************
#BOOTPOINT (quiet boot)
#***********************************************
bootpoint :$(BOOTPOINT)  
$(BOOTPOINT):  system/semihosting/Image  |system/semihosting/devtree.dtb $(TARGET_DISK)
	make -f mk/gem5.mk opt CONFIG_ARGS="$(CONFIG_ALL_SYSTEM_OPTIONS) --build-bootpoint"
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