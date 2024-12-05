-include mk/gcc.mk
#not included in the basic makefile

#****************************************************************
#benchmark name and configuration (should be changed for each benchmark)
#****************************************************************
BENCH_NAME?=stream
BENCH_GIT_LINK?=https://github.com/jeffhammond/STREAM.git
BENCH_FILES?= $(BENCH_SRC_DIR)/stream.c
BENCH_INCLUDE_DIR?=
#****************************************************************
BENCH_TARGET=bin/$(BENCH_NAME)
#****************************************************************
#Build Configuration
#****************************************************************
BENCH_LIBS = #handle Manually 

#***************************************************
#tunable flags
#***************************************************
OPTI=-O2
WARNING = -Wall
ARCH= -march=armv8-a

#****************************************************************
#src dir & object
#****************************************************************
LIB_DIR:=lib/ $(BUILDROOT_STAGING_ROOT)/usr $(GEM5_PATH)/ $(GEM5_PATH)/util/m5/build/arm64/out/ \
$(RK_DIR)/out-br/target/usr/lib $(RK_DIR)/out-br/target/usr/lib64
LIB_LIST=$(HOST_LIBS) 
INCLUDE_DIR=$(BENCH_INCLUDE_DIR) $(addsuffix /include,$(LIB_DIR)) $(addsuffix /inc,$(LIB_DIR))\
	

SRC_LIST_C=$(filter %.c,$(BENCH_FILES))
SRC_LIST_CXX=$(filter %.cpp,$(BENCH_FILES))
OBJ_LIST=$(patsubst %.c,%.o,$(patsubst bench_src/%,obj/bench/%,$(SRC_LIST_C))) $(patsubst %.cpp,%.oxx,$(patsubst bench_src/%,obj/bench/%,$(SRC_LIST_CXX)))
OBJ_LD_LIST=$(OBJ_LIST)
DEP=$(wildcard $(addsuffix /*,$(INCLUDE_DIR)))
COMMON_DEP =mk/bench/stream.mk#this file

#***************************************************************************
#AUTO FLAGS (HOST)
#***************************************************************************
DEFINE=  -D_GNU_SOURCE $(COMMON_DEFINE) $(CC_DEFINE)
INCLUDES=$(addsuffix ,$(addprefix -I,$(INCLUDE_DIR)))
CFLAGS       = $(OPTI) $(INCLUDES) $(WARNING) -std=c11 $(ARCH) 
CXXFLAGS     = $(OPTI) $(INCLUDES) $(WARNING) -fno-exceptions $(ARCH)
ASFLAGS      = -EL $(INCLUDES) $(WARNING)
INCLUDE_LIB_DIR =$(addsuffix , $(addprefix -L,$(LIB_DIR))) $(addprefix -L,$(GCC_LIB_DIR)) 	
INCLUDE_LIB =    $(addprefix -l,$(notdir $(HOST_LIBS))) $(addprefix -l,$(notdir $(ARCHI_LIBS)))
LD_FLAGS =  $(COMMON_DEFINE) -lc 

BENCH_SRC_DIR=bench_src/$(BENCH_NAME)

#***************************************************************************
#BENCH Folder & Target
#***************************************************************************
.default: $(BENCH_SRC_DIR) $(BENCH_TARGET)
$(BENCH_TARGET):$(OBJ_LD_LIST)
	$(MKDIR) -p $(dir $@)
	$(CC) $(LD_FLAGS) -o $@  $< $(INCLUDE_LIB_DIR) $(INCLUDE_LIB) 
$(BENCH_SRC_DIR):
	git clone $(BENCH_GIT_LINK) $@

#**********************************************
#object files
#**********************************************

obj/bench/%.o: bench_src/%.c $(COMMON_DEP) $(DEP) |$(BENCH_SRC_DIR)
	$(MKDIR) -p $(dir $@)
	$(CC) $(DEFINE) $(CFLAGS)  -o $@ -c $< 

obj/bench/%.oxx: bench_src/%.cpp $(COMMON_DEP) $(DEP) |$(BENCH_SRC_DIR)
	$(MKDIR) -p $(dir $@)
	$(CXX) $(DEFINE) $(CXXFLAGS)  -o $@ -c $< 

clean:
	rm -rf $(OBJ_LIST)
clean_sources:
	rm -rf $(BENCH_SRC_DIR)