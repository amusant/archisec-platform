-include mk/common.mk


clean_bin:
	$(RM) -fr bin
	$(RM) -fr obj
clean_img:
	$(RM) -fr system
	$(RM) -fr mnt
clean:
	$(RM) -fr bin
	$(RM) -fr obj
	$(RM) -fr m5out
	$(RM) -fr system
	$(RM) -f $(TARGET_DISK)
	$(RM) -fr mnt
