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

auto: 
	make -j$(JOBS) toolchains toolchains_python 
#	make -j$(JOBS) toolchains_openssl 
	make -j$(JOBS) toolchains_pip_install_default
	make -j$(JOBS) all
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
.PHONY:toolchains
#***************************************************************************
#GIT repositories:
#***************************************************************************
rk-build-optee-%/buildroot:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/buildroot/buildroot.git -b $(BUILDROOT_VERSION) $@
rk-build-optee-%/linux:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/linaro-swg/linux.git -b optee-$* $@
rk-build-optee-%/optee_benchmark:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/linaro-swg/optee_benchmark.git -b $* $@
rk-build-optee-%/optee_client:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/OP-TEE/optee_client.git -b $* $@
rk-build-optee-%/optee_examples:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/linaro-swg/optee_examples.git -b $* $@
rk-build-optee-%/optee_os:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/OP-TEE/optee_os.git -b $* $@
rk-build-optee-%/optee_test:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/OP-TEE/optee_test.git -b $* $@
rk-build-optee-%/trusted-firmware-a:
	mkdir -p rk-build-optee-$*
	git clone https://git.trustedfirmware.org/TF-A/trusted-firmware-a.git -b $(TFA_VERSION) $@
rk-build-optee-%/u-boot:
	mkdir -p rk-build-optee-$*
	git clone https://github.com/u-boot/u-boot.git -b $(UBOOT_VERSION) $@

rk-build-optee-%-repos:
	make rk-build-optee-$*/buildroot rk-build-optee-$*/linux rk-build-optee-$*/optee_client \
	rk-build-optee-$*/optee_examples rk-build-optee-$*/optee_os rk-build-optee-$*/optee_test \
	rk-build-optee-$*/trusted-firmware-a rk-build-optee-$*/u-boot

rk-build-optee-%: 
	make rk-build-optee-$*-repos
	mkdir -p $@
	ln -s ../build $@/build 
	ln -s ../toolchains $@/toolchains
	ln -s ../build/makefile.mk $@/makefile
rk-build-optee-%-all:rk-build-optee-%
	make -C $< all

all: rk-build-optee-$(OPTEE_VERSION)
	make -C $< all
#***************************************************************************
#Toolchains
#**************************************************************************
toolchains:
	make -C build -f rockpi4.mk toolchains
#make toolchains_openssl
#make toolchains_python
toolchains_python:|toolchains
	make -f build/python.mk
toolchains_openssl:|toolchains
	make -f build/openssl.mk
toolchains_pip:
	make -f build/python.mk pip-upgrade
	make -f build/python.mk pip-install 
toolchains_pip_install_default:
	make -f build/python.mk pip-upgrade
	CRYPTOGRAPHY_DONT_BUILD_RUST=1 make -f build/python.mk pip-install install="telnetlib3 matplotlib pyelftools scons cryptography==3.4"

toolchains_clean:
	rm -rf toolchains

local_deps:toolchains toolchains_python  toolchains_openssl

#**************************************
#install repo (unused)
#********************************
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

#Clean specific optee-build
deep-clean-rk-build-optee-%:rk-build-optee-%
	rm -rf $<
#OLD CLEAN
clean_rkbuild:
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
	rm -rf trusted-firmware-a
	rm -rf u-boot
	rm -rf module_output
	rm -rf firmware
clean_all:
	make clean_rkbuild
	rm -rf toolchains
