#include "branch_prune_rsa/nocrt.hh"
#include "solver_run.hh"

class RSA_solver_run_nocrt : public RSA_solver_run{
    int window=6;
    float cplx=30;
    std::vector<char> corrupt_dbits;
    int thread_count;
    public:
    RSA_solver_run_nocrt(RSA_gen_mpz* _rsa_gen):RSA_solver_run(_rsa_gen){}
    bool prepare(argparse::ArgumentParser& aparser,size_t _thread_count)override{
        cplx=aparser.get<float>("--cplx");
        corrupt_dbits=rsa_gen->sliding_window_dbits(window,cplx);
        thread_count=_thread_count;
        return true;
    }
    bool run(void)override{
        BranchAndPrune_RSA_NOCRT<mpz_class>::solve(rsa_gen->e,rsa_gen->n,corrupt_dbits,thread_count);
        return true;
    }
    void print_result(void)override{
        std::cout<<"gen p:"<<rsa_gen->p<<std::endl;
        std::cout<<"gen q:"<<rsa_gen->q<<std::endl;
    };
    static RSA_solver_run* create(RSA_gen_mpz* _rsa_gen){
        return new RSA_solver_run_nocrt(_rsa_gen);
    };
};
bool _no_crt_a=RSA_solver_run::REGISTER_RUN<RSA_solver_run_nocrt>("nocrt");