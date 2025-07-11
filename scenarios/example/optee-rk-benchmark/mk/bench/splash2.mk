-include mk/gcc.mk
#not included in the basic makefile

#****************************************************************
#benchmark name and configuration (should be changed for each benchmark)
#****************************************************************
BENCH_NAME?=splash2
BENCH_GIT_LINK?=https://github.com/liuyix/splash2_benchmark.git
BENCH_FILES?=
BENCH_INCLUDE_DIR?=
#****************************************************************
BENCH_SRC_DIR=bench_src/$(BENCH_NAME)
BENCH_TARGETS= bin/FFT bin/FMM bin/LU bin/BARNES\
	bin/OCEAN bin/RADIOSITY bin/RADIX\
	bin/WATER-SPATIAL
#****************************************************************
#Build Configuration
#****************************************************************
BENCH_LIBS = $(BENCH_SRC_DIR)/codes/apps/radiosity/glibdumb/glib.a\
	 $(BENCH_SRC_DIR)/codes/apps/radiosity/glibps/glibps.a 

#***************************************************
#tunable flags
#***************************************************
OPTI=-g -O3 -pthread
WARNING = -Wall -W -Wmissing-prototypes -Wmissing-declarations\
	-Wredundant-decls -Wdisabled-optimization\
	-Wpadded -Winline -Wpointer-arith -Wsign-compare -Wendif-labels

ARCH= -march=armv8.1-a -mtune=cortex-a72.cortex-a53 

#****************************************************************
#src dir & object
#****************************************************************
LIB_DIR:=lib/ $(GCC_LIB_DIRS) $(GEM5_PATH)/ $(GEM5_PATH)/util/m5/build/arm64/out/ \
	$(RK_DIR)/out-br/target/usr/lib $(RK_DIR)/out-br/target/usr/lib64
LIB_LIST=$(HOST_LIBS) 
INCLUDE_DIR=$(BENCH_INCLUDE_DIR) $(addsuffix /include,$(LIB_DIR)) $(addsuffix /inc,$(LIB_DIR))
	

SRC_LIST_C=$(filter %.c,$(BENCH_FILES))
SRC_LIST_CXX=$(filter %.cpp,$(BENCH_FILES))
OBJ_LIST=$(patsubst %.c,%.o,$(patsubst bench_src/%,obj/bench/%,$(SRC_LIST_C))) $(patsubst %.cpp,%.oxx,$(patsubst bench_src/%,obj/bench/%,$(SRC_LIST_CXX)))
OBJ_LD_LIST=$(OBJ_LIST)
DEP=$(wildcard $(addsuffix /*,$(INCLUDE_DIR)))
COMMON_DEP =mk/bench/stream.mk#this file

#***************************************************************************
#AUTO FLAGS (HOST)
#***************************************************************************
DEFINE=   $(COMMON_DEFINE) $(CC_DEFINE)
INCLUDES= $(addsuffix ,$(addprefix -I,$(INCLUDE_DIR))) -I./glibdumb -I./glibps
CFLAGS       = $(OPTI) $(INCLUDES) $(WARNING) $(ARCH) -std=gnu90
CXXFLAGS     = $(OPTI) $(INCLUDES) $(WARNING) $(ARCH)
ASFLAGS      = -EL $(INCLUDES) $(WARNING)
INCLUDE_LIB_DIR =$(addsuffix , $(addprefix -L,$(LIB_DIR))) $(addprefix -L,$(GCC_LIB_DIR)) 	
LDFLAGS =  $(COMMON_DEFINE) -lc_nonshared  -lm $(INCLUDE_LIB_DIR)

#***************************************************************************
#TARGET ALIAS
#***************************************************************************
bin/FFT:$(BENCH_SRC_DIR)/codes/kernels/fft/FFT
	$(CP) $< $@
bin/LU:$(BENCH_SRC_DIR)/codes/kernels/lu/contiguous_blocks/LU
	$(CP) $< $@
bin/BARNES: $(BENCH_SRC_DIR)/codes/apps/barnes/BARNES
	$(CP) $< $@
bin/FMM:$(BENCH_SRC_DIR)/codes/apps/fmm/FMM
	$(CP) $< $@
bin/OCEAN:$(BENCH_SRC_DIR)/codes/apps/ocean/contiguous_partitions/OCEAN
	$(CP) $< $@
bin/RADIOSITY:$(BENCH_SRC_DIR)/codes/apps/radiosity/RADIOSITY
	$(CP) $< $@
bin/WATER-SPATIAL:$(BENCH_SRC_DIR)/codes/apps/water-spatial/WATER-SPATIAL
	$(CP) $< $@
bin/RADIX:$(BENCH_SRC_DIR)/codes/kernels/radix/RADIX 
	$(CP) $< $@
#***************************************************************************
#BENCH Folder & Target
#***************************************************************************
.DEFAULT_GOAL= default
default:$(BENCH_TARGETS)

$(BENCH_SRC_DIR)/codes/apps/radiosity/glibdumb/glib.a:$(BENCH_SRC_DIR)
	make -C $(dir $@) BASEDIR=$(realpath $(BENCH_SRC_DIR)/codes) CC="$(CC)" CFLAGS="$(CFLAGS)" LDFLAGS="$(LDFLAGS)"

$(BENCH_SRC_DIR)/codes/apps/radiosity/glibps/glibps.a:$(BENCH_SRC_DIR)
	make -C $(dir $@) BASEDIR=$(realpath $(BENCH_SRC_DIR)/codes) CC="$(CC)" CFLAGS="$(CFLAGS)" LDFLAGS="$(LDFLAGS)"

$(BENCH_SRC_DIR)/codes/%:$(BENCH_SRC_DIR) $(BENCH_LIBS)
	make -C $(dir $@) BASEDIR=$(realpath $(BENCH_SRC_DIR)/codes) CC="$(CC)" CFLAGS="$(CFLAGS)" LDFLAGS="$(LDFLAGS)"
	
	

$(BENCH_SRC_DIR):
	git clone $(BENCH_GIT_LINK) $@


clean_source:
	rm -rf $(BENCH_SRC_DIR)