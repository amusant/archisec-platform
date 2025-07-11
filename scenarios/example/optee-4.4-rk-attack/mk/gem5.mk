#not included in anything (just handle running and compiling gem5)
HOST_GDB= gdb
CP= cp
RM = rm
MV= mv
RMDIR= rmdir
MKDIR= mkdir
PWD=$(realpath $(shell pwd))
#*************************************************************
GEM5_PYTHONPATH = $(realpath $(GEM5_PATH)/configs/):$(PWD)/config/common/
GEM5_PATH?=$(realpath $(PWD)/../../../../gem5)


GEM5_OPT = build/ARM/gem5.opt
GEM5_FAST = build/ARM/gem5.fast
GEM5_DBG = build/ARM/gem5.debug

gem5-opt=$(GEM5_PATH)/$(GEM5_OPT)
gem5-fast=$(GEM5_PATH)/$(GEM5_FAST)
gem5-debug=$(GEM5_PATH)/$(GEM5_DBG)
gem5-gdb=$(GEM5_PATH)/$(GEM5_DBG)

GEM5_DBG_CL=$(GEM5_PATH)/$(GEM5_DBG)

#GEM5_CL=$(GEM5_DBG_CL) 
#*************************************************************

DEFAULT_PYTHONPATH=$(realpath $(PWD)/../../../common/configs/):$(GEM5_PYTHONPATH)
COMPAT_PYTHONPATH=$(realpath $(GEM5_PATH)/configs/example/):$(realpath $(GEM5_PATH)/configs/example/arm/)
export PYTHONPATH:=$(PYTHONPATH):$(PWD)/:$(PWD)/configs/:$(DEFAULT_PYTHONPATH):$(COMPAT_PYTHONPATH)

COMMON_SYSTEM=$(realpath $(PWD)/../../../common/system/arm/)
EXAMPLE_SYSTEM=$(realpath $(PWD)/system/)
export M5_PATH:=$(realpath $(PWD)/system/)

COMMON_DEFINE = 
CC_DEFINE =			
#***************************************************************************
ifdef DEBUG_FLAGS
AUTO_FLAGS+=--debug-flags=$(DEBUG_FLAGS)
endif
$(info m5out $(M5OUT_DIR))
ifndef M5OUT_DIR
$(error No M5OUT_DIR provided. Please define M5OUT_DIR)
endif
AUTO_FLAGS+=--outdir=$(M5OUT_DIR)
$(info config $(CONFIG))

#***************************************************************************

default: opt
.PHONY: gdb

opt: $(GEM5_PATH)/$(GEM5_OPT)
	-$(GEM5_PATH)/$(GEM5_OPT) $(AUTO_FLAGS) $(FLAGS) $(CONFIG) $(CONFIG_ARGS)
	mv gmon.out gmon.$@.out || true
fast: $(GEM5_PATH)/$(GEM5_FAST)
	-$(GEM5_PATH)/$(GEM5_FAST)  $(AUTO_FLAGS) $(FLAGS) $(CONFIG) $(CONFIG_ARGS) 
	mv gmon.out gmon.$@.out || true
debug:$(GEM5_DBG_CL)
	-$(GEM5_DBG_CL) $(AUTO_FLAGS) $(FLAGS) $(CONFIG) $(CONFIG_ARGS) 
	mv gmon.out gmon.$@.out || true
gdb:$(GEM5_DBG_CL)
	-$(HOST_GDB) -ex 'dir $(GEM5_PATH)' --args $(GEM5_DBG_CL) $(AUTO_FLAGS) $(FLAGS) $(CONFIG) $(CONFIG_ARGS) 
	mv gmon.out gmon.$@.out || true

gprof-%:
	gprof $(gem5-$*) gmon.$*.out > gmon.$*.log
#build gem5
$(GEM5_CL):
	scons -C $(GEM5_PATH) $(GEM5_CL) -j10
$(GEM5_DBG_CL):
	scons -C $(GEM5_PATH) $(GEM5_DBG_CL) -j10