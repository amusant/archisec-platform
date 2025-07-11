-include mk/gcc.mk
CURR_MAKEFILE=$(realpath $(firstword $(MAKEFILE_LIST)))
$(info currfile $(CURR_MAKEFILE))
#****************************************************************
#Build Configuration
#****************************************************************
MOD_NAME=attack_mod#Main file have to be name $(MOD_NAME).c
ATTACK_LIBS = m m5 


#***************************************************
#tunable flags
#***************************************************
OPTI=-g -O2
WARNING = -Wall
ARCH=

#***************************************************
#Mmodule building
#***************************************************
MODULE_MK_DIR=$(RK_DIR)/linux
KBUILD_DIR=$(realpath $(OBJ_DIR))
#****************************************************************
#src dir & object (ATTACL)
#****************************************************************
A_LIB_DIR:=lib/ $(TEEC_EXPORT)/ $(GEM5_PATH)/ $(GEM5_PATH)/util/m5/build/arm64/out/ \
$(RK_DIR)/out-br/target/usr/lib $(RK_DIR)/out-br/target/usr/lib64
A_LIB_LIST=$(ATTACK_LIBS) $(OP)
A_INCLUDE_DIR+=inc include/ include/$(MOD_NAME)/ $(addsuffix /include,$(A_LIB_DIR)) $(addsuffix /inc,$(A_LIB_DIR)) 
A_SRC_DIR=src/$(MOD_NAME)
OBJ_DIR=obj/$(MOD_NAME)
SRC_LIST_C=$(wildcard $(A_SRC_DIR)/*.c) $(wildcard $(A_SRC_DIR)/*/*.c) $(wildcard $(A_SRC_DIR)/*/*/*.c) $(wildcard $(A_SRC_DIR)/*/*/*/*.c)
SRC_LIST_H=$(wildcard $(A_SRC_DIR)/*.h) $(wildcard $(A_SRC_DIR)/*/*.h) $(wildcard $(A_SRC_DIR)/*/*/*.h) $(wildcard $(A_SRC_DIR)/*/*/*/*.h)
A_SRC_LN_LIST_C=$(patsubst src/%,obj/%,$(SRC_LIST_C)) 
A_SRC_LN_LIST_H=$(patsubst src/%,obj/%,$(SRC_LIST_H)) 
A_DEP=$(wildcard $(addsuffix /*,$(A_INCLUDE_DIR)))
A_COMMON_DEP =$(CURR_MAKEFILE)
#***************************************************************************
#AUTO FLAGS (ATTACK)
#***************************************************************************
DEFINE=  $(COMMON_DEFINE) $(CC_DEFINE)
INCLUDES=$(addsuffix ,$(addprefix -I,$(A_INCLUDE_DIR)))
CFLAGS       = $(OPTI) $(INCLUDES) $(WARNING) -std=gnu11 $(ARCH) 
CXXFLAGS     = $(OPTI) $(INCLUDES) $(WARNING) -fno-exceptions $(ARCH)
ASFLAGS      = -EL $(INCLUDES) $(WARNING)
INCLUDE_LIB_DIR =$(addsuffix , $(addprefix -L,$(A_LIB_DIR))) $(addprefix -L,$(GCC_LIB_DIR)) 	
INCLUDE_LIB =    $(addprefix -l,$(notdir $(ATTACK_LIBS))) $(addprefix -l,$(notdir $(ARCHI_LIBS)))
LD_FLAGS =  $(COMMON_DEFINE) -lc $(INCLUDE_LIB_DIR) $(INCLUDE_LIB)

#MODULE variable
export MOD_OBJS:=$(patsubst $(OBJ_DIR)/%.c,%.o,$(A_SRC_LN_LIST_C))

export MOD_LN_DIR=$(OBJ_DIR)
export MOD_NAME:=$(MOD_NAME)
#****************************************************************************
#building target excecutable (the mounted-copy is automatically rename main)
#****************************************************************************
module: bin/$(MOD_NAME).ko

modules:
	$(MAKE) -C $(MODULE_MK_DIR) ARCH=arm64 modules CROSS_COMPILE=$(CROSS_COMPILE) CC=$(CC) -j8
bin/$(MOD_NAME).ko: $(A_COMMON_DEP) $(A_SRC_LN_LIST_C) $(A_SRC_LN_LIST_H) obj/$(MOD_NAME)/Kbuild
	$(MKDIR) -p $(dir $@)
	
	$(MAKE) -C $(MODULE_MK_DIR) V=1 ARCH=arm64 M=$(KBUILD_DIR) CC=$(CC) CROSS_COMPILE=$(CROSS_COMPILE) -j8
	$(CP) $(OBJ_DIR)/$(MOD_NAME).ko $@


#**********************************************
#object file
#**********************************************
obj/$(MOD_NAME)/Kbuild:$(A_COMMON_DEP) $(LINUX_ELF)
	make -f $(CURR_MAKEFILE) modules
	mkdir -p obj/$(MOD_NAME)/
	echo "#$(SRC_LIST_C)" >$@
	echo "#$(A_SRC_LN_LIST_C)" >>$@
	echo "obj-m  +=  $(MOD_NAME).o" >>$@
	echo "$(MOD_NAME)-y  +=  $(MOD_OBJS)" >>$@
	echo "ccflags-y +=-Wno-error=date-time -DDEBUG">>$@
obj/%.c: src/%.c $(A_COMMON_DEP) 
	$(MKDIR) -p $(dir $@)
	$(RM) -f $@
	$(LN) -s $(realpath $<) $@

obj/%.h: src/%.h $(A_COMMON_DEP) 
	$(MKDIR) -p $(dir $@)
	$(RM) -f $@
	$(LN) -s $(realpath $<) $@

#**********************************************
#Clean
#***********************************************
clean:
	$(MAKE) -C $(MODULE_MK_DIR) M=$(KBUILD_DIR) CC=$(CC) clean
	$(RM) -f bin/$(MOD_NAME).ko
	$(RM) -rf $(OBJ_DIR)
