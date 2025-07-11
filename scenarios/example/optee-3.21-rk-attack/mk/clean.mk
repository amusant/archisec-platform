-include mk/common.mk

clean_attack:
	make -f mk/attack.mk clean

clean_host:
	make -f mk/host.mk clean


clean_attack_mod:
	make -f mk/attack_mod.mk clean

clean_bin:
	$(RM) -fr bin
	$(RM) -fr obj
	$(RM) -fr lib
clean_img:
	$(RM) -fr mnt
clean_mmc:
	make -f mk/mmc.mk clean

deep_clean:
	$(RM) -fr bin
	$(RM) -fr obj
	$(RM) -fr m5out
	$(RM) -f $(TARGET_DISK)
	$(RM) -fr mnt
