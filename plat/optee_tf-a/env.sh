scriptdir="$( dirname -- $( realpath "$0"; );)";
echo $0
hostroot=$scriptdir/out-br/host
toolchainlocal=$scriptdir/toolchain/local
echo hostroot=$hostroot
echo toolchainlocal=$toolchainlocal
export PATH=$hostroot/bin:$PATH
export PATH=$hostroot/usr/sbin:$PATH
export PATH=$toolchainlocal/bin:$PATH
if test -z "$LD_LIBRARY_PATH"; then
    export LD_LIBRARY_PATH=$hostroot/lib
else 
    export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$hostroot/lib
fi
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$toolchainlocal/lib

