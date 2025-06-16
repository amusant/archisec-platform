
PWD=$(shell pwd)
GEM5_PATH?=$(realpath $(PWD)/../../../../gem5)
SIMPLE_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
ROCKPI4_MK=rockpi4.mk 
ROCKPI4_MK_OPTIONS= DEBUG=1
export ROOT:= $(realpath $(PWD))
RK_TOOLCHAIN_LOCAL=$(realpath toolchains/local)
TOOLCHAIN_LIB_PATH=$(RK_TOOLCHAIN)/local/lib64/:$(RK_TOOLCHAIN)/aarch64/aarch64-none-linux-gnu/lib64/:$(RK_TOOLCHAIN)/aarch32/arm-none-linux-gnueabihf/lib/

REPOS=buildroot linux optee_client optee_os optee_test optee_examples\
 optee_client u-boot trusted-firmware-a

all:|$(REPOS) toolchains 
	PATH="$(RK_TOOLCHAIN_LOCAL)/bin:$(PATH)" make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS)
	PATH="$(RK_TOOLCHAIN_LOCAL)/bin:$(PATH)" make install-m5
	PATH="$(RK_TOOLCHAIN_LOCAL)/bin:$(PATH)" make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS)
all_wsl:toolchains
	PATH="$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH)" make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS)
	PATH="$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH)" make install-m5
	PATH="$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH)" make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS)
#*****************************
#OPTEE
#*****************************
clean_optee_os:
	make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) optee-os-clean
#******************************
#U-BOOT
#*****************************
build_u-boot:
	make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) u-boot
config_u-boot:
	$(MAKE) -C u-boot ARCH=arm64 menuconfig
clean_u-boot:
	make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) u-boot-clean
#******************************
#buildroot
#*****************************
build_buildroot:
	PATH="$(SIMPLE_PATH)" make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) buildroot
config_buildroot:
	make -C out-br menuconfig
clean_buildroot:
	make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) buildroot-clean

install-m5:
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH)  make -f build/m5.mk m5 GEM5_PATH=$(GEM5_PATH) 
#******************************
#linux
#*****************************
build_linux:
	make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) linux 
config_linux: linux $(TOOLCHAIN)
	$(MAKE) ARCH=arm64  KCONFIG_CONFIG=.config -C linux menuconfig
linux_modules:
	make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) linux-modules
clean_linux:
	rm -rf .config
	make -C build -f $(ROCKPI4_MK) -j$(JOBS) $(ROCKPI4_MK_OPTIONS) linux-clean  

#******************************
#clean
#*****************************
clean:clean_linux clean_buildroot clean_u-boot clean_optee_os

#Old functions
boot-img:
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 boot-img
flash:
	make -C build -f rockpi4.mk flash 