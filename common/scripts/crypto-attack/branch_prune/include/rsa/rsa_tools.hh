#include <memory>
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <unordered_map>
#include <algorithm>
#include <stdexcept>
#include <string>
#include <sstream>
#pragma once

template<class bignum_t=mpz_class>
bignum_t d_tilde(bignum_t& k, bignum_t& N, bignum_t& e){
    return (k*(N+1)+1)/e;
}

template < typename bignum_t>
bignum_t random_bignum_int(bignum_t low,bignum_t high);



template<class bignum_t=mpz_class>
size_t tau_(bignum_t x){
    size_t i=0;
    if(x==0)
        return 0;
    while((x&1)==0){
        x>>=1;
        i++;
    }
    return i;
}
template<class bignum_t=mpz_class>
std::string bignum_bin_str(bignum_t x);


template<class bignum_t=mpz_class>
inline unsigned char bit_(bignum_t& x,size_t i);
template<>
inline unsigned char bit_(mpz_class& x,size_t i){
        return mpz_tstbit(x.get_mpz_t(),i);
}


template<class bignum_t=mpz_class>
inline bignum_t abs_(bignum_t x){
    return abs(bignum_t(x));
}

template<class bignum_t=mpz_class>
inline double dfrac_(bignum_t n,bignum_t d);


template<>
inline double dfrac_(mpz_class n,mpz_class d){
    return mpq_class(n,d).get_d();
};

template<class bignum_t=mpz_class>
inline void extendsetb_(bignum_t& x,size_t i);
template<>
inline void extendsetb_(mpz_class& x,size_t i){
        mpz_setbit(x.get_mpz_t(),i);
}

template<class bignum_t=mpz_class>
inline bignum_t extendb_(bignum_t& x,size_t i,char bit);
template<>
inline mpz_class extendb_(mpz_class& x,size_t i,char bit){
    mpz_class out=bit;
    mpz_mul_2exp(out.get_mpz_t(),out.get_mpz_t(),i);
    mpz_ior(out.get_mpz_t(),x.get_mpz_t(),out.get_mpz_t());
    return out;
}



template<class bignum_t=mpz_class>
inline bignum_t mask_(bignum_t& x,size_t i);/*{
        return x&((bignum_t(1)<<(i))-1);
}*/
template<>
inline mpz_class mask_(mpz_class& x,size_t i){
        mpz_class out;
        mpz_tdiv_r_2exp(out.get_mpz_t(),x.get_mpz_t(),i);
        return out;
}

//template<>
//inline mpz_class mask_(mpz_class& x,size_t i){
//    mpz_class out;
//    mpz_mul_2exp(out.get_mpz_t(),out.get_mpz_t(),i);
//    mpz_sub_ui(out.get_mpz_t(),out.get_mpz_t(),1);
//    mpz_and(out.get_mpz_t(),x.get_mpz_t(),out.get_mpz_t());
//    return out;
//}


template<typename bignum_t>
double double_(bignum_t& x);


template<class bignum_t=mpz_class>
size_t bit_match(bignum_t x,std::vector<char> x_bits,size_t begin,size_t end){
    size_t out=0;
    for(size_t i=begin;i<end;i++){
        char bit=x_bits[i];
        unsigned char match_bit= (bit=='1')?1:(bit=='0'?0:0xff);
        if(bit_(x,i)==match_bit){
            out+=1;
        }
    }
    return out;
}

template<class bignum_t=mpz_class>
bignum_t random_prime(size_t size,size_t seed);


template<class bignum_t=mpz_class>
bignum_t gcd_(bignum_t p, bignum_t q);

template<class bignum_t=mpz_class>
bignum_t sqrt_(bignum_t x);


template<class bignum_t=mpz_class>
bignum_t sqrtmod_(bignum_t x,bignum_t p);


template<class bignum_t=mpz_class>
bignum_t phi_(bignum_t p, bignum_t q);




template<class bignum_t=mpz_class>
bignum_t pow_(bignum_t& x,bignum_t& e,bignum_t& n);


template<>
mpz_class sqrt_(mpz_class x);


template<>
mpz_class pow_(mpz_class& x,mpz_class & e,mpz_class & n);

