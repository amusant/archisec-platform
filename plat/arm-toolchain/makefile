#Auto getting toolchain for building OP-TEE


GCC-11=gcc-arm-11.2-2022.02-x86_64-aarch64-none-linux-gnu gcc-arm-11.2-2022.02-x86_64-arm-none-linux-gnueabihf
GCC-9=gcc-arm-9.2-2019.12-x86_64-aarch64-none-linux-gnu gcc-arm-9.2-2019.12-x86_64-arm-none-linux-gnueabihf
GCC-8=gcc-arm-8.3-2019.03-x86_64-arm-linux-gnueabihf gcc-arm-8.3-2019.03-x86_64-aarch64-linux-gnu
PYTHON=python-3.6.15 
PIP=pip3.6
LOCAL_INSTAL=$(GCC-11) 
LOCAL=$(realpath local)
PYTHON_CONFIGURE_CMD=--prefix=$(LOCAL)  --enable-shared --with-ssl  --enable-optimizations CC=gcc
JOBS= 4

AUTO_PIP_MODULE=telnetlib3 IPython readline numpy pyelftools pycryptodome matplotlib scons


export PATH:=$(LOCAL)/bin:$(PATH)

export LD_LIBRARY_PATH:=$(LOCAL)/lib:$(LOCAL)/lib64

all: $(addprefix stamps/,$(LOCAL_INSTAL)) gcc-arm-11.2-2022.02-x86_64-aarch64-none-linux-gnu
python: $(addprefix stamps/,$(PYTHON))
.PHONY:env.sh clean
arm-gnu-toolchain-13.2.rel1-x86_64-%.tar.xz:
	wget https://developer.arm.com/-/media/Files/downloads/gnu/13.2.rel1/binrel/$@
arm-gnu-toolchain-12.3.rel1-x86_64-%.tar.xz:
	wget https://developer.arm.com/-/media/Files/downloads/gnu/12.3.rel1/binrel/$@
arm-gnu-toolchain-12.2.rel1-x86_64-%.tar.xz:
	wget https://developer.arm.com/-/media/Files/downloads/gnu/12.2.rel1/binrel/$@
gcc-arm-11.2-2022.02-x86_64-%.tar.xz:
	wget https://developer.arm.com/-/media/Files/downloads/gnu/11.2-2022.02/binrel/$@
gcc-arm-9.2-2019.12-x86_64-%.tar.xz:
	wget https://developer.arm.com/-/media/Files/downloads/gnu-a/9.2-2019.12/binrel/$@
gcc-arm-8.3-2019.03-x86_64-%.tar.xz:
	wget https://developer.arm.com/-/media/Files/downloads/gnu-a/8.3-2019.03/binrel/$@
Python-%.tgz:
	wget https://www.python.org/ftp/python/$*/$@
Python-%:
	make Python-$*.tgz
	tar -xf Python-$*.tgz 
	rm -rf Python-$*.tgz
clean_python-%:
	rm stamps/python-$*
	make -C Python-$* clean

auto_pip-%:
	pip$* install --upgrade pip
	pip$* install $(AUTO_PIP_MODULE)

stamps/python-%:| Python-% local stamps
	cd Python-$* && ./configure $(PYTHON_CONFIGURE_CMD)
	make -C Python-$* clean
	make -C Python-$* -j$(JOBS) build_all
	make -C Python-$* install
	make auto_pip-$(word 1,$(subst ., ,$*)).$(word 2,$(subst ., ,$*))
	rm -rf Python-$*
	touch $@


stamps/gcc-%: |local stamps
	make $(notdir $@).tar.xz
	tar -xf $(notdir $@).tar.xz  -C local/ --strip-components=1 --skip-old-files
	rm -rf $(notdir $@).tar.xz
	touch $@
gcc-arm-%: |local stamps
	make $@.tar.xz
	tar -xf $@.tar.xz --skip-old-files
	rm -rf $(notdir $@).tar.xz
arm-gnu-toolchain-%: |local stamps
	make $@.tar.xz
	tar -xf $@.tar.xz --skip-old-files
	rm -rf $@.tar.xz


stamps/parted: |local stamps parted
	
	cd parted && ./bootstrap && ./configure



parted:
	git clone https://git.savannah.gnu.org/git/parted.git


local:
	mkdir -p local
stamps:
	mkdir -p stamps

env.sh:
	echo "export PATH=$(LOCAL)/bin:\$$PATH ">$@
	echo "export LD_LIBRARY_PATH=$(LOCAL)/lib/:$(LOCAL)/lib64/">>$@

toolchain.mk:
	echo "export PATH=$(LOCAL)/bin:\$$(PATH) ">$@
	echo "export LD_LIBRARY_PATH=$(LOCAL)/lib/:$(LOCAL)/lib64/">>$@
test_env:
	sh env.sh && echo $$PATH

clean:
	rm -rf stamps
	rm -rf local
	rm -f env.sh
	rm -rf gcc-*
	rm -rf Python-*
