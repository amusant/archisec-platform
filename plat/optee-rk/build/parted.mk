PARTED_GIT=https://git.savannah.gnu.org/git/parted.git
SRC_DIR=toolchains/src/
PARTED_SRC=$(SRC_DIR)/parted
DL_DIR=toolchains/dl/
INSTALL_DIR=toolchains/local
JOBS=4
VERSION=3.6.15
#don't use GCC 10 for python
default:install-parted

$(SRC_DIR):
	mkdir -p $@

install-parted:$(PARTED_SRC)
	cd $< &&  ./bootstrap
	cd $< &&  ./configure
	make -C $<


$(PARTED_SRC): $(SRC_DIR)
	git clone $(PARTED_GIT) $@

clean_sources:
	rm -rf $(OPENSSL_SRC)
