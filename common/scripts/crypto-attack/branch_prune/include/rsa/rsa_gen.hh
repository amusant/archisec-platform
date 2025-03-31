#include <iostream>

#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <stdbool.h>
#include <execinfo.h>
#include <signal.h>

#include <sched.h>
#include <sys/resource.h>
#include <sys/time.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <assert.h>
#include <pthread.h>
#include <stdint.h>
#include <string.h>
#include <map>
#include "rsa_tools.hh"
#include <openssl/pem.h>
#include <openssl/evp.h>
#include <openssl/bio.h>
#include <openssl/rsa.h>
#include "verbose.hh"
class RSA_gen_mpz
{
    using bignum_t=mpz_class;
    public:
    size_t nbit=1024;

    bignum_t p;bignum_t q;
    bignum_t n;
    bignum_t phi_n;

    bignum_t e;

    bignum_t d;
    bignum_t dp;
    bignum_t dq;

    bignum_t k,kp,kq;
    bignum_t invq;
    bignum_t dp_tilde,dq_tilde;

    void compute_rsa(){
        //E and primes need to be set
        if(p==0 || q ==0 || e==0){
            return;
        }
        n=p*q;
        compute_d();
    }
    void compute_k_factors(){
        kp=0;kq=0;k=0;
        k=(e*d-1)/(n-p-q+1);
        kp=(e*dp-1)/(p-1);
        kq=(e*dq-1)/(q-1);
    }
    void compute_d(void){
        bignum_t _minus_1=minus_1();
        phi_n=phi_(p,q);
        d=pow_(e,_minus_1,phi_n);
        bignum_t p_1=p-1;
        bignum_t q_1=q-1;
        dp=pow_(e,_minus_1,p_1);
        dq=pow_(e,_minus_1,q_1);
        invq=pow_(q,_minus_1,p);
        compute_k_factors();
    }

    void generate_new_primes(void){
        p=random_prime(nbit/2,1);
        q=random_prime(nbit/2,2);
        compute_rsa();
    }
    public:
    void set_primes(bignum_t _p,bignum_t _q)
    {
        if(n!=_p*_q && n!=0){
            return;
        }
        p=_p;q=_q;
        compute_rsa();
    }
    private:
    
    bignum_t minus_1()const{
        return bignum_t(-1);
    };

    std::vector<char> bits(bignum_t x, size_t len){
        std::vector<char> out{};
        for(size_t i=0;i<len;i++){
            char b=bit_(x,i);
            char bit=b?'1':'0';
            out.push_back(bit);
        }
        return out;
    }
    public:
    std::vector<char> pbits(){
        return bits(p,nbit/2);
    }
    std::vector<char> qbits(){
        return bits(q,nbit/2);
    }
    std::vector<char> dbits(){
        return bits(d,nbit);
    }

    std::vector<char> dpbits(){
        return bits(dp,nbit/2);
    }
    std::vector<char> dqbits(){
        return bits(dq,nbit/2);
    }
    void elipse_test(std::ostream& cout=std::cout){
        bignum_t lp=(d-dp)/(p-1);
        bignum_t lq=(d-dq)/(q-1);
        cout<<"lp:"<<lp<<std::endl;
        cout<<"lq:"<<lq<<std::endl;
        bignum_t A=k*k*n;
        bignum_t B=(kp+e*lp+k)*(kq+e*lq+k);
        cout<<"elipse:"<<A<<"="<<B<<"->"<<(A==B)<<std::endl;
        bignum_t det_p=kp+k;//a
        bignum_t det_q=kp+k;//b
        bignum_t c=A-det_p*det_q;
        //
        //while(x>0){
        //    
        //    if((A-det_q*(det_p+x))%(det_q+x)==0){
        //        std::cout<<"lp?:"<<x/e<<std::endl;
        //    }
        //    x-=e;
        //}

    }
    public:
    std::vector<char> corrupt_dpdq_bits_from_SM(std::string sm,int window){
        std::vector<char> out;
        for(auto a : sm){
            switch(a){
                case 'S':
                case 's':
                    out.push_back('0');
                    break;
                case 'M':
                case 'm':
                out.push_back('1');
                    for(int i=1;i<window;i++){
                        out.push_back('X');
                    }
                    break;
                case 'X':
                case 'x':
                    out.push_back('X');
                    break;
                default:
                    exit(1);
            }
        }
        std::reverse(out.begin(),out.end());
        return out;
    }

