#!/bin/bash
# install missing packages
apt-get install vim
apt-get install bison
apt-get install flex
apt-get install python3-pycryptodome
apt-get install python3-pyelftools
apt install gcc-arm-linux-gnueabihf
apt install device-tree-compiler
apt install libssl-dev

# Build gem5
cd /opt/gem5
git checkout develop
python3 `which scons`   -j $(nproc) build/ARM/gem5.opt
python3 `which scons` -j $(nproc) --with-cxx-config  --without-tcmalloc USE_SYSTEMC=0 build/ARM/libgem5_opt.so


#Build archisec_platform
cd /opt/archisec-platform/
source env.sh
make -C /opt/archisec-platform/application/lib/optee_tf-a/
make -C /opt/archisec-platform/application/template/linux_optee_on_aarch64/
#create checkpoint 
make -C /opt/archisec-platform/application/template/linux_optee_on_aarch64/ &

#Build TLM platform
cd /root/archisec_tlm
python3 `which scons`
$GEM5_PATH/build/ARM/gem5.opt optee_bm_tlm.py
#run TLM platform
build/examples/master_port/gem5.sc /opt/archisec-platform/application/template/linux_optee_on_aarch64/m5out/config.ini -o 2147483648
