-include mk/common.mk


gem5: $(TARGET_DISK)
	make -f mk/config.mk auto
gem5:

$(TARGET_DISK): 
	make -f mk/disk.mk $(TARGET_DISK)

clean:
	make -f mk/clean.mk clean