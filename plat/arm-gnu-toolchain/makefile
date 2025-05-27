



.default:arm-14.2-rel1-build/env.sh

AUTO_PIP_MODULE=telnetlib3 IPython numpy pyelftools pycryptodome matplotlib scons scipy humanize cryptography
PYTHON_CONFIGURE_CMD=--prefix=$(realpath $(1)) --enable-shared --with-ssl --enable-optimizations CC=gcc
JOBS= 4

#ARM version list: 13.3.rel1 13.2.rel1 12.2.mpacbti-rel1 12.2.rel1 12.2.mpacbti-rel1 11.3.rel1 11.2-20222.02

#Version
ARM_14.2.rel1_PYTHON_VERSION=3.8.20
ARM_13.2.rel1_PYTHON_VERSION=3.8.20


PIP_FOR_VERSION=pip$(word 1,$(subst ., ,$(1))).$(word 2,$(subst ., ,$(1)))
AARCH64_BASENAME= arm-gnu-toolchain-$(1)-x86_64-aarch64-none-linux-gnu
AARCH32_BASENAME= arm-gnu-toolchain-$(1)-x86_64-arm-none-linux-gnueabihf
ARM_WGET_PATH=https://developer.arm.com/-/media/Files/downloads/gnu/$(1)/binrel/



ARM_SET_PATH_LIBPATH=LD_LIBRARY_PATH=$(realpath $(1))/lib/:$(realpath $(1))/lib64/\
	 PATH=$(realpath $(dir $(1)))/bin:\$$PATH

arm-%-build/aarch64:
	cd $(dir $@) && wget $(call ARM_WGET_PATH,$*)$(call AARCH64_BASENAME,$*).tar.xz
	cd $(dir $@) && tar xf $(call AARCH64_BASENAME,$*).tar.xz $(call AARCH64_BASENAME,$*) --strip-components=1
	rm -f $(dir $@)/$(call AARCH64_BASENAME,$*).tar.xz
arm-%-build/aarch32:
	cd $(dir $@) && wget $(call ARM_WGET_PATH,$*)$(call AARCH32_BASENAME,$*).tar.xz
	cd $(dir $@) && tar xf $(call AARCH32_BASENAME,$*).tar.xz $(call AARCH32_BASENAME,$*) --strip-components=1
	rm -f $(dir $@)/$(call AARCH32_BASENAME,$*).tar.xz


auto_pip-%:#$(ARM-BUILD-DIR) must be defined
	$(call ARM_SET_PATH_LIBPATH,$(ARM-BUILD-DIR)) $(call PIP_FOR_VERSION,$*) install --upgrade pip
	$(call ARM_SET_PATH_LIBPATH,$(ARM-BUILD-DIR)) $(call PIP_FOR_VERSION,$*) install $(AUTO_PIP_MODULE)
Python-%:#$(ARM-BUILD-DIR) must be defined
	cd $(ARM-BUILD-DIR)&& wget https://www.python.org/ftp/python/$*/Python-$*.tgz
	cd $(ARM-BUILD-DIR)&& tar -xf Python-$*.tgz 
	cd $(ARM-BUILD-DIR)&& rm -rf Python-$*.tgz
	cd $(ARM-BUILD-DIR)/Python-$* && ./configure $(call PYTHON_CONFIGURE_CMD,$(ARM-BUILD-DIR))
	make -C $(ARM-BUILD-DIR)/Python-$* clean
	make -C $(ARM-BUILD-DIR)/Python-$* -j$(JOBS) all
	make -C $(ARM-BUILD-DIR)/Python-$* install
	make auto_pip-$* ARM-BUILD-DIR=$(ARM-BUILD-DIR)
	rm -rf Python-$*

arm-%-build/python:
	make Python-$(ARM_$*_PYTHON_VERSION) ARM-BUILD-DIR=$(dir $@)

arm-%-build/env.sh:arm-%-build
	echo "export PATH=$(realpath $(dir $@))/bin:\$$PATH ">$@
	echo "export LD_LIBRARY_PATH=$(realpath $(dir $@))/lib/:$(realpath $(dir$@))/lib64/">>$@


arm-%-build:
	mkdir -p $@
	make arm-$*-build/aarch32 arm-$*-build/aarch64 arm-%-build/python


clean:
	rm -rf arm-*-build/
