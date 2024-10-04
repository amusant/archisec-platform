
#GEM5_PATH?=$(realpath $(PWD)/../../../)
OUT_BR=out-br
target=$(OUT_BR)/target/
SCONS?= scons
MKDIR?= mkdir
CP?= cp
RM?= rm
CROSS_COMPILE_64?= aarch64-none-linux-gnu-
M5_BUILD=$(GEM5_PATH)/util/m5

.PHONY:m5
m5:$(target)/usr/bin/m5

#************************************************
#TOOLCHAIN 
#************************************************
arm-toolchain:=$(realpath ../arm-toolchain)
arm-toolchain-local:=$(arm-toolchain)/local
export toolchain_ld:= $(arm-toolchain-local)/aarch64-none-linux-gnu/lib64/:$(arm-toolchain-local)/arm-none-linux-gnueabihf/lib/:$(arm-toolchain-local)/lib/
TOOLCHAIN_SET= PATH=$(realpath $(arm-toolchain-local)/bin):$$PATH \
	LD_LIBRARY_PATH=$$toolchain_ld
TOOLCHAIN_ENV=$(arm-toolchain)/env.sh
$(TOOLCHAIN_ENV):$(arm-toolchain)
	make -C $< all
	make -C $< env.sh

#************************************************
#M5
#************************************************
$(target)/usr/bin/m5: $(TOOLCHAIN_ENV)
	$(RM) -rf $(GEM5_PATH)/util/m5/build                                                          
	$(TOOLCHAIN_SET) $(SCONS) -C $(M5_BUILD) build/arm64/out/m5 arm64.CROSS_COMPILE=$(CROSS_COMPILE_64)
	$(CP) -rf $(M5_BUILD)/build/arm64/out/m5 $@