    void configure_pubkey(std::string path){
        p=0;
        q=0;
        d=0;
        dp=0;
        dq=0;
        kp=0;kq=0;k=0;
        phi_n=0;
        FILE* f=fopen(path.c_str(),"r");
        if(f==NULL){
            std::cerr<<"Error opening file "<<path<<std::endl;
        }
        RSA* pPubKey=PEM_read_RSA_PUBKEY(f,NULL,NULL,NULL);
        if(pPubKey==NULL){
            std::cerr<<"Error with key file "<<path<<std::endl;
        }
        nbit=RSA_size(pPubKey)*8;
        n=ssl_bn_to_bignum(RSA_get0_n(pPubKey));
        e=ssl_bn_to_bignum(RSA_get0_e(pPubKey));
        fclose(f);
    }
    bignum_t ssl_bn_to_bignum(const BIGNUM* bn){
        if(!bn){
            std::cerr<<"translating empty BN "<<std::endl;
            //throw std::runtime_error("SSL BN conversion ERROR");
        }
        //size_t s=BN_num_bits(bn)+1;
        char* hex=BN_bn2hex(bn);
        bignum_t out=bignum_t(hex,16);
        OPENSSL_free(hex);
        return out;
    }
    template <typename T>
    class OpenSSLDeleter{
        public:
        void operator()(T* t) const{
            OPENSSL_free(t);
        }
    };
    std::unique_ptr<BIGNUM,OpenSSLDeleter<BIGNUM>> bignum_to_ssl_bn(bignum_t& in){
        std::string hex=in.get_str(16);
        BIGNUM *out=BN_new();
        BN_hex2bn(&out,hex.c_str());
        return std::unique_ptr<BIGNUM,OpenSSLDeleter<BIGNUM>>(out);
    }


    void configure_privkey(std::string path){
        p=0;
        q=0;
        d=0;
        dp=0;
        dq=0;

        FILE* f=fopen(path.c_str(),"r");
        if(f==NULL){
            std::cerr<<"Error opening file "<<path<<std::endl;
        }
        RSA* pPrivKey=PEM_read_RSAPrivateKey(f,NULL,NULL,NULL);
        if(pPrivKey==NULL){
            std::cerr<<"Error with key file "<<path<<std::endl;
        }
        nbit=RSA_size(pPrivKey)*8;
        n=ssl_bn_to_bignum(RSA_get0_n(pPrivKey));
        e=ssl_bn_to_bignum(RSA_get0_e(pPrivKey));
        d=ssl_bn_to_bignum(RSA_get0_d(pPrivKey));
        dp=ssl_bn_to_bignum(RSA_get0_dmp1(pPrivKey));
        dq=ssl_bn_to_bignum(RSA_get0_dmq1(pPrivKey));
        p=ssl_bn_to_bignum(RSA_get0_p(pPrivKey));
        q=ssl_bn_to_bignum(RSA_get0_q(pPrivKey));
        compute_k_factors();
        fclose(f);
    }
    void save_as_private_pem(std::string path){
        if(p==0 || p==0){
            std::cerr<<"key incomplete!! can not be saved as private key"<<std::endl;
            return;
        }
        compute_d();//recompute D in case it is not ready
        RSA* pPrivKey=RSA_new();
        auto bn_p=bignum_to_ssl_bn(p);
        auto bn_q=bignum_to_ssl_bn(q);

        auto bn_n=bignum_to_ssl_bn(n);
        auto bn_e=bignum_to_ssl_bn(e);
        auto bn_d=bignum_to_ssl_bn(d);
        auto bn_dp=bignum_to_ssl_bn(dp);
        auto bn_dq=bignum_to_ssl_bn(dq);
        auto bn_iq=bignum_to_ssl_bn(invq);
        RSA_set0_key(pPrivKey,bn_n.release(),bn_e.release(),bn_d.release());
        RSA_set0_factors(pPrivKey,bn_p.release(),bn_q.release());
        RSA_set0_crt_params(pPrivKey,bn_dp.release(),bn_dq.release(),bn_iq.release());
        if(!RSA_check_key(pPrivKey)){
            std::cerr<<"key validation failed"<<std::endl;
            return;
        }
        FILE * f=fopen(path.c_str(),"w+");
        PEM_write_RSAPrivateKey(f,pPrivKey,NULL,NULL,0,NULL,NULL);
        fclose(f);
    }
    std::vector<std::vector<char> >list_possible_dpdqbits(std::vector<char> dpdqbits){
        if (dpdqbits.size()==nbit/2){
            return {dpdqbits};
        }else{//not enough bit we have to add more
            int missing_bits=nbit/2-dpdqbits.size();
            std::vector<std::vector<char>>out;
            for(int i=0;i<missing_bits+1;i++){
                std::vector<char> new_dpbit(dpdqbits.begin(),dpdqbits.end());
                for(int ib=0;ib<i;ib++){
                    new_dpbit.insert(new_dpbit.begin(),'X');
                }
                for(int ia=i;ia<missing_bits;ia++){
                    //new_dpbit.push_back('X');
                }
                out.push_back(new_dpbit);
            }
          
            return out;
        }
    }
    std::vector<std::vector<char> >list_possible_dqbits(std::vector<char> dqbits){
        return list_possible_dpdqbits(dqbits);
    }
    std::vector<std::vector<char> >list_possible_dpbits(std::vector<char> dpbits){
        return list_possible_dpdqbits(dpbits);
    }

