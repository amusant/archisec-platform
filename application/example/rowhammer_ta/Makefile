-include mk/config.mk
-include mk/debug.mk
.default:disk
.PHONY:$(TARGET_DISK)

disk:
	make -f mk/disk.mk $(TARGET_DISK)
	
host_ta: 
	make -f mk/host_ta.mk
attack_ta: 
	make -f mk/attack_ta.mk
clean:
	make -f mk/clean.mk clean