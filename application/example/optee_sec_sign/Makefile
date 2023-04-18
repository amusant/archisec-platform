-include mk/config.mk
-include mk/debug.mk
.default:disk
.PHONY:$(TARGET_DISK)

disk:
	make -f mk/disk.mk $(TARGET_DISK)
	
clean:
	make -f mk/clean.mk clean