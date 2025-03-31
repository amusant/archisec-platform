#include "branch_prune_rsa/bnp_rsa.hh"

using bignum_t=mpz_class;

template<>
std::string BranchAndPrune_RSA_BranchTool<bignum_t>::branch_name(bignum_t& p,bignum_t& q, 
    bignum_t& dp, bignum_t& dq,
        size_t i){
        std::stringstream out;
        out<<"("<<p<<","<<q<<","<<dp<<","<<dq<<","<<i<<")";
        return out.str();
    }


template<>
BranchAndPrune_RSA_BranchTool<bignum_t>::BranchAndPrune_RSA_BranchTool(bignum_ptr E, bignum_ptr N,
        bignum_t k,bignum_t kp,bignum_t kq, 
        bit_vector_t pbits,bit_vector_t qbits,
        bit_vector_t dbits, bit_vector_t dp_bits,bit_vector_t dq_bits,
         size_t nbits)
        : BranchAndPrune_RSA_Base<bignum_t>(E,N,k,kp,kq,nbits){
    
            p_bit_vector=pbits;
            q_bit_vector=qbits;
    
            correct_bits(q_bit_vector,rsa_len()/2);
            correct_bits(p_bit_vector,rsa_len()/2);
    
            d_bit_vector=dbits;
            correct_bits(d_bit_vector,rsa_len());
            correct_msb(d_bit_vector);
            correct_lsb(d_bit_vector,tk);
    
            dp_bit_vector=dp_bits;
            dq_bit_vector=dq_bits;
            correct_bits(dp_bit_vector,rsa_len()/2);
            correct_bits(dq_bit_vector,rsa_len()/2);
    
            correct_lsb(dp_bit_vector,tkp);
            correct_lsb(dq_bit_vector,tkq);
    
    
            CVERBOSE<<"solver inited with "<<*E<<","<<*N<<std::endl;
            if(kp!=0)
                CVERBOSE<<"Kp="<<kp<<" tau(Kp)="<<tkp<<std::endl;
            if(kq!=0)
                CVERBOSE<<"Kq="<<kq<<" tau(Kq)="<<tkq<<std::endl;
            
    
            last_ukn_dp_bit=find_last_ukn_bit(dp_bit_vector);
            last_ukn_dq_bit=find_last_ukn_bit(dq_bit_vector);
            last_ukn_d_bit=find_last_ukn_bit(d_bit_vector);
            last_ukn_p_bit=find_last_ukn_bit(p_bit_vector);
            last_ukn_q_bit=find_last_ukn_bit(p_bit_vector);
            CVERBOSE<<" max_i:"<<max_i<<
            " rsa_len:"<<rsa_len()<<std::endl;
    
}

template<>
BranchAndPrune_RSA_BranchTool<bignum_t>::BranchAndPrune_RSA_BranchTool(bignum_ptr E, bignum_ptr N,
    bignum_t k,bignum_t kp,bignum_t kq, std::vector<char> dbits,
     std::vector<char> dp_bits,std::vector<char> dq_bits,
     size_t nbits)
    : BranchAndPrune_RSA_Base<bignum_t>(E,N,k,kp,kq,nbits){

        d_bit_vector=dbits;
        correct_bits(d_bit_vector,rsa_len());
        correct_msb(d_bit_vector);
        correct_lsb(d_bit_vector,tk);

        dp_bit_vector=dp_bits;
        dq_bit_vector=dq_bits;
        correct_bits(dp_bit_vector,rsa_len()/2);
        correct_bits(dq_bit_vector,rsa_len()/2);

        correct_lsb(dp_bit_vector,tkp);
        correct_lsb(dq_bit_vector,tkq);


        CVERBOSE<<"solver inited with "<<*E<<","<<*N<<std::endl;
        if(kp!=0)
            CVERBOSE<<"Kp="<<kp<<" tau(Kp)="<<tkp<<std::endl;
        if(kq!=0)
            CVERBOSE<<"Kq="<<kq<<" tau(Kq)="<<tkq<<std::endl;
        

        last_ukn_dp_bit=find_last_ukn_bit(dp_bit_vector);
        last_ukn_dq_bit=find_last_ukn_bit(dq_bit_vector);
        last_ukn_d_bit=find_last_ukn_bit(d_bit_vector);
        CVERBOSE<<" max_i:"<<max_i<<
        " rsa_len:"<<rsa_len()<<std::endl;

}

template<>
BranchAndPrune_RSA_BranchTool<bignum_t>::BranchAndPrune_RSA_BranchTool(bignum_ptr E, bignum_ptr N,bignum_t k, std::vector<char> dbits)
: BranchAndPrune_RSA_Base<bignum_t>(E,N,k,dbits.size()){
    d_bit_vector=dbits;
    correct_bits(d_bit_vector,rsa_len());
    correct_msb(d_bit_vector);
    correct_lsb(d_bit_vector,tk);
    last_ukn_d_bit=0;
    CVERBOSE<<"solver inited with "<<*E<<","<<*N<<std::endl;
    CVERBOSE<<"K="<<k<<" tau(k)="<<tk<<std::endl;
    CVERBOSE<<"D="<<d_bits_str(d_bit_vector)<<std::endl;
    bignum_t d=d_from_bits(d_bit_vector,0,tk+1);
    last_ukn_d_bit=find_last_ukn_bit(d_bit_vector);

    CVERBOSE<<"last_d:"<<last_ukn_d_bit<<" max_i:"<<
    max_i<<" rsa_len:"<<rsa_len()<<std::endl;

    //bignum_ptr _d=std::make_shared<bignum_t>(d);
    //bignum_ptr _p=std::make_shared<bignum_t>(1);
    //bignum_ptr _q=std::make_shared<bignum_t>(1);
    //void* para=build_param_pqd(_p,_q,_d,1,1,0,1);
    //_spawnBranch(para,1);
}

template<>
bool BranchAndPrune_RSA_BranchTool<bignum_t>::check_d_complete(bignum_ptr& _d, size_t i){
    //we can use 
    bignum_t d=0;
    d=*_d;
    d|=d_from_bits(d_bit_vector,i+tk,rsa_len());
    //print("completed d:",d,"\n");
    return compute_PQ_from_D(d);
}

template<>
bool BranchAndPrune_RSA_BranchTool<bignum_t>::check_dp_dq_complete(bignum_ptr& _dp,bignum_ptr& _dq, size_t i){
    //we can use 
    bignum_t dp=0;bignum_t dq=0;
    dp=*_dp;
    dp|=d_from_bits(dp_bit_vector,i+tkp,rsa_len()/2);

    dq=*_dq;
    dq|=d_from_bits(dq_bit_vector,i+tkq,rsa_len()/2);
    return compute_PQ_from_DP_DQ(dp,dq);
}
