
-include mk/common.mk
#not included in the basic makefile
export PATH:=$(TOOLCHAIN_PATH):$(PATH)

RSA_SIZE=1024
#***************************************************************************************************
DISK_DEPS= $(HOST_TA) \
	$(TARGET_HOST) $(TARGET_ATTACK) \
 	$(TARGET_DISKS_DIR)/private.$(RSA_SIZE).pem mk/disk.mk \
	$(TARGET_DISKS_DIR)/private.4096.pem \
	$(TARGET_DISKS_DIR)/private.2048.pem \
	$(TARGET_DISKS_DIR)/private.1024.pem \
	$(TARGET_DISKS_DIR)/auto.rcS \
	$(ATTACK_MOD) 
.default:$(TARGET_DISK)
.PHONY: $(HOST_TA) $(TARGET_HOST) $(TARGET_ATTACK) $(TARGET_HOST_SE) $(ATTACK_MOD) 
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
$(TARGET_DISKS_DIR)/private.%.pem:
	openssl genrsa -out $@ $*
	openssl rsa -in $@ -pubout -out $(TARGET_DISKS_DIR)/public.$*.pem
#***************************************************************************************************
#Binaries
#*************************************************************************************************** 
$(TARGET_HOST): $(TARGET_DISKS_DIR) $(OPTEE_ELF) $(LINUX_ELF)
	make -f mk/host_mk/host.mk
	$(CP) -f $@ $(TARGET_DISKS_DIR)/
$(TARGET_ATTACK):$(TARGET_DISKS_DIR) $(LINUX_ELF)
	make -f mk/attack_mk/attack.mk
	$(CP) -f $@ $(TARGET_DISKS_DIR)/
$(HOST_TA): $(TARGET_DISKS_DIR)/ta/ $(OPTEE_ELF)
	make -f mk/host_mk/host_ta.mk
	$(CP) -f $@ $(TARGET_DISKS_DIR)/ta/
#$(ATTACK_TA):$(TARGET_DISKS_DIR)/ta/ $(OPTEE_ELF)
#	make -f mk/attack_ta.mk
#	$(CP) -f $@ $(TARGET_DISKS_DIR)/ta/
$(ATTACK_MOD):$(TARGET_DISKS_DIR)/ $(LINUX_ELF)
	make -f mk/attack_mk/attack_mod.mk
	$(CP) -f $@ $(TARGET_DISKS_DIR)/
#**********************************************
#TESTS
#**********************************************
test_sign:$(TARGET_DISKS_DIR)/private.pem
	echo -n  "test message" | openssl dgst -sha1 -sign $(TARGET_DISKS_DIR)/private.pem  | od  -A n -t x1
#***************************************************************************************************
#Disk
#*************************************************************************************************** 
$(TARGET_DISK): $(DISK_DEPS) system/mmc
	rm -f $(TARGET_DISK)
	mke2fs -b 1024  -L "OPTEE-archisec" -d $(TARGET_DISKS_DIR) -r 1 -m 5 -t ext2 -N 0 -O ^64bit $(TARGET_DISK) $(TARGET_DISK_SIZE)
	make -f mk/mmc.mk
fix_disk:
	fsck.ext2 $(TARGET_DISK) -y