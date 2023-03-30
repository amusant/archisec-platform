-include mk/common.mk
-include mk/debug.mk
.PHONY:$(TARGET_DISK)

disk:
	make -f mk/disk.mk $(TARGET_DISK)
	
gem5: disk
	make -f mk/config.mk auto

host_ta: 
	make -f mk/host_ta.mk
attack_ta: 
	make -f mk/attack_ta.mk
clean:
	make -f mk/clean.mk clean