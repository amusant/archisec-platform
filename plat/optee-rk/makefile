CP?= cp
RM?= rm
MV?= mv
RMDIR?= rmdir
MKDIR?= mkdir
SCONS?= scons


PWD=$(shell pwd)
GEM5?=build/ARM/gem5.opt
GEM5_DBG_CL:=$(GEM5_PATH)/$(GEM5)
GEM5_PATH?=$(realpath $(PWD)/../../../gem5)
GEM5_CL=$(GEM5_PATH)/$(GEM5)
#M5_PATH
COMMON_SYSTEM=$(realpath $(PWD)/../../../common/system/arm/)
EXAMPLE_SYSTEM=$(realpath $(PWD)/system/)

JOBS?= 8


ARM_TOOLCHAIN=$(realpath ../arm-toolchain/local)
RK_TOOLCHAIN=$(realpath toolchains/)
RK_TOOLCHAIN_LOCAL=$(realpath toolchains/local)
TOOLCHAIN_LIB_PATH=$(RK_TOOLCHAIN)/local/lib64/:$(RK_TOOLCHAIN)/aarch64/aarch64-none-linux-gnu/lib64/:$(RK_TOOLCHAIN)/aarch32/arm-none-linux-gnueabihf/lib/
default:all

#export AARCH32_PATH = $(ARM_TOOLCHAIN)
#export AARCH32_CROSS_COMPILE= $(AARCH32_PATH)/bin/arm-none-linux-gnueabihf-
#export AARCH64_PATH =  $(ARM_TOOLCHAIN)
#export AARCH64_CROSS_COMPILE= $(AARCH64_PATH)/bin/aarch64-none-linux-gnu-
#
#
ifdef LD_LIBRARY_PATH
export LD_LIBRARY_PATH:=$(TOOLCHAIN_LIB_PATH):$(LD_LIBRARY_PATH)
else
export LD_LIBRARY_PATH:=$(TOOLCHAIN_LIB_PATH)
endif

#VERSIONS
OPTEE_VERSION=3.21.0
BUILDROOT_VERSION=2022.11.1
LINUX_VERSION=optee-$(OPTEE_VERSION)
UBOOT_VERSION=v2022.10
TFA_VERSION=v2.7

RK_VERSION=master
#GIT repositories:
buildroot:
	git clone https://github.com/buildroot/buildroot.git -b $(BUILDROOT_VERSION)
linux:
	git clone https://github.com/linaro-swg/linux.git -b $(LINUX_VERSION)
optee_benchmark:
	git clone https://github.com/linaro-swg/optee_benchmark.git -b $(OPTEE_VERSION)
optee_client:
	git clone https://github.com/OP-TEE/optee_client.git -b $(OPTEE_VERSION)
optee_examples:
	git clone https://github.com/linaro-swg/optee_examples.git -b $(OPTEE_VERSION)
optee_os:
	git clone https://github.com/OP-TEE/optee_os.git -b $(OPTEE_VERSION)
optee_test:
	git clone https://github.com/OP-TEE/optee_test.git -b $(OPTEE_VERSION)
rkdeveloptool:
	git clone https://github.com/rockchip-linux/rkdeveloptool -b $(RK_VERSION)
trusted-firmware-a:
	git clone https://git.trustedfirmware.org/TF-A/trusted-firmware-a.git -b $(TFA_VERSION)
u-boot:
	git clone https://github.com/u-boot/u-boot.git -b $(UBOOT_VERSION)
REPOS=buildroot linux optee_benchmark optee_client optee_os optee_test optee_examples\
 optee_client rkdeveloptool u-boot trusted-firmware-a
sources: $(REPOS)
toolchains:
	make -C build -f rockpi4.mk toolchains
#make toolchains_openssl
#make toolchains_python
toolchains_python:|toolchains
	make -f build/python.mk

toolchains_openssl:|toolchains
	make -f build/openssl.mk
	make toolchains_pip_install_default
toolchains_pip:
	make -f build/python.mk pip-install 
toolchains_pip_install_default:
	CRYPTOGRAPHY_DONT_BUILD_RUST=1 make -f build/python.mk pip-install install="telnetlib3 matplotlib pyelftools scons cryptography==3.4"

toolchains_clean:
	rm -rf toolchains

local_dep:toolchains_python toolchains_openssl
SIMPLE_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

all:|$(REPOS) toolchains 
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(PATH) make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(PATH) make install-m5
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(PATH) make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1
all_wsl:toolchains
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH) make -C build -f  rockpi4.mk -j$(JOBS) DEBUG=1
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH) make install-m5
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH) make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1
boot-img:
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 boot-img

.PHONY:toolchains
flash:
	make -C build -f rockpi4.mk flash 
#install repo
dl:
	mkdir -p dl
repo:dl
	curl -o dl/repo https://storage.googleapis.com/git-repo-downloads/repo
	install -m 755 dl/repo repo
build:repo
	./repo init -u https://github.com/OP-TEE/manifest.git -m rockpi4.xml
	./repo sync -j4 --no-clone-bundle

ubuntu_deps:
	sudo apt install -y adb acpica-tools autoconf automake bc bison build-essential \
	ccache cscope curl device-tree-compiler e2tools expect fastboot flex \
	ftp-upload gdisk libattr1-dev libcap-dev libfdt-dev libftdi-dev libglib2.0-dev libgmp3-dev \
	libhidapi-dev libmpc-dev libncurses5-dev libpixman-1-dev libslirp-dev libssl-dev libtool \
	libusb-1.0-0-dev make mtools ninja-build python3-cryptography python3-pip \
	python3-pyelftools python3-serial python-is-python3 rsync swig unzip uuid-dev xdg-utils \
	xterm xz-utils zlib1g-dev

#******************************
#U-BOOT
#*****************************
build_u-boot:
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 u-boot
config_u-boot:
	$(MAKE) -C u-boot ARCH=arm64 menuconfig
clean_u-boot:
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 u-boot-clean
#******************************
#buildroot
#*****************************
build_buildroot:
	PATH=$(SIMPLE_PATH) make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 buildroot
config_buildroot:
	make -C out-br menuconfig
clean_buildroot:
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 buildroot-clean

install-m5:
	PATH=$(RK_TOOLCHAIN_LOCAL)/bin:$(SIMPLE_PATH)  make -f build/m5.mk m5 GEM5_PATH=$(GEM5_PATH) 
#******************************
#linux
#*****************************
build_linux:
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 linux 
config_linux: linux $(TOOLCHAIN)
	$(MAKE) ARCH=arm64  KCONFIG_CONFIG=.config -C linux menuconfig
linux_modules:
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 linux-modules
clean_linux:
	rm -rf .config
	make -C build -f rockpi4.mk -j$(JOBS) DEBUG=1 linux-clean  


clean_all:
	rm -rf .repo
	rm -rf buildroot
	rm -rf dl
	rm -rf linux
	rm -rf out
	rm -rf optee_benchmark
	rm -rf optee_client
	rm -rf optee_examples
	rm -rf optee_os
	rm -rf optee_test
	rm -rf out-br
	rm -rf rkdeveloptool
	rm -rf toolchains
	rm -rf trusted-firmware-a
	rm -rf u-boot
	rm -rf module_output
	rm -rf firmware
