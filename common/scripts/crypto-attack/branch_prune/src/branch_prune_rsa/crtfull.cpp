#include "branch_prune_rsa/crtfull.hh"

using bignum_t=mpz_class;

template<>
bignum_t BranchAndPrune_RSA_CRTFull<bignum_t>::_score(){
    bignum_t _score=(bignum_t(1)<<(max_i-1));
    for(auto p:my_thread_stores()){
        bignum_t* sub_score=(bignum_t*)p->score_ptr;
        if(sub_score)
            _score-=*sub_score;
    }
    return _score;
}

template<>
std::string BranchAndPrune_RSA_CRTFull<bignum_t>::score(){
    std::stringstream sout;
    bignum_t s=_score();
    sout<<double_(s);
    return sout.str();
}

template<>
void BranchAndPrune_RSA_CRTFull<bignum_t>::update_score(size_t i){
    bignum_t* ptr=(bignum_t*)this_thread_store().score_ptr;
    if(!ptr){
        ptr=new bignum_t(0);
        this_thread_store().score_ptr=(void*)ptr;
    }
    *ptr+=(bignum_t(1)<<(max_i-i));
}

template<>
BranchAndPrune_RSA_CRTFull<bignum_t>::BranchAndPrune_RSA_CRTFull(bignum_ptr E, bignum_ptr N,
    bignum_t k,bignum_t kp,bignum_t kq,
    std::vector<char> pbits,std::vector<char> qbits,
    std::vector<char> dbits,
     std::vector<char> dp_bits,std::vector<char> dq_bits,
     size_t nbits)
    : BranchAndPrune_RSA_BranchTool<bignum_t>(E,N,k,kp,kq,pbits,qbits,dbits,dp_bits,dq_bits,nbits){
     
        bignum_t dp=d_from_bits(dp_bit_vector,0,tkp+1);
        bignum_t dq=d_from_bits(dq_bit_vector,0,tkq+1);
        bignum_t d=d_from_bits(d_bit_vector,0,tk+1);

        bignum_ptr _dp=std::make_shared<bignum_t>(dp);
        bignum_ptr _dq=std::make_shared<bignum_t>(dq);
        bignum_ptr _d=std::make_shared<bignum_t>(d);
        bignum_ptr _p=std::make_shared<bignum_t>(1);
        bignum_ptr _q=std::make_shared<bignum_t>(1);

        //p ,q ,d ,dp ,dq are all odd number
        void* para=build_param_pqddpdq(_p,_q,_d,_dp,_dq,0,0,0,0,0,1);
        spawnSlowBranch(para,1);
    }

template<>
bool BranchAndPrune_RSA_CRTFull<bignum_t>::forward_pqddpdq(bignum_ptr& _p,bignum_ptr& _q, bignum_ptr& _d,
        bignum_ptr& _dp, bignum_ptr& _dq,
       char pbit, char qbit, char dbit, char dpbit,char dqbit,
        size_t i){

       //checking zk cond before extending
       if(!zk_cond_extension(*_dp,*_dq,dpbit,dqbit,i)){
           update_score(i+1);
           return false;
       }
       //print(branch_name(*_p,*_q,*_dp,*_dq,i),"->(",
       //(int)pbit,(int)qbit,(int)dpbit,(int)dqbit,")\n");

       spawnBranch(build_param_pqddpdq(_p,_q,_d,
       _dp,_dq,
       pbit,qbit,dbit,dpbit,dqbit,i+1),i+1);
       return false;
}

template<>
bool BranchAndPrune_RSA_CRTFull<bignum_t>::branch_pqddpdq(bignum_ptr& p,bignum_ptr& q,
bignum_ptr& d,bignum_ptr& dp,bignum_ptr& dq,
size_t i){
    bignum_t d_i=mask_(*d,i);
    bignum_t dp_i=mask_(*dp,i+1);
    bignum_t dq_i=mask_(*dq,i+1);
        
    char c_pq=pq_cond(*p,*q,i);
    char c_pqd=pqd_cond(*p,*q,*d,i);
    char c_pdp=pdp_cond(*p,*dp,i);
    char c_qdq=qdq_cond(*q,*dq,i);
    char nc_pqd=(~c_pqd)&1;//!c_pqd
    char nc_pdp=(~c_pdp)&1;//!c_pdp
    char nc_qdq=(~c_qdq)&1;//!c_qdq
    
    enum BIT_E pbit=p_bit(i);
    enum BIT_E qbit=q_bit(i);
    enum BIT_E dpbit=dp_bit(i+tkp);
    enum BIT_E dqbit=dq_bit(i+tkq);
    enum BIT_E dbit=d_bit(i+tk);

    //printing branch infos
    //print(branch_name(*p,*q,*dp,*dq,i),":"
    //,(int)c_pq,",",(int)c_pdp,",",(int)c_qdq,"|(",(char)dpbit,",",(char)dqbit,")\n");
    //c_pq=p[i] xor q[i]
    //c_pqd=p[i] xor q[i] xor d[i+tk]
    //c_pdp=p[i] xor dp[i+tkp]
    //c_qdq=q[i] xor dq[i+tkq]
    switch (c_pq)
        {
        case 0:
            //p,q {0,0} or {1,1}
            //dp,dq {c_pdp,c_qdq} or {!c_pdp,!c_qdq}
            //c_pq=0 -> d=c_pqd
            if(!cond_bit_match(dbit,c_pqd)){
                update_score(i);
                return false;//d condition not matched
            }
            if(cond_bit_match(dpbit,c_pdp) && cond_bit_match(dqbit,c_qdq)&& 
            cond_bit_match(pbit,0) && cond_bit_match(qbit,0)
            ){
                //{0,0}
                forward_pqddpdq(p,q,d,dp,dq,0,0,c_pqd,c_pdp,c_qdq,i);
            }else{
                update_score(i+1);
            }
            if (cond_bit_match(dpbit,nc_pdp) && cond_bit_match(dqbit,(nc_qdq))&&
                cond_bit_match(pbit,1) && cond_bit_match(qbit,1)
            ){
                //{1,1}
                 forward_pqddpdq(p,q,d,dp,dq,1,1,c_pqd,nc_pdp,nc_qdq,i);
            }else{
                update_score(i+1);
            }
            
            break;
        case 1:
            //p,q {0,1} or {1,0}
            //dp,dq {c_pdp,!c_qdq} {!c_pdp,c_qdq} 
            //c_pq=1 -> d=!c_pqd
            if(!cond_bit_match(dbit,nc_pqd)){
                update_score(i);
                return false;//d condition not matched
            }
                
            if(cond_bit_match(dpbit,c_pdp) && cond_bit_match(dqbit,nc_qdq)&&
                cond_bit_match(pbit,0) && cond_bit_match(qbit,1)
            ){
                //{0,1}
                forward_pqddpdq(p,q,d,dp,dq,0,1,nc_pqd,c_pdp,nc_qdq,i);
            }else{
                update_score(i+1);
            }
            if (cond_bit_match(dpbit,nc_pdp) && cond_bit_match(dqbit,c_qdq)&&
            cond_bit_match(pbit,1) && cond_bit_match(qbit,0)
            ){
                //{1,0}
                 forward_pqddpdq(p,q,d,dp,dq,1,0,nc_pqd,nc_pdp,c_qdq,i);
            }else{
                update_score(i+1);
            }
            break;
        default:
            throw std::runtime_error("bit error in branch_pqdpdq");
            break;
        }


    //bool r=true;
    //print("processing branch ",branch_name(*p,*q,*d,i),":"
    //,(int)c_pq,",",(int)c_pqd,":",dbit,"\n");
    
    //retiring branch
    //print(branch_name(*p,*q,*dp,*dq,i),"->()\n");
    //branch pruned
    return false;
}

