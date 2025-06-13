PREFIX=$(realpath $(INSTALL_DIR))
PYTHON_WGET_URL=https://www.python.org/ftp/python/
PYTHON_CONFIGURE_CMD=--prefix=$(PREFIX) --exec-prefix=$(PREFIX)\
	--with-ensurepip=install  --enable-optimizations \
	 C_INCLUDE_PATH=$(PREFIX)/include

SRC_DIR=toolchains/src

DL_DIR=toolchains/dl/
INSTALL_DIR=toolchains/local
JOBS=4
VERSION=3.6.15
export LD_LIBRARY_PATH:=$(PREFIX)/lib
#don't use GCC 10-11-12 for python => GCC-9 works
default:install-python-$(VERSION)

$(DL_DIR):
	mkdir -p $@
$(SRC_DIR):
	mkdir -p $@
$(INSTALL_DIR):
	mkdir -p $@
	mkdir -p $@/lib
	ln -s lib $@/lib64

$(INSTALL_DIR)/lib/libpython3.so: | $(INSTALL_DIR) $(PYTHON_SRC_DIR)
	cd $(PYTHON_SRC_DIR) && ./configure $(PYTHON_CONFIGURE_CMD) --enable-shared --with-suffix=d
	make -C $(PYTHON_SRC_DIR) clean
	make -C $(PYTHON_SRC_DIR) -j$(JOBS)
	make -C $(PYTHON_SRC_DIR) install -j$(JOBS)
$(INSTALL_DIR)/bin/python3.6:  |   $(INSTALL_DIR) $(PYTHON_SRC_DIR)
	cd $(PYTHON_SRC_DIR) && ./configure $(PYTHON_CONFIGURE_CMD) --disable-shared 
	make -C $(PYTHON_SRC_DIR) clean
	make -C $(PYTHON_SRC_DIR) -j$(JOBS)
	make -C $(PYTHON_SRC_DIR) install -j$(JOBS)
install-python-%:
	make -f build/python.mk $(INSTALL_DIR)/bin/python3.6 $(INSTALL_DIR)/lib/libpython3.so PYTHON_SRC_DIR=$(SRC_DIR)/Python-$*
	rm -rf $(SRC_DIR)/Python-$*
pip-install:#$(install)
	$(PREFIX)/bin/pip3 install $(install)
pip-upgrade:#$(install)
	$(PREFIX)/bin/pip3 install --upgrade pip
python3:
	LD_LIBRARY_PATH=$(PREFIX)/lib $(PREFIX)/bin/python3
$(DL_DIR)/Python-%.tgz:$(DL_DIR)
	cd $(DL_DIR) && wget $(PYTHON_WGET_URL)$*/Python-$*.tgz
$(SRC_DIR)/Python-%: $(DL_DIR)/Python-%.tgz $(SRC_DIR)
	tar -xf $(DL_DIR)/Python-$*.tgz -C $(SRC_DIR)
	rm -rf $(DL_DIR)/Python-$*.tgz
clean_sources:
	rm -rf $(SRC_DIR)/Python-*
