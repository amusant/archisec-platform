CP?= cp
RM?= rm
MV?= mv
RMDIR?= rmdir
MKDIR?= mkdir
SCONS?= scons


PWD=$(shell pwd)
GEM5?=build/ARM/gem5.opt
GEM5_DBG_CL:=$(GEM5_PATH)/$(GEM5)
GEM5_PATH?=$(realpath $(PWD)/../../../../)
GEM5_CL=$(GEM5_PATH)/$(GEM5)
#M5_PATH
COMMON_SYSTEM=$(realpath $(PWD)/../../../common/system/arm/)
EXAMPLE_SYSTEM=$(realpath $(PWD)/system/)

JOB_COUNT= 10

TOOLCHAIN_SET= PATH=$(realpath toolchain/local/bin):$$PATH \
	LD_LIBRARY_PATH=$(realpath toolchain/local/aarch64-none-linux-gnu/lib64/)/:$(realpath toolchain/local/arm-none-linux-gnueabihf/lib/):$$LD_LIBRARY_PATH
#TOOLCHAIN_SET= PATH=$(realpath toolchain/bin):$$PATH 
MAKE_TOOLCHAIN=$(TOOLCHAIN_SET) $(MAKE)
MAKE_TOOLCHAIN_NO_LIB=PATH=$(realpath toolchain/local/bin):$$PATH $(MAKE)
CMAKE_TOOLCHAIN=$(TOOLCHAIN_SET) cmake
#export PATH:=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
#export LD_LIBRARY_PATH:=$(realpath toolchain/aarch64/aarch64-none-linux-gnu/lib64):$(LD_LIBRARY_PATH)
default:all
#VERSIONS
BUILDROOT_VERSION=2022.08
LINUX_VERSION=optee-3.12.0
UBOOT_VERSION=v2022.10
TFA_VERSION=v2.6
OPTEE_VERSION=3.12.0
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

all:|build 
	make -C build -f rockpi4.mk toolchains
	make -C build -f rockpi4.mk -j1 DEBUG=1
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

clean_sources:
	rm -rf build
	rm -rf .repo
	rm -rf buildroot
	rm -rf dl
	rm -rf linux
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
	rm -rf out
	rm -rf module_output
	rm -rf firmware
