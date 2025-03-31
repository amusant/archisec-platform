#include "branch_prune_rsa/crt.hh"
#include "solver_run.hh"


 class RSA_solver_run_sm_crt : public RSA_solver_run{
    using bignum_t=mpz_class;
    int window=5;
    float cplx=1.0;
    size_t rsa_nbits;
    std::vector<char> corrupt_dbits;
    std::vector<char> corrupt_dqbits;
    std::vector<char> corrupt_dpbits;
    argparse::ArgumentParser* aparser=nullptr;

    size_t mask_count= 20;
    size_t mask_b=6;//16 bit /// 28 bytes
    std::vector<std::vector<char>> corrupt_masked_dpbits;
    std::vector<std::vector<char>> corrupt_masked_dqbits;

    std::vector<size_t>k_hints;

    int thread_count;
    public:
    RSA_solver_run_sm_crt(RSA_gen_mpz* _rsa_gen):RSA_solver_run(_rsa_gen){}
    bool prepare(argparse::ArgumentParser& _aparser,size_t _thread_count)override{

        aparser=&_aparser;
        std::string dp_sm=aparser->get<std::string>("--dp-SM");
        std::string dq_sm=aparser->get<std::string>("--dq-SM");

        if(auto hint = aparser->present("--k-hint")){
            std::cerr<<"k_hint:"<<*hint<<std::endl;
            k_hints.push_back(std::stoul(*hint));
        }
        window=aparser->get<int>("--window");

        corrupt_dpbits=rsa_gen->corrupt_dpdq_bits_from_SM(dp_sm,window);
        corrupt_dqbits=rsa_gen->corrupt_dpdq_bits_from_SM(dq_sm,window);
        rsa_nbits=rsa_gen->nbit;
        
        
        CVERBOSE<<"corrupt dpbits:";
        rsa_gen->print_bits(corrupt_dpbits,CVERBOSE);
        CVERBOSE<<std::endl;

        CVERBOSE<<"corrupt dqbits:";
        rsa_gen->print_bits(corrupt_dqbits,CVERBOSE);
        CVERBOSE<<std::endl;


        //generate blind dp
        
        corrupt_dbits=std::vector<char>(rsa_nbits,'X');

        thread_count=_thread_count;
        return true;
    }
    bool run(void)override{
        
        CVERBOSE<<"CRT SM solver"<<std::endl;
        //we might need to laucnh thge solver multiple time
        for(auto dpbits: rsa_gen->list_possible_dpbits(corrupt_dpbits)){
            for(auto dqbits: rsa_gen->list_possible_dqbits(corrupt_dqbits)){
                CVERBOSE<<"NEW POSSIBLE DP DQ:";
                CVERBOSE<<"corrupt dpbits:";
                rsa_gen->print_bits(dpbits,CVERBOSE);

                CVERBOSE<<std::endl;
                CVERBOSE<<"corrupt dqbits:";
                rsa_gen->print_bits(dqbits,CVERBOSE);
                CVERBOSE<<std::endl;

                auto res=BranchAndPrune_RSA_CRT<mpz_class>::solve(rsa_gen->e,rsa_gen->n,rsa_nbits,corrupt_dbits,dpbits,dqbits,thread_count,k_hints);
                if(res.has_value()){
                    rsa_gen->set_primes(res.value().first,res.value().second);
                    return true;
                }
            }
        }
        return false;
    }
    void print_result(void)override{
        //we need to write the result to a file
        if(aparser->present("--priv-out")){
            
            std::string pathout=aparser->get<std::string>("--priv-out");
            CVERBOSE<<"saving key as:"<<pathout<<std::endl;
            rsa_gen->save_as_private_pem(pathout);
        }
    };
    public:
    static RSA_solver_run* create(RSA_gen_mpz* _rsa_gen){
        return new RSA_solver_run_sm_crt(_rsa_gen);
    };
};
bool _smcrt_ad=RSA_solver_run::REGISTER_RUN<RSA_solver_run_sm_crt>("SM-crt");