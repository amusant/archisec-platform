-include mk/gcc.mk
CURR_MAKEFILE=$(realpath $(firstword $(MAKEFILE_LIST)))
$(info currfile $(CURR_MAKEFILE))
#****************************************************************
#Build Configuration
#****************************************************************

ATTACK_LIBS = m m5 pthread

#***************************************************
#tunable flags
#***************************************************
OPTI=-g -O2  -rdynamic -funwind-tables -fno-omit-frame-pointer
WARNING = -Wall
ARCH= -march=armv8-a 

#****************************************************************
#src dir & object (ATTACL)
#****************************************************************
A_LIB_DIR:=lib/ $(GEM5_PATH)/ $(GEM5_PATH)/util/m5/build/arm64/out/ \
$(RK_DIR)/out-br/target/usr/lib $(RK_DIR)/out-br/target/usr/lib64
A_LIB_LIST=$(ATTACK_LIBS) $(OP)
A_INCLUDE_DIR+=inc include/ include/attack/ $(addsuffix /include,$(A_LIB_DIR)) $(addsuffix /inc,$(A_LIB_DIR)) 
A_SRC_DIR=src/attack/
A_OBJ_DIR=obj/attack/
A_SRC_LIST_C=$(wildcard $(A_SRC_DIR)/*.c) $(wildcard $(A_SRC_DIR)/*/*.c) $(wildcard $(A_SRC_DIR)*/*/*.c) $(wildcard $(A_SRC_DIR)/*/*/*/*.c)
A_SRC_LIST_CXX=$(wildcard $(A_SRC_DIR)/*.cpp) $(wildcard $(A_SRC_DIR)/*/*.cpp) $(wildcard $(A_SRC_DIR)*/*/*.cpp) $(wildcard $(A_SRC_DIR)/*/*/*/*.cpp)
A_OBJ_LIST=$(patsubst %.c,%.o,$(patsubst src/%,obj/%,$(A_SRC_LIST_C))) $(patsubst %.cpp,%.oo,$(patsubst src/%,obj/%,$(A_SRC_LIST_CXX)))
A_OBJ_LD_LIST=$(A_OBJ_LIST)
A_DEP=$(wildcard $(addsuffix /*,$(A_INCLUDE_DIR)))
A_COMMON_DEP =$(CURR_MAKEFILE)
A_BIN_DEP=
#***************************************************************************
#AUTO FLAGS (ATTACK)
#***************************************************************************
DEFINE=  $(COMMON_DEFINE) $(CC_DEFINE)
INCLUDES=$(addsuffix ,$(addprefix -I,$(A_INCLUDE_DIR)))
CFLAGS       = $(OPTI) $(INCLUDES) $(WARNING) -std=gnu11 $(ARCH)
CXXFLAGS     = $(OPTI) $(INCLUDES) $(WARNING)  -std=c++17 -fexceptions $(ARCH)
ASFLAGS      = -EL $(INCLUDES) $(WARNING)
INCLUDE_LIB_DIR =$(addsuffix , $(addprefix -L,$(A_LIB_DIR))) $(addprefix -L,$(GCC_LIB_DIR)) 	
INCLUDE_LIB =    $(addprefix -l,$(notdir $(ATTACK_LIBS))) $(addprefix -l,$(notdir $(ARCHI_LIBS)))
LD_FLAGS =  $(COMMON_DEFINE) -lc -rdynamic -funwind-tables -fno-omit-frame-pointer
#****************************************************************************
#building target excecutable (the mounted-copy is automatically rename main)
#****************************************************************************

.PHONY: attack 
attack: $(TARGET_ATTACK)

$(TARGET_ATTACK): $(A_OBJ_LD_LIST) $(A_COMMON_DEP) $(A_BIN_DEP)
	$(MKDIR) -p $(dir $@)
	$(CXX) $(LD_FLAGS) -o $@  $(A_OBJ_LD_LIST) $(INCLUDE_LIB_DIR) $(INCLUDE_LIB) 
lib/libteec.so: $(TEEC_EXPORT)/lib/libteec.so 
	rm -f lib/libteec.so
	$(MKDIR) -p lib
	ln -s $(realpath $(TEEC_EXPORT)/lib/libteec.so) lib/libteec.so
#**********************************************
#object files
#**********************************************
lib/%.a: phony_rule
	$(MAKE) -C ../../$(dir $@)
	
obj/%.o: src/%.c $(A_COMMON_DEP) $(A_DEP)
	$(MKDIR) -p $(dir $@)
	$(CC) $(CFLAGS) -l$(dir src/%.c) $(DEFINE) -o $@ -c $< 

obj/%.oo: src/%.cpp $(A_COMMON_DEP) $(A_DEP)
	$(MKDIR) -p $(dir $@)
	$(CXX) $(CXXFLAGS) $(DEFINE) -o $@ -c $< 

#**********************************************
#Clean
#***********************************************
clean:
	rm -rf $(A_OBJ_DIR)