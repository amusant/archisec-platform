#include "branch_prune_rsa/crt.hh"
#include "solver_run.hh"


 class RSA_solver_run_crt : public RSA_solver_run{
    int window=5;
    float cplx=1.0;
    size_t rsa_nbits;
    std::vector<char> corrupt_dbits;
    std::vector<char> corrupt_dqbits;
    std::vector<char> corrupt_dpbits;

    int thread_count;
    public:
    RSA_solver_run_crt(RSA_gen_mpz* _rsa_gen):RSA_solver_run(_rsa_gen){}
    bool prepare(argparse::ArgumentParser& aparser,size_t _thread_count)override{
        cplx=aparser.get<float>("--cplx");
        window=aparser.get<int>("--window");
        corrupt_dpbits=rsa_gen->sliding_window_bits(rsa_gen->dpbits(),window,cplx);
        corrupt_dqbits=rsa_gen->sliding_window_bits(rsa_gen->dqbits(),window,cplx);
        rsa_nbits=rsa_gen->nbit;
        corrupt_dbits=std::vector<char>(rsa_nbits,'X');
        std::cout<<"corrupt dpbits:";
        rsa_gen->print_bits(corrupt_dpbits);
        std::cout<<std::endl;
        
        std::cout<<"corrupt dqbits:";
        rsa_gen->print_bits(corrupt_dqbits);
        std::cout<<std::endl;

        std::cout<<"corrupt dbits:";
        rsa_gen->print_bits(corrupt_dbits);
        std::cout<<std::endl;


        
        thread_count=_thread_count;
        return true;
    }
    bool run(void)override{
        std::cout<<"CRT solver"<<std::endl;
        auto res=BranchAndPrune_RSA_CRT<mpz_class>::solve(rsa_gen->e,rsa_gen->n,rsa_nbits,corrupt_dbits,corrupt_dpbits,corrupt_dqbits,thread_count);
        return true;
    }
    void print_result(void)override{
        std::cout<<"gen p:"<<rsa_gen->p<<std::endl;
        std::cout<<"gen q:"<<rsa_gen->q<<std::endl;
    };
    public:
    static RSA_solver_run* create(RSA_gen_mpz* _rsa_gen){
        return new RSA_solver_run_crt(_rsa_gen);
    };
};
bool _crt_a=RSA_solver_run::REGISTER_RUN<RSA_solver_run_crt>("crt");