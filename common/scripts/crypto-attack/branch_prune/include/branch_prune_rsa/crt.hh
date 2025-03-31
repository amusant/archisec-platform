#include "branch_prune_rsa/bnp_rsa.hh"

#include <iostream>
//#include <format>
#include <sstream>
#include <iomanip>
template<typename bignum_t=mpz_class>
class BranchAndPrune_RSA_CRT: public BranchAndPrune_RSA_BranchTool<bignum_t>
{
    

    using bignum_ptr=std::shared_ptr<bignum_t>;
    using queue_data_ptr=Branch_WorkloadHelper::queue_data_ptr;
    using Parent=BranchAndPrune_RSA_BranchTool<bignum_t>;
    using Solver=RSA_solver_helper<bignum_t>;
    using BranchAndPruneRSA=BranchAndPrune_RSA_Base<bignum_t>;

    using typename BranchAndPrune_RSA_Base<bignum_t>::params;
    FORCE_INHERIT(Solver,factor_check);
    FORCE_INHERIT(Solver,d_from_bits);
    FORCE_INHERIT(Solver,factor_overgrow_check);
    FORCE_INHERIT(Solver,zk_cond);
    FORCE_INHERIT(Solver,zk_cond_extension);
    FORCE_INHERIT(Solver,cond_bit_match);
    FORCE_INHERIT(Solver,pq_cond);
    FORCE_INHERIT(Solver,pqd_cond);
    FORCE_INHERIT(Solver,pdp_cond);
    FORCE_INHERIT(Solver,qdq_cond);


    FORCE_INHERIT(Parent,update_score);

    FORCE_INHERIT(Parent,spawnSlowBranch);
    FORCE_INHERIT(Parent,spawnBranch);

    FORCE_INHERIT(Parent,check_dp_dq_complete);
    
    FORCE_INHERIT(Parent,build_param_pqdpdq);
    FORCE_INHERIT(Parent,restore_param_pqdpdq);

    FORCE_INHERIT(Parent,dp_bit_vector);
    FORCE_INHERIT(Parent,dq_bit_vector);
    FORCE_INHERIT(Parent,tkp);
    FORCE_INHERIT(Parent,tkq);
    FORCE_INHERIT(Parent,dp_bit);
    FORCE_INHERIT(Parent,dq_bit);

    FORCE_INHERIT(Parent,last_ukn_dp_bit);
    FORCE_INHERIT(Parent,last_ukn_dq_bit);
    FORCE_INHERIT(Parent,max_i);
    FORCE_INHERIT(Branch_Workload,my_thread_stores);
    FORCE_INHERIT(Branch_Workload,this_thread_store);

    //using RSA_solver_helper<bignum_t>::~RSA_solver_helper<bignum_t>;

     bignum_t _score() override;
    virtual std::string score()override;

    void update_score(size_t i)override;
    protected:


    public:
    BranchAndPrune_RSA_CRT(bignum_ptr E, bignum_ptr N,
    bignum_t k,bignum_t kp,bignum_t kq, std::vector<char> dbits,
     std::vector<char> dp_bits,std::vector<char> dq_bits,
     size_t nbits);

    ~BranchAndPrune_RSA_CRT(){
    }
    private:
       bool forward_pqdpdq(bignum_ptr& _p,bignum_ptr& _q, 
         bignum_ptr& _dp, bignum_ptr& _dq,
        char pbit, char qbit, char dpbit,char dqbit,
         size_t i);


    bool branch_pqdpdq(bignum_ptr& p,bignum_ptr& q,
            bignum_ptr& dp,bignum_ptr& dq,
            size_t i);

    protected:
    bool branch_compute (queue_data_ptr arg)override;
    public:
    static std::optional<std::pair<bignum_t,bignum_t>>
     solve(bignum_t E, bignum_t N,size_t size,
        std::vector<char> dbits,std::vector<char> dp_bits,std::vector<char> dq_bits,
        size_t th_count,std::vector<size_t>k_hints={});

};



//template <class bignum_t=mpz_class>
//std::optional<std::pair<bignum_t,bignum_t>> RSA_branch_prune_crt(bignum_t E, bignum_t N,size_t size,
//std::vector<char> dbits,std::vector<char> dp_bits,std::vector<char> dq_bits,
//size_t th_count,std::vector<size_t>k_hints={}){
//    //finding k
//    std::vector<bignum_t> ordered_klist=RSA_solver_helper<bignum_t>::find_k(E,N,dbits);
//    bignum_t kp,kq;
//    for(auto k:k_hints){
//        auto it=std::find(ordered_klist.begin(),ordered_klist.end(),bignum_t(k));
//        CVERBOSE<<"K_HINT already in list at "<<it-ordered_klist.begin()<<std::endl;
//        ordered_klist.insert(ordered_klist.begin(),bignum_t(k));
//    }
//    for(size_t i=0;i<ordered_klist.size();i++){
//        bignum_t k=ordered_klist[i];
//        CVERBOSE<<"trying with k="<<k<<"("<<std::setprecision(4)<<(i*100.0d)/ordered_klist.size()<<"%:"<<i<<"/"<<ordered_klist.size()<<")"<<std::endl;
//        RSA_solver_helper<bignum_t>::compute_kp_kq(E,N,k,kp,kq);
//        if(!RSA_solver_helper<bignum_t>::kp_kq_check(E,N,kp,kq)){
//            CVERBOSE<<"skipping:"<<kp<<","<<kq<<std::endl;
//            continue;
//        }
//        {
//            BranchAndPrune_RSA_CRT<bignum_t> solver(E,N,k,kp,kq,dbits,dp_bits,dq_bits,size);
//            if(solver.solve(th_count)){
//                CVERBOSE<<"result found:"<<solver.P<<","<<solver.Q<<std::endl;
//                return {std::pair(solver.P,solver.Q)};
//            }
//            //solver had an error
//            if(!solver.finish())
//                return {};
//
//        }
//        {
//            //inverting kp and kq
//            BranchAndPrune_RSA_CRT<bignum_t> solver2(E,N,k,kq,kp,dbits,dp_bits,dq_bits,size);
//            if(solver2.solve(th_count)){
//                CVERBOSE<<"result found:"<<solver2.P<<","<<solver2.Q<<std::endl;
//                return {std::pair(solver2.P,solver2.Q)};
//            }
//            if(!solver2.finish())
//                return {};
//        }
//    }
//    CVERBOSE<<"not found"<<std::endl;
//    return {};
//}