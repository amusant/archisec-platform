git clone git@gitlab.enst.fr:archisec/archisec-platform.git
cd archisec-platform
git checkout gem5_v21_tlm
cd ..
#sudo docker cp archisec-platform  96200a69e2e8:/opt/


git clone https://gem5.googlesource.com/public/gem5
cd gem5
git checkout 996f0ce168f1
git apply ../archisec_tlm.patch
cd ..
#sudo docker cp gem5  96200a69e2e8:/opt/

wget https://developer.arm.com/-/media/Files/downloads/gnu-a/9.2-2019.12/binrel/gcc-arm-9.2-2019.12-x86_64-aarch64-none-linux-gnu.tar.xz
tar xvf gcc-arm-9.2-2019.12-x86_64-aarch64-none-linux-gnu.tar.xz gcc-arm-9.2-2019.12-x86_64-aarch64-none-linux-gnu
#sudo docker cp gcc-arm-9.2-2019.12-x86_64-aarch64-none-linux-gnu/  96200a69e2e8:/usr/bin
docker build -t test .
