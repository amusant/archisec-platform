
-include mk/config.mk
-include mk/debug.mk
-include mk/rkpi4.mk

.MAIN:disk
.PHONY:$(TARGET_DISK)

disk:
	make -f mk/disk.mk $(TARGET_DISK)
host-se:
	make -f mk/host_se.mk $(TARGET_HOST_SE)
attack:
	make -f mk/disk.mk $(TARGET_ATTACK)
host-ta:
	make -f mk/disk.mk $(HOST_TA)
attack_mod:
	make -f mk/attack_mod.mk
bootrom:
	make -f mk/bootrom.mk 

mmc:
	make -f mk/mmc.mk 
mmc_clean:
	make -f mk/mmc.mk clean
clean:
	make -f mk/clean.mk clean