std::ostream& operator<< (std::ostream& out, const std::vector<char>& v);

#ifdef INCLUDE_TEMPLATE_SPECIALISATION
mpz_class legendre(mpz_class a, mpz_class p);

template<>
std::string bignum_bin_str(mpz_class x){
    std::stringstream sout;
    do{
        switch (mpz_class(x&0x1).get_ui())
        {
        case 0:
            sout<<"0";
            break;
        case 1:
            sout<<"1";
            break;
        
        default:
            break;
        }
        x>>=1;
    }while(x>0);
    std::string out=sout.str();
    return std::string(out.rbegin(),out.rend());
}

template<>
double double_(mpz_class& x){
    return x.get_d();
}
void randint_gen_init(void);
extern gmp_randstate_t  randint_gen;
template <>
mpz_class random_bignum_int(mpz_class low, mpz_class high){
    randint_gen_init();
    mpz_class out;
    mpz_class range=high-low;
    mpz_urandomm(out.get_mpz_t(),randint_gen,range.get_mpz_t());
    return out+low;
};
template<>
mpz_class random_prime(size_t size,size_t seed){
    gmp_randclass gen(gmp_randinit_default);
    gen.seed(seed);
    mpz_class o=gen.get_z_bits(size);
        o=gen.get_z_bits(size);
        o|=mpz_class(1)<<(size-1);
        o|=mpz_class(1);
    mpz_nextprime(o.get_mpz_t(),o.get_mpz_t());
    while(mpz_probab_prime_p (o.get_mpz_t(),50)==0){
        mpz_nextprime(o.get_mpz_t(),o.get_mpz_t());
    }

    return o;
}
template<>
mpz_class gcd_(mpz_class p,mpz_class q){
    return gcd(p,q);
}
template<>
mpz_class pow_(mpz_class& x,mpz_class & e,mpz_class & n){
mpz_class out;
 mpz_powm (out.get_mpz_t(),x.get_mpz_t(),e.get_mpz_t(),n.get_mpz_t());
 return out;
}

mpz_class mulmod_(mpz_class a,mpz_class b,mpz_class mod){
    a=a%mod;
    b=b%mod;
    if ( b < a ) {
    	mpz_class temp = a; a = b; b = temp;
    }

    mpz_class result = 0;
    while ( a > 0 ) {
        if ( a % 2 == 1 ) {
        	result = ( result + b ) % mod;
        };
        b = ( b << 1 ) % mod;
        a >>= 1;
    }
    return result;
}


template<>
mpz_class sqrtmod_(mpz_class x,mpz_class p){
    mpz_class tmp;
    if (legendre(x, p) != 1 ){
        return 0;
    }
    // Factor out powers of 2 from p - 1
    mpz_class q = p - 1;
    size_t s = 0;
    while ( q % 2 == 0 ) {
        q /= 2;
        s += 1;
    }

    if ( s == 1 ) {
        tmp=( p + 1 ) / 4;
	    mpz_class result =  pow_(x, tmp, p);
	    return result;
    }

    // Find a non-square z such as ( z | p ) = -1
    mpz_class z = 2;
	while ( legendre(z, p) != p - 1 ) {
		z += 1;
    }
    mpz_class c = pow_(z, q, p);
    mpz_class t = pow_(x, q, p);
    size_t m = s;
    tmp=( q + 1 ) >> 1;
    mpz_class result = pow_(x,tmp , p);

    while ( t != 1 ) {
        size_t i = 1;
        z = mulmod_(t, t, p);
        while ( z != 1 && i < m - 1 ) {
            i += 1;
            z = mulmod_(z, z, p);
        }
        tmp= 1 << ( m - i - 1 );
        mpz_class b = pow_(c,tmp, p);
        c = mulmod_(b, b, p);
        t = mulmod_(t, c, p);
        m = i;
        result = mulmod_(result, b, p);
    }
    return result;
}

template<>
mpz_class phi_(mpz_class p,mpz_class q){
    mpz_class q_1=q-1;
    mpz_class p_1=p-1;
    return (p_1*q_1);//does not work if we uses lambda (phi/gdb(p_1,q_1))
};


#endif