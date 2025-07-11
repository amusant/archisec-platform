
-include mk/common.mk
export PATH:=$(TOOLCHAIN_PATH):$(PATH)
ifdef LD_LIBRARY_PATH
export LD_LIBRARY_PATH:=$(TOOLCHAIN_LIB_PATH):$(LD_LIBRARY_PATH)
else
export LD_LIBRARY_PATH:=$(TOOLCHAIN_LIB_PATH)
endif
ARCH          ?= aarch64
CROSS_COMPILE ?= aarch64-none-linux-gnu-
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

GCC_LIB_DIRS= $(BUILDROOT_STAGING_ROOT)/lib64 $(BUILDROOT_STAGING_ROOT)/usr/lib64

$(info LD_LIBRARY_PATH = $(LD_LIBRARY_PATH))
