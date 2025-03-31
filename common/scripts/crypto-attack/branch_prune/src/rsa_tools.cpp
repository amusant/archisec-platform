#define INCLUDE_TEMPLATE_SPECIALISATION
#include "rsa/rsa_tools.hh"

std::ostream& operator<< (std::ostream& out, const std::vector<char>& v) {
    if ( !v.empty() ) {
        out << '[';
        for(auto c:v){
            out<<(int)c<<",";
        }
        out << "]";
    }
    return out;
}




gmp_randstate_t  randint_gen;

void randint_gen_init(void){
    static bool initied=false;
    if(initied) return;
    gmp_randinit_default(randint_gen);
    gmp_randseed_ui (randint_gen,time( NULL ));
    initied=true;
}

template<>
mpz_class sqrt_(mpz_class x){
    return sqrt(x);
}



mpz_class legendre(mpz_class a, mpz_class p) {
    mpz_class tmp=( p - 1 ) / 2;
    return pow_(a, tmp, p);
}


