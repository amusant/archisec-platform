FROM ubuntu:20.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt -y update
RUN apt -y upgrade
RUN apt -y install build-essential git m4 scons zlib1g zlib1g-dev \
    libprotobuf-dev protobuf-compiler libprotoc-dev libgoogle-perftools-dev \
    python3-dev python3-six python-is-python3 doxygen libboost-all-dev \
    libhdf5-serial-dev python3-pydot libpng-dev libelf-dev pkg-config pip \
    python3-venv
RUN pip install mypy
#for archisec
SHELL ["/bin/bash", "-c"] 
RUN apt -y install vim bc wget cpio unzip rsync bison flex python3-pycryptodome  python3-pyelftools \
    gcc-arm-linux-gnueabihf device-tree-compiler libssl-dev
ADD archisec-platform /opt/archisec-platform
ADD gem5 /opt/gem5
ADD gcc-arm-9.2-2019.12-x86_64-aarch64-none-linux-gnu /usr/bin/gcc-arm-9.2-2019.12-x86_64-aarch64-none-linux-gnu 
ADD archisec_tlm /root/archisec_tlm
#build gem5
RUN cd /opt/gem5 ; git checkout develop ; python3 `which scons`   -j $(nproc) build/ARM/gem5.opt; \
    python3 `which scons` -j $(nproc) --with-cxx-config  --without-tcmalloc USE_SYSTEMC=0 build/ARM/libgem5_opt.so
#build linux_optee_on_aarch64 
RUN cd /opt/archisec-platform/ ; source env.sh ; make -C /opt/archisec-platform/application/lib/optee_tf-a/ ;\
    make -C /opt/archisec-platform/application/template/linux_optee_on_aarch64/ ; \
    make -C /opt/archisec-platform/application/template/linux_optee_on_aarch64/ gem5
