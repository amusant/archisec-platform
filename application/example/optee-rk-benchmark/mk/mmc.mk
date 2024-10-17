-include mk/common.mk
#******************************************************************
#Build a MMC image for gem5 and the rockpi4
#******************************************************************
LINUX_PATH		= $(RK_DIR)/linux/
UBOOT_PATH		= $(RK_DIR)/u-boot/
ROOT_EXT2 		= system/mmc/rootfs.ext2
BOOT_IMG		= $(TARGET_IMG)
BOOT_IMG_NO_USER		= system/mmc/rockpi4_no_user.img
USER_EXT2		= $(TARGET_DISK)
USER_SIZE		= $(TARGET_DISK_SIZE)
LINUX_MODULES	= n
IMAGE?=Image
LINUX_KERNEL = $(LINUX_PATH)/arch/arm64/boot/$(IMAGE)

INIT_D_M5= system/S99auto_m5_rcS.sh

MKIMAGE= LD_LIBRARY_PATH=$(RK_DIR)/toolchains/local/lib64 $(UBOOT_PATH)/tools/mkimage
PARTED=$(RK_DIR)/out-br/host/sbin/parted
SGDISK=$(RK_DIR)/out-br/host/sbin/sgdisk
E2CP=$(RK_DIR)/out-br/host/bin/e2cp
E2MKDIR=$(RK_DIR)/out-br/host/bin/e2mkdir
MKE2FS=$(RK_DIR)/out-br/host/bin/mke2fs
E2FSCK=$(RK_DIR)/out-br/host/sbin/e2fsck

BOOT_SCR = system/boot.scr

DTB=system/fixed.dtb

2GB_CARD_EXACT_SIZE_KB=1931264
1GB_CARD_EXACT_SIZE_KB=983040
512MB_SIZE_KB=512000
256MB_SIZE_KB=256000

#DTB=$(LINUX_PATH)/arch/arm64/boot/dts/rockchip/rk3399-rock-pi-4b.dtb
################################################################
BR2_TARGET_ROOTFS_EXT2_SIZE = 112M
rootfs-size-kib := $(shell echo $(BR2_TARGET_ROOTFS_EXT2_SIZE) | sed 's/M/*1024/')
user-size-kib := $(shell echo $(USER_SIZE) | sed 's/M/*1024/')
p5-end-kib := $(shell echo $$((12288 + $(rootfs-size-kib))))
p6-end-kib := $(shell echo $$(($(p5-end-kib)+$(user-size-kib))))
img-size-kib := $(shell echo $$(($(p6-end-kib) + 1024)))
img-size-kib := $(shell echo $$(($(1GB_CARD_EXACT_SIZE_KB))))
 
default:$(BOOT_IMG) $(BOOT_IMG).gz $(BOOT_IMG).zip
mmc_no_user:$(BOOT_IMG_NO_USER)
export LD_LIBRARY_PATH:=
system/mmc/:
	mkdir -p $@
system/fixed.dtb:system/fixed.dts
	dtc $< -o $@
$(ROOT_EXT2):$(RK_DIR)/out-br/images/rootfs.ext2
	cp $< $@
%.scr:%.utxt
	$(MKIMAGE) -T script -n 'RK3399 test' -d $< $@
%.gz:%
	@echo "Compressing Image"
	gzip -f -k $<
%.zip:%
	@echo "Compressing Image"
	rm -f $@
	zip -jq $@ $<

