#include "branch_prune_rsa/crtfull.hh"
#include "solver_run.hh"


 class RSA_solver_run_crt_full : public RSA_solver_run{
    using bignum_t=mpz_class;
    int window=5;
    float cplx=1.0;
    size_t rsa_nbits;
    std::vector<char> corrupt_dbits;
    std::vector<char> corrupt_dqbits;
    std::vector<char> corrupt_dpbits;


    size_t mask_count= 20;
    size_t mask_b=6;//16 bit /// 28 bytes
    std::vector<std::vector<char>> corrupt_masked_dpbits;
    std::vector<std::vector<char>> corrupt_masked_dqbits;

    int thread_count;
    public:
    RSA_solver_run_crt_full(RSA_gen_mpz* _rsa_gen):RSA_solver_run(_rsa_gen){}
    bool prepare(argparse::ArgumentParser& aparser,size_t _thread_count)override{
        cplx=aparser.get<float>("--cplx");
        window=aparser.get<int>("--window");
        corrupt_dpbits=rsa_gen->sliding_window_bits(rsa_gen->dpbits(),window,cplx);
        corrupt_dqbits=rsa_gen->sliding_window_bits(rsa_gen->dqbits(),window,cplx);
        std::cout<<"corrupt dpbits:";
        rsa_gen->print_bits(corrupt_dpbits);
        std::cout<<std::endl;
        
        std::cout<<"corrupt dqbits:";
        rsa_gen->print_bits(corrupt_dqbits);
        std::cout<<std::endl;

        rsa_nbits=rsa_gen->nbit;


        //generate blind dp
        bignum_t mask;bignum_t mask_max=bignum_t(1)<<mask_b;
        for(size_t i=0;i<mask_count;i++){
            mask=random_bignum_int(bignum_t(0),mask_max);
            std::cout<<"mask_dp"<<mask<<std::endl;
            corrupt_masked_dpbits.push_back(rsa_gen->blind_sliding_window_bits(rsa_gen->dp,(rsa_gen->p-1),rsa_nbits,window,mask));
            mask=random_bignum_int(bignum_t(0),mask_max);
            corrupt_masked_dqbits.push_back(rsa_gen->blind_sliding_window_bits(rsa_gen->dq,(rsa_gen->q-1),rsa_nbits,window,mask));
        }
        
        corrupt_dbits=std::vector<char>(rsa_nbits,'X');
        thread_count=_thread_count;
        return true;
    }
    bool run(void)override{
        std::cout<<"Testing SW functions"<<std::endl;
        std::cout<<"pbits";rsa_gen->print_bits(rsa_gen->pbits());std::cout<<std::endl;
        std::cout<<"qbits";rsa_gen->print_bits(rsa_gen->qbits());std::cout<<std::endl;
        auto p_approx=RSA_solver_helper<bignum_t>::sw_p_approx(corrupt_masked_dpbits,rsa_nbits,mask_b);
        std::cout<<"pbits:   ";rsa_gen->print_bits(rsa_gen->pbits());std::cout<<std::endl;
        std::cout<<"p_approx:";rsa_gen->print_bits(p_approx);std::cout<<std::endl;

        exit(0);
        //std::cout<<"CRT FULL solver"<<std::endl;
        //RSA_branch_prune_crt_full(rsa_gen->e,rsa_gen->n,rsa_nbits,corrupt_dbits,corrupt_dpbits,corrupt_dqbits,thread_count);
        return true;
    }
    void print_result(void)override{
        std::cout<<"gen p:"<<rsa_gen->p<<std::endl;
        std::cout<<"gen q:"<<rsa_gen->q<<std::endl;
    };
    public:
    static RSA_solver_run* create(RSA_gen_mpz* _rsa_gen){
        return new RSA_solver_run_crt_full(_rsa_gen);
    };
};
bool _crt_ad=RSA_solver_run::REGISTER_RUN<RSA_solver_run_crt_full>("crtfull");