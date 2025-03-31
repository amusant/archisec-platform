#include "branch_prune.hh"

#include "rsa/rsa_solver.hh"
#include <iostream>
//#include <format>
#include <sstream>
#include <optional>

#define FORCE_INHERIT(PARENT,method) using PARENT::method

template<typename bignum_t=mpz_class>
class BranchAndPrune_RSA_Base: public Branch_Workload,public RSA_solver_helper<bignum_t>
{
    bignum_t last_score;
    std::mutex score_mutex;
    protected:
    size_t max_i;
    using bignum_ptr=std::shared_ptr<bignum_t>;
    using Parent= RSA_solver_helper<bignum_t>;
    using Solver=RSA_solver_helper<bignum_t>;

    //using RSA_solver_helper<bignum_t>::~RSA_solver_helper<bignum_t>;
    public:
    FORCE_INHERIT(Solver,rsa_len);
    FORCE_INHERIT(Solver,extend_pqd);
    FORCE_INHERIT(Solver,extend_pqdpdq);
    FORCE_INHERIT(Solver,extend_pqddpdq);
    FORCE_INHERIT(Solver,correct_msb);
    FORCE_INHERIT(Solver,d_from_bits);
    FORCE_INHERIT(Solver,correct_bits);
    FORCE_INHERIT(Solver,d_bits_str);
    FORCE_INHERIT(Solver,factor_check);
    FORCE_INHERIT(Solver,tk);
    FORCE_INHERIT(Branch_Workload,spawnSlowBranch);
    FORCE_INHERIT(Solver,compute_PQ_from_D);
    protected:
    virtual void update_score(size_t i);
    
    virtual bignum_t _score();
    virtual std::string score();
    double score_eta_s(double s);
    
    std::string score_delta(void);

    
    struct params{
        bignum_ptr p;bignum_ptr q;
        bignum_ptr d;
        bignum_ptr dp; bignum_ptr dq;
        size_t i; 
        char pbit:1;
        char qbit:1;
        char dbit:1;
        char dpbit:1;
        char dqbit:1;
    };
    void* build_param_pqd(bignum_ptr& p,bignum_ptr& q, bignum_ptr& d,
        char pbit, char qbit, char dbit,size_t i);
        
    void* build_param_pqdpdq(bignum_ptr& p,bignum_ptr& q, 
        bignum_ptr& dp, bignum_ptr& dq,
        char pbit, char qbit, char dpbit,char dqbit,size_t i);

    void* build_param_pqddpdq(bignum_ptr& p,bignum_ptr& q, 
        bignum_ptr& d,bignum_ptr& dp, bignum_ptr& dq,
        char pbit, char qbit, 
        char dbit,char dpbit,char dqbit,size_t i);

    void restore_param_pqd(void* param,bignum_ptr& p,bignum_ptr& q, bignum_ptr& d,size_t& i);
    void restore_param_pqdpdq(void* param,bignum_ptr& p,bignum_ptr& q,
        bignum_ptr& dp, bignum_ptr& dq ,size_t& i);
    void restore_param_pqddpdq(void* param,bignum_ptr& p,bignum_ptr& q,
        bignum_ptr& d,bignum_ptr& dp, bignum_ptr& dq ,size_t& i);

    //constructor
    public:
    BranchAndPrune_RSA_Base(bignum_ptr E, bignum_ptr N,bignum_t k, size_t nbits)
    : Branch_Workload(),RSA_solver_helper<bignum_t>(E,N,k,nbits){
        max_i=rsa_len()/2;
        last_score=(bignum_t(1)<<max_i);
    }
    BranchAndPrune_RSA_Base(bignum_ptr E, bignum_ptr N,bignum_t k,bignum_t kp,bignum_t kq, size_t nbits)
    : Branch_Workload(),RSA_solver_helper<bignum_t>(E,N,k,kp,kq,nbits){
        max_i=rsa_len()/2;
        last_score=(bignum_t(1)<<max_i);
    }


    ~BranchAndPrune_RSA_Base(){
        //if(!has_finished()){
        //    //std::cerr<<"destroyed"<<std::endl;
        //    //expunge_and_report();
        //    //close_threads();
        //}
    }
    private:

};

