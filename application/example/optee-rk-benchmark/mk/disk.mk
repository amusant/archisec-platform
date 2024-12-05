
-include mk/common.mk
#not included in the basic makefile
export PATH:=$(TOOLCHAIN_PATH):$(PATH)

SPLASH2_BINS=bin/FFT bin/FMM bin/LU bin/BARNES\
	bin/OCEAN bin/RADIOSITY bin/RADIX\
	bin/WATER-SPATIAL
#***************************************************************************************************
DISK_DEPS= $(HOST_TA) \
	$(TARGET_HOST) $(TARGET_ATTACK) \
	mk/disk.mk \
	$(TARGET_DISKS_DIR)/auto.rcS \
	$(BENCHMARK_TARGET_LIST:%=bin/%)
.default:$(TARGET_DISK)
.PHONY: $(SPLASH2_BINS) bin/stream
disk:$(TARGET_DISK)
#***************************************************************************************************
#Content
#*************************************************************************************************** 
$(TARGET_DISKS_DIR):
	$(MKDIR) -p $@ 
$(TARGET_DISKS_DIR)/ta/:
	$(MKDIR) -p $@ 
system/mmc:
	$(MKDIR) -p $@ 
$(TARGET_DISKS_DIR)/auto.rcS: auto.rcS
	$(CP) auto.rcS $(TARGET_DISKS_DIR)/auto.rcS

#***************************************************************************************************
#Binaries
#*************************************************************************************************** 
bin/stream: $(TARGET_DISKS_DIR)
	make -f mk/bench/stream.mk
	$(CP) -f $@ $(TARGET_DISKS_DIR)/
$(SPLASH2_BINS):$(TARGET_DISKS_DIR)
	make -f mk/bench/splash2.mk
	$(CP) -f $@ $(TARGET_DISKS_DIR)/

#***************************************************************************************************
#Disk
#*************************************************************************************************** 
$(TARGET_DISK): $(DISK_DEPS) system/mmc
	rm -f $(TARGET_DISK)
	mke2fs -b 1024  -L "OPTEE-archisec" -d $(TARGET_DISKS_DIR) -r 1 -m 5 -t ext2 -N 0 -O ^64bit $(TARGET_DISK) $(TARGET_DISK_SIZE)
	make -f mk/mmc.mk
fix_disk:
	fsck.ext2 $(TARGET_DISK) -y