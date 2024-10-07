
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
arm-toolchain:=$(realpath toolchains)
arm-toolchain-local:=$(arm-toolchain)/local
export toolchain_ld:= $(arm-toolchain-local)/lib64/:$(arm-toolchain)/aarch64/aarch64-none-linux-gnu/lib64:$(arm-toolchain)/aarch64/aarch64-none-linux-gnu/libc/lib64
TOOLCHAIN_SET= PATH=$(realpath $(arm-toolchain)/aarch64/bin):$$PATH \
	LD_LIBRARY_PATH=$$toolchain_ld


#************************************************
#M5
#************************************************
$(target)/usr/bin/m5: $(TOOLCHAIN_ENV)
	$(RM) -rf $(GEM5_PATH)/util/m5/build                                                          
	$(TOOLCHAIN_SET) $(SCONS) -C $(M5_BUILD) build/arm64/out/m5 arm64.CROSS_COMPILE=$(CROSS_COMPILE_64)
	$(CP) -rf $(M5_BUILD)/build/arm64/out/m5 $@