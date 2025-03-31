#include "branch_prune_rsa/bnp_rsa_base.hh"

#include <iostream>
//#include <format>
#include <sstream>

template<typename bignum_t=mpz_class>
class BranchAndPrune_RSA_BranchTool: public BranchAndPrune_RSA_Base<bignum_t>
{
    using bit_vector_t=std::vector<char>;
    using bignum_ptr=std::shared_ptr<bignum_t>;
    using Parent=BranchAndPrune_RSA_Base<bignum_t>;
    using Solver=RSA_solver_helper<bignum_t>;

    protected:
    bit_vector_t p_bit_vector;
    bit_vector_t q_bit_vector;
    bit_vector_t d_bit_vector;
    bit_vector_t dp_bit_vector;
    bit_vector_t dq_bit_vector;

    size_t last_ukn_p_bit;
    size_t last_ukn_q_bit;
    size_t last_ukn_dp_bit;
    size_t last_ukn_dq_bit;
    size_t last_ukn_d_bit;
    public:
    FORCE_INHERIT(Parent,spawnSlowBranch);
    FORCE_INHERIT(Parent,spawnBranch);
    FORCE_INHERIT(Parent,update_score);
    //FORCE_INHERIT(Parent,print);

    
    FORCE_INHERIT(Parent,build_param_pqdpdq);
    FORCE_INHERIT(Parent,restore_param_pqdpdq);
    FORCE_INHERIT(Solver,rsa_len);
    FORCE_INHERIT(Parent,correct_msb);
    FORCE_INHERIT(Parent,correct_lsb);
    FORCE_INHERIT(Parent,correct_bits);    
    FORCE_INHERIT(Parent,tk); 
    FORCE_INHERIT(Solver,tkq);
    FORCE_INHERIT(Solver,tkp);
    FORCE_INHERIT(Parent,max_i);
    FORCE_INHERIT(Parent,d_bits_str);
    FORCE_INHERIT(Parent,d_from_bits);
    FORCE_INHERIT(Parent,build_param_pqd);
    FORCE_INHERIT(Parent,build_param_pqddpdq);

    FORCE_INHERIT(Solver,pq_cond);
    FORCE_INHERIT(Solver,pqd_cond);
    FORCE_INHERIT(Solver,pdp_cond);
    FORCE_INHERIT(Solver,qdq_cond);
    FORCE_INHERIT(Solver,zk_cond_extension);
    FORCE_INHERIT(Solver,find_last_ukn_bit);


    FORCE_INHERIT(Solver,factor_check);
    FORCE_INHERIT(Solver,compute_PQ_from_D);
    FORCE_INHERIT(Solver,compute_PQ_from_DP_DQ);
    FORCE_INHERIT(Solver,cond_bit_match);
    FORCE_INHERIT(Solver,cond_bit_differ);
    FORCE_INHERIT(Solver,cond_bit_match_e);
    FORCE_INHERIT(Solver,cond_bit_differ_e);

    //using RSA_solver_helper<bignum_t>::~RSA_solver_helper<bignum_t>;


    protected:



    std::string branch_name(bignum_t& p,bignum_t& q, 
    bignum_t& dp, bignum_t& dq,
        size_t i);


    public:
    BranchAndPrune_RSA_BranchTool(bignum_ptr E, bignum_ptr N,
    bignum_t k,bignum_t kp,bignum_t kq, 
    bit_vector_t pbits,bit_vector_t qbits,
    bit_vector_t dbits, bit_vector_t dp_bits,bit_vector_t dq_bits,
     size_t nbits);



    //no D init
    BranchAndPrune_RSA_BranchTool(bignum_ptr E, bignum_ptr N,
    bignum_t k,bignum_t kp,bignum_t kq, std::vector<char> dbits,
     std::vector<char> dp_bits,std::vector<char> dq_bits,
     size_t nbits);
    

    //NO CRT Init
    BranchAndPrune_RSA_BranchTool(bignum_ptr E, bignum_ptr N,bignum_t k, std::vector<char> dbits);


    ~BranchAndPrune_RSA_BranchTool(){}
    private:
    BIT_E __bit(bit_vector_t& bit_vec, size_t i){
        if(i>=bit_vec.size()){
            return ZERO;
        }
        return (enum BIT_E)bit_vec[i];
    }
    protected:
    


    BIT_E p_bit(size_t i){
        return __bit(p_bit_vector,i);
    }
    BIT_E q_bit(size_t i){
        return __bit(q_bit_vector,i);
    }
    enum BIT_E d_bit(size_t i){
        return __bit(d_bit_vector,i);
    }
    enum BIT_E dp_bit(size_t i){
         return __bit(dp_bit_vector,i);
    }

    enum BIT_E dq_bit(size_t i){
        return __bit(dq_bit_vector,i);
    }


    bool check_d_complete(bignum_ptr& _d, size_t i);

    bool check_dp_dq_complete(bignum_ptr& _dp,bignum_ptr& _dq, size_t i);


};
