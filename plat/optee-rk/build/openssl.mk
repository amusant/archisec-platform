

OPENSSl_URL=https://github.com/openssl/openssl.git
OPENSSl_VERSION=openssl-3.2
SRC_DIR=toolchains/src
INSTALL_DIR=toolchains/local
OPENSSL_SRC=$(SRC_DIR)/openssl

default: 

	rm -rf $<
$(INSTALL_DIR)/lib/libssl.so: | $(OPENSSL_SRC) $(INSTALL_DIR)
	cd $(OPENSSL_SRC) && ./Configure --prefix=$(realpath $(INSTALL_DIR)) linux-x86_64
	make -C $(OPENSSL_SRC)
	make -C $(OPENSSL_SRC) install
$(SRC_DIR):
	mkdir -p $@
$(INSTALL_DIR):
	mkdir -p $@
	mkdir -p $@/lib
	ln -s lib $@/lib64

$(SRC_DIR):
	mkdir -p $(SRC_DIR)

$(OPENSSL_SRC):$(SRC_DIR)
	git clone $(OPENSSl_URL) -b$(OPENSSl_VERSION) $@

clean_sources:
	rm -rf $(OPENSSL_SRC)
