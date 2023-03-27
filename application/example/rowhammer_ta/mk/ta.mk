-include mk/gcc.mk
#***************************************************************

#******************************************************************************************************************
#src dir & object (TA)
#******************************************************************************************************************

TA_SRC_LIST=$(wildcard src/ta/*.c) $(wildcard src/ta/*/*.c) $(wildcard src/ta/*/*/*.c) $(wildcard src/ta/*/*/*/*.c)
TA_INCLUDE_DIRS=include/ta include/ $(GEM5_PATH)/include
TA_LIBS=m5
TA_LIB_DIRS=$(GEM5_PATH)/util/m5/build/arm64/out/
#**************************************************************************
export TA_SRC_LIST:=$(realpath $(TA_SRC_LIST)) 
export TA_INCLUDE_DIRS:=$(realpath $(TA_INCLUDE_DIRS))
export TA_LIBS:=$(TA_LIBS)
export TA_LIB_DIRS:=$(realpath $(TA_LIB_DIRS))
#**************************************************************************
ta:$(TARGET_TA)
$(TARGET_TA):$(TFA_PRODUCTS)
	$(MKDIR) -p bin/
	make -C ta_mk  CROSS_COMPILE=$(CROSS_COMPILE) O=$(realpath bin/) \
	TA_BINARY=$(TA_BINARY) TA_DEV_KIT_DIR=$(realpath $(TA_DEV_KIT_DIR)) LDFLAGS="" 
	$(MKDIR) -p $(TARGET_DISKS_DIR) 
	$(MKDIR) -p $(TARGET_DISKS_DIR)/ta
	$(CP) $(TARGET_TA) $(TARGET_DISKS_DIR)/ta/