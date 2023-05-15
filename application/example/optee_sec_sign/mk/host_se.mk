-include mk/gcc.mk
#not included in the basic makefile

#****************************************************************
#Build Configuration
#****************************************************************
HOST_LIBS = m5 mbedtls ssl crypto#handle Manually 

#***************************************************
#tunable flags
#***************************************************
OPTI=-g -O0
WARNING = -Wall
ARCH= -mabi=lp64 -march=armv8.1-a
COMMON_DEFINE=-DNAME=host_se
#****************************************************************
#src dir & object (HOST)
#****************************************************************
H_LIB_DIR:=lib/ $(TEEC_EXPORT)/ $(GEM5_PATH)/ $(GEM5_PATH)/util/m5/build/arm64/out/ \
	$(TFA_DIR)/out-br/target/usr/lib $(TFA_DIR)/out-br/target/usr/lib64\
	$(TFA_DIR)/optee_os/out/arm/export-ta_arm64/lib/\
	$(TFA_DIR)/optee_os/out/arm/ta_arm64-lib/libmbedtls/\
	$(TFA_DIR)/optee_os/out/arm/core-lib/libmbedtls/
	
H_LIB_LIST=$(HOST_LIBS) 
H_INCLUDE_DIR+=inc include/ include/host-se \
	$(addsuffix /include,$(H_LIB_DIR)) $(addsuffix /inc,$(H_LIB_DIR))\
	$(TFA_DIR)/optee_os/lib/libmbedtls/mbedtls/include/\
	$(TFA_DIR)/optee_os/lib/libmbedtls/include/
H_SRC_DIR=src/host-se/
H_SRC_LIST_C=$(wildcard $(H_SRC_DIR)/*.c) $(wildcard $(H_SRC_DIR)/*/*.c) $(wildcard $(H_SRC_DIR)*/*/*.c) $(wildcard $(H_SRC_DIR)/*/*/*/*.c)
H_SRC_LIST_CXX=$(wildcard $(H_SRC_DIR)/*.cpp) $(wildcard $(H_SRC_DIR)/*/*.cpp) $(wildcard $(H_SRC_DIR)*/*/*.cpp) $(wildcard $(H_SRC_DIR)/*/*/*/*.cpp)
H_OBJ_LIST=$(patsubst %.c,%.o,$(patsubst src/%,obj/%,$(H_SRC_LIST_C))) $(patsubst %.cpp,%.o,$(patsubst src/%,obj/%,$(H_SRC_LIST_CXX)))
H_OBJ_LD_LIST=$(H_OBJ_LIST)
H_DEP=$(wildcard $(addsuffix /*,$(H_INCLUDE_DIR)))
H_COMMON_DEP =mk/host_se.mk

#***************************************************************************
#AUTO FLAGS (HOST)
#***************************************************************************
DEFINE=  $(COMMON_DEFINE) $(CC_DEFINE)
INCLUDES=$(addsuffix ,$(addprefix -I,$(H_INCLUDE_DIR)))
CFLAGS       = $(OPTI) $(INCLUDES) $(WARNING) -std=c11 $(ARCH)
CXXFLAGS     = $(OPTI) $(INCLUDES) $(WARNING) -fno-exceptions $(ARCH)
ASFLAGS      = -EL $(INCLUDES) $(WARNING)
INCLUDE_LIB_DIR =$(addsuffix , $(addprefix -L,$(H_LIB_DIR))) $(addprefix -L,$(GCC_LIB_DIR)) 	
INCLUDE_LIB =    $(addprefix -l,$(notdir $(HOST_LIBS))) $(addprefix -l,$(notdir $(ARCHI_LIBS)))
LD_FLAGS = -g $(COMMON_DEFINE) -lc 

#****************************************************************************
#building target excecutable (the mounted-copy is automatically rename main)
#****************************************************************************
.phony: host-se
host-se: $(TARGET_HOST_SE)

$(TARGET_HOST_SE): $(H_OBJ_LD_LIST) $(H_COMMON_DEP) 
	$(MKDIR) -p $(dir $@)
	$(CC) $(LD_FLAGS) -o $@  $(H_OBJ_LD_LIST) $(INCLUDE_LIB_DIR) $(INCLUDE_LIB) 
#**********************************************
#object files
#**********************************************
lib/%.a: phony_rule
	$(MAKE) -C ../../$(dir $@)
	
obj/%.o: src/%.c $(H_COMMON_DEP) $(H_DEP)
	$(MKDIR) -p $(dir $@)
	$(CC) $(CFLAGS) $(DEFINE) -o $@ -c $< 

obj/%.o: src/%.cpp $(H_COMMON_DEP) $(H_DEP)
	$(MKDIR) -p $(dir $@)
	$(CXX) $(CXXFLAGS) $(DEFINE) -o $@ -c $< 