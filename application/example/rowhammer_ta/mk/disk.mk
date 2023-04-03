
-include mk/common.mk
#not included in the basic makefile
export PATH:=$(TOOLCHAIN_PATH):$(PATH)

TARGET_DISK_SIZE=128M
#***************************************************************************************************
DISK_DEPS=$(wildcard $(TARGET_DISKS_DIR)/*) $(HOST_TA) $(ATTACK_TA)\
	$(TARGET_HOST) $(TARGET_ATTACK) \
 	$(TARGET_DISKS_DIR)/private.pem mk/disk.mk

.default:$(TARGET_DISK)
.PHONY: $(HOST_TA) $(ATTACK_TA) $(TARGET_HOST) $(TARGET_ATTACK)
disk:$(TARGET_DISK)
#***************************************************************************************************
#Content
#*************************************************************************************************** 
$(TARGET_DISKS_DIR)/private.pem:
	openssl genrsa -out $@ 1024
	openssl rsa -in $(TARGET_DISKS_DIR)/private.pem -pubout -out $(TARGET_DISKS_DIR)/public.pem
$(TARGET_HOST): 
	make -f mk/host.mk
$(TARGET_ATTACK):
	make -f mk/attack.mk
$(HOST_TA): 
	make -f mk/host_ta.mk
$(ATTACK_TA): 
	make -f mk/attack_ta.mk
#**********************************************
#TESTS
#**********************************************
test_sign:$(TARGET_DISKS_DIR)/private.pem
	echo -n  "test message" | openssl dgst -sha1 -sign $(TARGET_DISKS_DIR)/private.pem  | od  -A n -t x1
#***************************************************************************************************
#Disk
#*************************************************************************************************** 
$(TARGET_DISK): $(DISK_DEPS) 
	rm -f $(TARGET_DISK)
	mke2fs -b 1024 -L "OPTEE-archisec" -d $(TARGET_DISKS_DIR) -r 1 -m 5 -t ext2 -N 0 -O ^64bit $(TARGET_DISK) $(TARGET_DISK_SIZE)
fix_disk:
	fsck.ext2 $(TARGET_DISK) -y