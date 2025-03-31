#include "branch_prune_rsa/bnp_rsa.hh"

#include <iostream>
//#include <format>
#include <sstream>

template<typename bignum_t=mpz_class>
class BranchAndPrune_RSA_NOCRT: public BranchAndPrune_RSA_BranchTool<bignum_t>
{
    using queue_data_ptr=Branch_WorkloadHelper::queue_data_ptr;
    using bignum_ptr=std::shared_ptr<bignum_t>;
    using Parent=BranchAndPrune_RSA_BranchTool<bignum_t>;
    using Solver=RSA_solver_helper<bignum_t>;

    public:
    FORCE_INHERIT(Parent,max_i);
    FORCE_INHERIT(Parent,tk);
    FORCE_INHERIT(Parent,last_ukn_d_bit);
    FORCE_INHERIT(Parent,d_bit_vector);
    FORCE_INHERIT(Parent,d_bit);
    FORCE_INHERIT(Solver,d_from_bits);

    FORCE_INHERIT(Solver,cond_bit_match_e);
    FORCE_INHERIT(Solver,cond_bit_differ_e);
    FORCE_INHERIT(Solver,pq_cond);
    FORCE_INHERIT(Solver,pqd_cond);

    FORCE_INHERIT(Solver,factor_check);
    FORCE_INHERIT(Parent,update_score);

    FORCE_INHERIT(Parent,spawnSlowBranch);
    FORCE_INHERIT(Parent,spawnBranch);

    FORCE_INHERIT(Parent,check_d_complete);
    FORCE_INHERIT(Parent,restore_param_pqd);;
    FORCE_INHERIT(Parent,build_param_pqd);




    protected:


    public:
    BranchAndPrune_RSA_NOCRT(bignum_ptr E, bignum_ptr N,bignum_t k, std::vector<char> dbits);
    ~BranchAndPrune_RSA_NOCRT(){
    }
    private:

    bool forward_pqd(bignum_ptr& _p,bignum_ptr& _q, bignum_ptr& _d,
        char pbit, char qbit, char dbit, size_t i);

    
    bool branch_pqd(bignum_ptr& p,bignum_ptr& q, bignum_ptr& d,size_t i);
    protected:
    bool branch_compute(queue_data_ptr args)override;

    public:
    static std::optional<std::pair<bignum_t,bignum_t>>
    solve(bignum_t E, bignum_t N,std::vector<char> dbits,size_t th_count);

};

//template <class bignum_t=mpz_class>
//void RSA_branch_prune_nocrt(bignum_t E, bignum_t N,std::vector<char> dbits,size_t th_count){
//    //finding k
//    std::vector<bignum_t> ordered_klist=RSA_solver_helper<bignum_t>::find_k(E,N,dbits);
//    for(bignum_t k :ordered_klist){
//        BranchAndPrune_RSA_NOCRT<bignum_t> solver(E,N,k,dbits);
//        if(solver.solve(th_count)){
//            CVERBOSE<<"result found:"<<solver.P<<","<<solver.Q<<std::endl;
//            return;
//        }
//        //solver had an error
//        if(!solver.finish())
//            return;
//            
//    }
//    CVERBOSE<<"not found"<<std::endl;
//}