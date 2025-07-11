-include mk/gcc.mk
CURR_MAKEFILE=$(realpath $(firstword $(MAKEFILE_LIST)))
$(info currfile $(CURR_MAKEFILE))
#***************************************************************
TA_DIR_NAME=host-ta
TARGET_TA=$(HOST_TA)
TA_BINARY=$(HOST_TA_UUID)
#******************************************************************************************************************
#src dir & object (TA)
#******************************************************************************************************************
TA_SRC_FOLDER=src/$(TA_DIR_NAME)/
TA_SRC_LIST=$(wildcard $(TA_SRC_FOLDER)/**/*.c $(TA_SRC_FOLDER)/*.c)
TA_INCLUDE_DIRS=include/$(TA_DIR_NAME) include/ $(GEM5_PATH)/include obj/$(TA_DIR_NAME)/
TA_LIBS=m5
TA_LIB_DIRS=$(GEM5_PATH)/util/m5/build/arm64/out/
TA_DEV_KIT_DIR=$(RK_DIR)/optee_os/out/arm/export-ta_arm64
TA_DEPS=$(RK_PRODUCTS) $(CURR_MAKEFILE) $(TA_SRC_LIST)\
	obj/$(TA_DIR_NAME)/user_ta_header_defines.h
#**************************************************************************
$(shell mkdir -p obj/$(TA_DIR_NAME))
export TA_SRC_LIST:=$(realpath $(TA_SRC_LIST)) 
export TA_INCLUDE_DIRS:=$(realpath $(TA_INCLUDE_DIRS))
export TA_LIBS:=$(TA_LIBS)
export TA_LIB_DIRS:=$(realpath $(TA_LIB_DIRS))
export TA_BASE_PREFIX:=../obj/$(TA_DIR_NAME)/
LDFLAGS=
CFLAGS=-Wno-unused-parameter -Wno-unused-variable
#**************************************************************************
ta:$(TARGET_TA)
bin:
	$(MKDIR) -p bin/
obj/$(TA_DIR_NAME):
	$(MKDIR) -p obj/$(TA_DIR_NAME)
obj/$(TA_DIR_NAME)/user_ta_header_defines.h: |obj/$(TA_DIR_NAME)
	cp ta_mk/host_ta_header_defines.h obj/$(TA_DIR_NAME)/user_ta_header_defines.h
$(TARGET_TA):$(TA_DEPS) | bin
	make -C ta_mk  CROSS_COMPILE=$(CROSS_COMPILE) O=$(realpath bin/) \
	TA_BINARY=$(TA_BINARY) TA_DEV_KIT_DIR=$(realpath $(TA_DEV_KIT_DIR)) \
	LDFLAGS="$(LDFLAGS)" CFLAGS="$(CFLAGS)"