    std::vector<char> sliding_window_bits(std::vector<char> bits,size_t window, float cplx){
        std::vector<char> out(bits.begin(),bits.end());
        size_t wnd=0;
        size_t _size=bits.size()*cplx;
        _size=(_size>bits.size())?bits.size():_size;
        for(size_t i=0;i<_size;i++){
            if(wnd==0 && out[i]=='1'){
                wnd=window-1;
            }else if(wnd>0){
                out[i]='X';
                wnd--;
            }
        }
        return out;
    }

    std::vector<char> blind_sliding_window_bits(bignum_t d_x,bignum_t fact,size_t n,size_t window,bignum_t mask){
        std::vector<char> out=bits(d_x+mask*fact,n);
        size_t wnd=0;
        int _size=out.size();
        for(int i=_size-1;i>=0;i--){
            if(wnd==0 && out[i]=='1'){
                wnd=window-1;
            }else if(wnd>0){
                out[i]='X';
                wnd--;
            }
        }
        return out;
    }

    std::vector<char> sliding_window_dbits(size_t window, float cplx){
        std::vector<char> tmp=dbits();
        return sliding_window_bits(tmp,window,cplx);
    }
    void print_bits(std::vector<char> vec,std::ostream& output=std::cout){
        for(size_t i=0;i<vec.size();i++){
            output<<vec[i];
        }
    }
    public:
    RSA_gen_mpz(std::string pempath,bool isprivkey=false){
        if(isprivkey){
            configure_privkey(pempath);
        }else{
            configure_pubkey(pempath);
        }
    }
    RSA_gen_mpz(size_t _nbit,bignum_t _e=37):nbit(_nbit),
    e(_e){
        generate_new_primes();
    }
    void print_info(std::ostream& output=std::cout){
        std::vector<char> _pbits=pbits();
        std::vector<char> _qbits=qbits();
        std::vector<char> _dbits=dbits();
        std::vector<char> _dpbits=dpbits();
        std::vector<char> _dqbits=dqbits();

        output<<"p:"<<p<<std::endl;
        output<<"q:"<<q<<std::endl;
        output<<"n:"<<n<<std::endl;
        output<<"e:"<<e<<std::endl;
        output<<"d:"<<d<<std::endl;
        output<<"k:"<<k<<std::endl;
        output<<"kp:"<<kp<<std::endl;
        output<<"kq:"<<kq<<std::endl;

        output<<"p_bits:";
        print_bits(_pbits,output);
        output<<std::endl;
        output<<"q_bits:";
        print_bits(_qbits,output);
        output<<std::endl;


        output<<"d_bits:";
        print_bits(_dbits,output);
        output<<std::endl;
        output<<"dp_bits:";
        print_bits(_dpbits,output);
        output<<std::endl;
        output<<"dq_bits:";
        print_bits(_dqbits,output);
        output<<std::endl;
        elipse_test(output);

    }
};