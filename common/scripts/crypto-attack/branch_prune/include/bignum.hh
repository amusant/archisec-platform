#include <memory>
#include <algorithm>
#include <gmpxx.h>
class BignumBase;
using BignumPtr=std::shared_ptr<BignumBase>;
class BignumBase{
    
    size_t virtual len(void)=0;
    virtual BignumBase multiply(BignumBase &&)=0;
    virtual BignumBase multiply(BignumBase)=0;
};

class BignumGMP: public BignumBase{
    mpz_t value;
    public:
    BignumGMP(){

    }
   virtual multiply(override )
};