template<>
bool BranchAndPrune_RSA_CRTFull<bignum_t>::branch_compute(queue_data_ptr arg){
    bignum_ptr p,q,d,dp,dq; size_t i;

    //alllocate potentially new pointers
    restore_param_pqddpdq(arg,p,q,d,dp,dq,i);

    if(i>=max_i){
        update_score(i);
        return factor_check(*p,*q);
    }
    if(i+tk>last_ukn_d_bit){
        update_score(i);
        return check_d_complete(d,i);
    }
    if(i+tkp>last_ukn_dp_bit
    && i+tkq>last_ukn_dq_bit){
        update_score(i);
        return check_dp_dq_complete(dp,dq,i);
    }
    
    return branch_pqddpdq(p,q,d,dp,dq,i);
}

template<>
std::optional<std::pair<bignum_t,bignum_t>>
BranchAndPrune_RSA_CRTFull<bignum_t>::solve(bignum_t E, bignum_t N,size_t size,
    std::vector<char>& dbits,std::vector<char>& dp_bits,std::vector<char>& dq_bits,
    size_t th_count){
        using BranchAndPrune_RSA_workload=BranchAndPrune_RSA_CRTFull<bignum_t>;
        bignum_ptr _E;*_E=E;
        bignum_ptr _N;*_N=N;
        std::vector pbits=std::vector<char>(size/2,'X');
        std::vector qbits=std::vector<char>(size/2,'X');
        //finding k
        std::vector<bignum_t> ordered_klist=RSA_solver_helper<bignum_t>::find_k(E,N,dbits);
        bignum_t kp,kq;
        //for(auto k:k_hints){
        //    auto it=std::find(ordered_klist.begin(),ordered_klist.end(),bignum_t(k));
        //    CVERBOSE<<"K_HINT already in list at "<<it-ordered_klist.begin()<<std::endl;
        //    ordered_klist.insert(ordered_klist.begin(),bignum_t(k));
        //}
        WorkloadManager manager=WorkloadManager(WorkloadManager::ANY_HAS_FOUND);
        for(size_t i=0;i<ordered_klist.size();i++){
            bignum_t k=ordered_klist[i];
            CVERBOSE<<"trying with k="<<k<<"("<<std::setprecision(4)<<(i*100.0f)/ordered_klist.size()<<"%:"<<i<<"/"<<ordered_klist.size()<<")"<<std::endl;
            RSA_solver_helper<bignum_t>::compute_kp_kq(E,N,k,kp,kq);
            BranchAndPrune_RSA_workload* rsa_crt=
                new BranchAndPrune_RSA_workload(_E,_N,k,kp,kq,pbits,qbits,dbits,dp_bits,dq_bits,size);
            manager.add_workload(rsa_crt);
            //inverting kp and kq
            BranchAndPrune_RSA_workload* rsa_crt2=
                new BranchAndPrune_RSA_workload(_E,_N,k,kq,kp,pbits,qbits,dbits,dp_bits,dq_bits,size);
            manager.add_workload(rsa_crt2);
        }
        manager.run(th_count);
        if(!manager.any_has_found()){
            CVERBOSE<<"not found"<<std::endl;
            return {};
        }
        auto list=manager.list_workloads(true);
        BranchAndPrune_RSA_workload* found_w=dynamic_cast<BranchAndPrune_RSA_workload*>
        (*(list.begin()));
        bignum_t P=found_w->P;
        bignum_t Q=found_w->Q;
        CVERBOSE<<"result found:"<<P<<","<<Q<<std::endl;
        manager.retire_workloads();
        return {std::pair(P,Q)};

}