$(BOOT_IMG):system/mmc mk/mmc.mk $(INIT_D_M5) $(ROOT_EXT2) system/fixed.dtb $(BOOT_SCR) $(USER_EXT2)
	echo $(LD_LIBRARY_PATH)
	rm -f $@
	truncate -s $(img-size-kib)KiB $@
	$(PARTED) -s $@ \
		unit kiB \
		mklabel gpt \
		mkpart idbloader 32 4032 \
		mkpart primary fat32 4032 4096 \
		mkpart primary fat32 4096 8192 \
		mkpart uboot 8192 12288 \
		mkpart root fat32 12288 $(p5-end-kib) \
		mkpart user ext2 $(p5-end-kib) $(p6-end-kib) \
		print  quit || true
	dd if=$(UBOOT_PATH)/idbloader.img of=$@ bs=1kiB seek=32 conv=notrunc
	dd if=$(UBOOT_PATH)/u-boot.itb of=$@ bs=1kiB seek=8192 conv=notrunc
	
	$(E2MKDIR) $(ROOT_EXT2):/boot
	$(E2CP) $(LINUX_KERNEL) $(ROOT_EXT2):/boot
	$(E2CP) $(DTB) $(ROOT_EXT2):/boot/rk3399-rock-pi-4b.dtb
	$(E2CP) $(BOOT_SCR) $(ROOT_EXT2):/boot
	$(E2CP) $(INIT_D_M5) $(ROOT_EXT2):/etc/init.d/
	$(E2FSCK) $(ROOT_EXT2)
	$(E2FSCK) $(USER_EXT2)
	dd if=$(ROOT_EXT2) of=$@ bs=1kiB seek=12288 conv=notrunc
	dd if=$(USER_EXT2) of=$@ bs=1kiB seek=$(p5-end-kib) conv=notrunc
	$(SGDISK) -u 5:17d61bff-8fdc-4089-b675-9be21b9f6ac7 $@
	$(PARTED) -s $@ unit kiB print|| true
	$(SGDISK) -v $@
$(BOOT_IMG_NO_USER):system/mmc mk/mmc.mk $(INIT_D_M5) $(ROOT_EXT2) system/fixed.dtb $(BOOT_SCR)
	echo $(LD_LIBRARY_PATH)
	rm -f $@
	truncate -s $(img-size-kib)KiB $@
	$(PARTED) -s $@ \
		unit kiB \
		mklabel gpt \
		mkpart idbloader 32 4032 \
		mkpart primary fat32 4032 4096 \
		mkpart primary fat32 4096 8192 \
		mkpart uboot 8192 12288 \
		mkpart root fat32 12288 $(p5-end-kib) \
		print  quit || true
	dd if=$(UBOOT_PATH)/idbloader.img of=$@ bs=1kiB seek=32 conv=notrunc
	dd if=$(UBOOT_PATH)/u-boot.itb of=$@ bs=1kiB seek=8192 conv=notrunc
	$(E2MKDIR) $(ROOT_EXT2):/boot
	$(E2CP) $(LINUX_KERNEL) $(ROOT_EXT2):/boot
	$(E2CP) $(DTB) $(ROOT_EXT2):/boot/rk3399-rock-pi-4b.dtb
	$(E2CP) $(BOOT_SCR) $(ROOT_EXT2):/boot
	$(E2CP) $(INIT_D_M5) $(ROOT_EXT2):/etc/init.d/
	dd if=$(ROOT_EXT2) of=$@ bs=1kiB seek=12288 conv=notrunc
	$(SGDISK) -u 5:17d61bff-8fdc-4089-b675-9be21b9f6ac7 $@
	$(PARTED) -s $@ unit kiB print|| true
	$(SGDISK) -v $@

original_mmc:system/mmc/ mk/mmc.mk system/fixed.dtb
	echo $(LD_LIBRARY_PATH)
	rm -f $(BOOT_IMG)
	truncate -s $(img-size-kib)KiB $(BOOT_IMG)
	parted -s $(BOOT_IMG) \
		unit kiB \
		mklabel gpt \
		mkpart idbloader 32 4032 \
		mkpart primary fat32 4032 4096 \
		mkpart primary fat32 4096 8192 \
		mkpart uboot 8192 12288 \
		mkpart root fat32 12288 $(p5-end-kib)
	sgdisk -u 5:17d61bff-8fdc-4089-b675-9be21b9f6ac7 $(BOOT_IMG)
	dd if=$(UBOOT_PATH)/idbloader.img of=$(BOOT_IMG) bs=1kiB seek=32 conv=notrunc
	dd if=$(UBOOT_PATH)/u-boot.itb of=$(BOOT_IMG) bs=1kiB seek=8192 conv=notrunc
	e2mkdir $(ROOT_EXT2):/boot
	e2cp $(LINUX_KERNEL) $(ROOT_EXT2):/boot
	e2cp $(BOOT_SCR) $(ROOT_EXT2):/boot
	e2cp $(DTB) $(ROOT_EXT2):/boot/rk3399-rock-pi-4b.dtb
	dd if=$(ROOT_EXT2) of=$(BOOT_IMG) bs=1kiB seek=12288 conv=notrunc

clean:
	rm -rf $(BOOT_IMG) $(BOOT_IMG_NO_USER) $(BOOT_SCR) system/fixed.dtb $(ROOT_EXT2) $(BOOT_IMG).gz
