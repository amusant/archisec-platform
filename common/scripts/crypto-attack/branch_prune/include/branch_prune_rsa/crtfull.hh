#include "branch_prune_rsa/bnp_rsa.hh"

#include <iostream>
//#include <format>
#include <sstream>

template<typename bignum_t=mpz_class>
class BranchAndPrune_RSA_CRTFull: public BranchAndPrune_RSA_BranchTool<bignum_t>
{
    
    using queue_data_ptr=Branch_WorkloadHelper::queue_data_ptr;
    using bignum_ptr=std::shared_ptr<bignum_t>;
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
    FORCE_INHERIT(Solver,cond_bit_differ);
    FORCE_INHERIT(Solver,pq_cond);
    FORCE_INHERIT(Solver,pqd_cond);
    FORCE_INHERIT(Solver,pdp_cond);
    FORCE_INHERIT(Solver,qdq_cond);


    FORCE_INHERIT(Parent,update_score);

    FORCE_INHERIT(Parent,spawnSlowBranch);
    FORCE_INHERIT(Parent,spawnBranch);

    FORCE_INHERIT(Parent,check_dp_dq_complete);
    FORCE_INHERIT(Parent,check_d_complete);
    
    FORCE_INHERIT(Parent,build_param_pqddpdq);
    FORCE_INHERIT(Parent,restore_param_pqddpdq);

    FORCE_INHERIT(Parent,dp_bit_vector);
    FORCE_INHERIT(Parent,dq_bit_vector);
    FORCE_INHERIT(Parent,d_bit_vector);
    FORCE_INHERIT(Parent,tk);
    FORCE_INHERIT(Parent,tkp);
    FORCE_INHERIT(Parent,tkq);

    FORCE_INHERIT(Parent,d_bit);
    FORCE_INHERIT(Parent,dp_bit);
    FORCE_INHERIT(Parent,dq_bit);
    FORCE_INHERIT(Parent,p_bit);
    FORCE_INHERIT(Parent,q_bit);

    FORCE_INHERIT(Parent,last_ukn_d_bit);
    FORCE_INHERIT(Parent,last_ukn_dp_bit);
    FORCE_INHERIT(Parent,last_ukn_dq_bit);
    FORCE_INHERIT(Parent,max_i);
    FORCE_INHERIT(Branch_Workload,my_thread_stores);
    FORCE_INHERIT(Branch_Workload,this_thread_store);

    //using RSA_solver_helper<bignum_t>::~RSA_solver_helper<bignum_t>;

     bignum_t _score();
    virtual std::string score();

    void update_score(size_t i);
    protected:


    public:
    BranchAndPrune_RSA_CRTFull(bignum_ptr E, bignum_ptr N,
    bignum_t k,bignum_t kp,bignum_t kq,
    std::vector<char> pbits,std::vector<char> qbits,
    std::vector<char> dbits,
     std::vector<char> dp_bits,std::vector<char> dq_bits,
     size_t nbits);

    ~BranchAndPrune_RSA_CRTFull(){
    }

    private:
    bool forward_pqddpdq(bignum_ptr& _p,bignum_ptr& _q, bignum_ptr& _d,
         bignum_ptr& _dp, bignum_ptr& _dq,
        char pbit, char qbit, char dbit, char dpbit,char dqbit,
         size_t i);


 
    

    bool branch_pqddpdq(bignum_ptr& p,bignum_ptr& q,
    bignum_ptr& d,bignum_ptr& dp,bignum_ptr& dq,
    size_t i);

    protected:
    bool branch_compute (queue_data_ptr arg)override;
    public:
    static std::optional<std::pair<bignum_t,bignum_t>>
    solve(bignum_t E, bignum_t N,size_t size,
        std::vector<char>& dbits,std::vector<char>& dp_bits,std::vector<char>& dq_bits,
        size_t th_count);
};

//template <class bignum_t=mpz_class>
//void RSA_branch_prune_crt_full(bignum_t E, bignum_t N,size_t size,
//std::vector<char>& dbits,std::vector<char>& dp_bits,std::vector<char>& dq_bits,
//size_t th_count){
//    
//    std::vector pbits=std::vector<char>(size/2,'X');
//    std::vector qbits=std::vector<char>(size/2,'X');
//    //finding k
//    std::vector<bignum_t> ordered_klist=RSA_solver_helper<bignum_t>::find_k(E,N,dbits);
//    bignum_t kp,kq;
//    
//    for(bignum_t k :ordered_klist){
//        std::cout<<"trying with k="<<k<<std::endl;
//        RSA_solver_helper<bignum_t>::compute_kp_kq(E,N,k,kp,kq);
//        if(!RSA_solver_helper<bignum_t>::kp_kq_check(E,N,kp,kq)){
//            std::cout<<"skipping:"<<kp<<","<<kq<<std::endl;
//            continue;
//        }
//        {
//            BranchAndPrune_RSA_CRTFull<bignum_t> solver(E,N,k,kp,kq,pbits,qbits,dbits,dp_bits,dq_bits,size);
//            if(solver.solve(th_count)){
//                std::cout<<"result found:"<<solver.P<<","<<solver.Q<<std::endl;
//                return;
//            }
//            //solver had an error
//            if(!solver.finish())
//                return;
//        }
//        {
//            //inverting kp and kq
//            BranchAndPrune_RSA_CRTFull<bignum_t> solver2(E,N,k,kq,kp,pbits,qbits,dbits,dp_bits,dq_bits,size);
//            if(solver2.solve(th_count)){
//                std::cout<<"result found:"<<solver2.P<<","<<solver2.Q<<std::endl;
//                return;
//            }
//            if(!solver2.finish())
//                return;
//        }
//    }
//    std::cout<<"not found"<<std::endl;
//}