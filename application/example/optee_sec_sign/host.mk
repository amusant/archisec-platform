-include Makefile
#*******************************************************
#compatibility mode for windows and linux
#*******************************************************
ARCH          ?= aarch64
CROSS_COMPILE ?= aarch64-none-linux-gnu-
SUFFIX:=
test:= $(shell $(CROSS_COMPILE)gcc.exe --version 2>/dev/null)
ifdef test
test:= $(shell $(CROSS_COMPILE)gcc --version 2>/dev/null)
$(info Windows toolchain found)
ifdef test  
$(info linux toolchain also found : choosing it)
else
SUFFIX:=.exe
endif
else
$(info Windows toolchain not found)
SUFFIX:=
endif
#****************************************
#runable
#****************************************
AS          = $(CROSS_COMPILE)as$(SUFFIX)
LD          = $(CROSS_COMPILE)ld$(SUFFIX)
CC          = $(CROSS_COMPILE)gcc$(SUFFIX)
CXX         = $(CROSS_COMPILE)g++$(SUFFIX)
CPP         = $(CROSS_COMPILE)cpp$(SUFFIX)
AR          = $(CROSS_COMPILE)ar$(SUFFIX)
NM          = $(CROSS_COMPILE)nm$(SUFFIX)
STRIP       = $(CROSS_COMPILE)strip$(SUFFIX)
OBJCOPY     = $(CROSS_COMPILE)objcopy$(SUFFIX)
OBJDUMP     = $(CROSS_COMPILE)objdump$(SUFFIX)
RANLIB      = $(CROSS_COMPILE)ranlib$(SUFFIX)
GDB 		= $(CROSS_COMPILE)gdb$(SUFFIX)
GCC_LIB_DIR		 = $(CROSS_COMPILE:-=)/libc 
#***************************************************
#tunable flags
#***************************************************
OPTI=-g -O2
WARNING = -Wall
ARCH= -mabi=lp64 -march=armv8.1-a

#****************************************************************
#src dir & object (HOST)
#****************************************************************
H_LIB_DIR:=lib/ $(TEEC_EXPORT)/ $(GEM5_PATH)/ $(GEM5_PATH)/util/m5/build/arm64/out/ \
$(TFA_DIR)/out-br/target/usr/lib $(TFA_DIR)/out-br/target/usr/lib64
H_LIB_LIST=$(HOST_LIBS) $(H_ARCHI_LIBS)
H_INCLUDE_DIR+=inc include/ host $(addsuffix /include,$(H_LIB_DIR)) $(addsuffix /inc,$(H_LIB_DIR)) 
H_SRC_DIR=src/host/
H_SRC_LIST_C=$(wildcard $(H_SRC_DIR)/*.c) $(wildcard $(H_SRC_DIR)/*/*.c) $(wildcard $(H_SRC_DIR)*/*/*.c) $(wildcard $(H_SRC_DIR)/*/*/*/*.c)
H_SRC_LIST_CXX=$(wildcard $(H_SRC_DIR)/*.cpp) $(wildcard $(H_SRC_DIR)/*/*.cpp) $(wildcard $(H_SRC_DIR)*/*/*.cpp) $(wildcard $(H_SRC_DIR)/*/*/*/*.cpp)
H_OBJ_LIST=$(patsubst %.c,%.o,$(patsubst src/%,obj/%,$(H_SRC_LIST_C))) $(patsubst %.cpp,%.o,$(patsubst src/%,obj/%,$(H_SRC_LIST_CXX)))
H_OBJ_LD_LIST=$(H_OBJ_LIST)
H_DEP=$(wildcard $(addsuffix /*,$(H_INCLUDE_DIR)))
H_COMMON_DEP =host.mk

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
LD_FLAGS =  $(COMMON_DEFINE) -lc 

#****************************************************************************
#building target excecutable (the mounted-copy is automatically rename main)
#****************************************************************************
.phony: host
host: $(TARGET_HOST)

$(TARGET_HOST): $(H_OBJ_LD_LIST) $(H_COMMON_DEP) lib/libteec.so  
	$(CC) $(LD_FLAGS) -o $@  $(H_OBJ_LD_LIST) $(INCLUDE_LIB_DIR) $(INCLUDE_LIB) 
	$(MKDIR) -p $(TARGET_DISKS_DIR)
	$(CP) $@ $(TARGET_DISKS_DIR)/
lib/libteec.so: $(TEEC_EXPORT)/lib/libteec.so
	rm -f lib/libteec.so
	$(MKDIR) -p lib
	ln -s $(realpath $(TEEC_EXPORT)/lib/libteec.so) lib/libteec.so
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