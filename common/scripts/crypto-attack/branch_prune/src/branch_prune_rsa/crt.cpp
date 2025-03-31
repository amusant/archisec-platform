#include "branch_prune_rsa/crt.hh"
using bignum_t=mpz_class;



template<>
bignum_t BranchAndPrune_RSA_CRT<bignum_t>::_score() {
    bignum_t _score=(bignum_t(1)<<(max_i-1));
    for(auto p:my_thread_stores()){
        bignum_t* sub_score=(bignum_t*)p->score_ptr;
        if(sub_score)
            _score-=*sub_score;
    }
    return _score;
}

template<>
 std::string BranchAndPrune_RSA_CRT<bignum_t>::score(){
    std::stringstream sout;
    bignum_t s=_score();
    sout<<double_(s);
    return sout.str();
}

template<>
void BranchAndPrune_RSA_CRT<bignum_t>::update_score(size_t i){
    //bignum_t* ptr=(bignum_t*)this_thread_store().score_ptr;
    //if(!ptr){
    //    ptr=new bignum_t(0);
    //    this_thread_store().score_ptr=(void*)ptr;
    //}
    //*ptr+=(bignum_t(1)<<(max_i-i));
}

template<>
BranchAndPrune_RSA_CRT<bignum_t>::BranchAndPrune_RSA_CRT(bignum_ptr E, bignum_ptr N,
    bignum_t k,bignum_t kp,bignum_t kq, std::vector<char> dbits,
     std::vector<char> dp_bits,std::vector<char> dq_bits,
     size_t nbits)
    : BranchAndPrune_RSA_BranchTool<bignum_t>(E,N,k,kp,kq,
        dbits,dp_bits,dq_bits,nbits){
      
        bignum_t dp=d_from_bits(dp_bit_vector,0,tkp+1);
        bignum_t dq=d_from_bits(dq_bit_vector,0,tkq+1);

        bignum_ptr _dp=std::make_shared<bignum_t>(dp);
        bignum_ptr _dq=std::make_shared<bignum_t>(dq);
        bignum_ptr _p=std::make_shared<bignum_t>(1);
        bignum_ptr _q=std::make_shared<bignum_t>(1);

        //p ,q ,d ,dp ,dq are all odd number
        void* para=build_param_pqdpdq(_p,_q,_dp,_dq,0,0,0,0,1);
        spawnSlowBranch(para,1);
}

template<>
bool BranchAndPrune_RSA_CRT<bignum_t>::forward_pqdpdq(bignum_ptr& _p,bignum_ptr& _q, 
    bignum_ptr& _dp, bignum_ptr& _dq,
   char pbit, char qbit, char dpbit,char dqbit,
    size_t i){

   //checking zk cond before extending
   if(!zk_cond_extension(*_dp,*_dq,dpbit,dqbit,i)){
       update_score(i+1);
           return false;
   }
   //print(branch_name(*_p,*_q,*_dp,*_dq,i),"->(",
   //(int)pbit,(int)qbit,(int)dpbit,(int)dqbit,")\n");

   spawnBranch(build_param_pqdpdq(_p,_q,
   _dp,_dq,
   pbit,qbit,dpbit,dqbit,i+1),i+1);
   return false;
}

template<>
bool BranchAndPrune_RSA_CRT<bignum_t>::branch_pqdpdq(bignum_ptr& p,bignum_ptr& q,
    bignum_ptr& dp,bignum_ptr& dq,
    size_t i){
    bignum_t dp_i=mask_(*dp,i+1);
    bignum_t dq_i=mask_(*dq,i+1);

    char c_pq=pq_cond(*p,*q,i);
    char c_pdp=pdp_cond(*p,dp_i,i);
    char c_qdq=qdq_cond(*q,dq_i,i);
    char nc_pdp=(~c_pdp)&1;//!c_pdp
    char nc_qdq=(~c_qdq)&1;//!c_qdq

    enum BIT_E dpbit=dp_bit(i+tkp);
    enum BIT_E dqbit=dq_bit(i+tkq);

    //printing branch infos
    //print(branch_name(*p,*q,*dp,*dq,i),":"
    //,(int)c_pq,",",(int)c_pdp,",",(int)c_qdq,"|(",(char)dpbit,",",(char)dqbit,")\n");

    //c_pq=p[i] xor q[i]
    //c_pdp=p[i] xor dp[i+tkp]
    //c_qdq=q[i] xor dq[i+tkq]
    switch (c_pq)
        {
        case 0:
            //p,q {0,0} or {1,1}
            //dp,dq {c_pdp,c_qdq} or {!c_pdp,!c_qdq}
            if(cond_bit_match(dpbit,c_pdp) && cond_bit_match(dqbit,c_qdq)){
                //{0,0}
                forward_pqdpdq(p,q,dp,dq,0,0,c_pdp,c_qdq,i);
            }else{
                update_score(i+1);
            }
            if (cond_bit_match(dpbit,nc_pdp) && cond_bit_match(dqbit,(nc_qdq)))
            {
                //{1,1}
                 forward_pqdpdq(p,q,dp,dq,1,1,nc_pdp,nc_qdq,i);
            }else{
                update_score(i+1);
            }

            break;
        case 1:
            //p,q {0,1} or {1,0}
            //dp,dq {c_pdp,!c_qdq} {!c_pdp,c_qdq} 
            if(cond_bit_match(dpbit,c_pdp) && cond_bit_match(dqbit,nc_qdq)){
                //{0,1}
                forward_pqdpdq(p,q,dp,dq,0,1,c_pdp,nc_qdq,i);
            }else{
                update_score(i+1);
            }
            if (cond_bit_match(dpbit,nc_pdp) && cond_bit_match(dqbit,c_qdq))
            {
                //{1,0}
                 forward_pqdpdq(p,q,dp,dq,1,0,nc_pdp,c_qdq,i);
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
bool BranchAndPrune_RSA_CRT<bignum_t>::branch_compute (queue_data_ptr arg){
    bignum_ptr p,q,dp,dq; size_t i;
    
    restore_param_pqdpdq(arg,p,q,dp,dq,i);
    if(i>=max_i){
        update_score(i);
        return factor_check(*p,*q);
    }
    if(i+tkp>last_ukn_dp_bit
    && i+tkq>last_ukn_dq_bit){
        update_score(i);
        return check_dp_dq_complete(dp,dq,i);
    }
    
    return branch_pqdpdq(p,q,dp,dq,i);
}

template<>
std::optional<std::pair<bignum_t,bignum_t>>
BranchAndPrune_RSA_CRT<bignum_t>::solve(bignum_t E, bignum_t N,size_t size,
   std::vector<char> dbits,std::vector<char> dp_bits,std::vector<char> dq_bits,
   size_t th_count,std::vector<size_t>k_hints){

        bignum_ptr _E=std::make_shared<bignum_t>(E);
        bignum_ptr _N=std::make_shared<bignum_t>(N);
        //finding k
        std::vector<bignum_t> ordered_klist=RSA_solver_helper<bignum_t>::find_k(E,N,dbits);
        bignum_t kp,kq;
        for(auto k:k_hints){
            auto it=std::find(ordered_klist.begin(),ordered_klist.end(),bignum_t(k));
            CVERBOSE<<"K_HINT already in list at "<<it-ordered_klist.begin()<<std::endl;
            ordered_klist.insert(ordered_klist.begin(),bignum_t(k));
        }
        WorkloadManager manager=WorkloadManager(WorkloadManager::ANY_HAS_FOUND);
        for(size_t i=0;i<ordered_klist.size();i++){
            bignum_t k=ordered_klist[i];
            CVERBOSE<<"trying with k="<<k<<"("<<std::setprecision(4)<<(i*100.0f)/ordered_klist.size()<<"%:"<<i<<"/"<<ordered_klist.size()<<")"<<std::endl;
            RSA_solver_helper<bignum_t>::compute_kp_kq(E,N,k,kp,kq);
            BranchAndPrune_RSA_CRT<bignum_t>* rsa_crt=
                new BranchAndPrune_RSA_CRT<bignum_t>(_E,_N,k,kp,kq,dbits,dp_bits,dq_bits,size);
            manager.add_workload(rsa_crt);
            //inverting kp and kq
            BranchAndPrune_RSA_CRT<bignum_t>* rsa_crt2=
                new BranchAndPrune_RSA_CRT<bignum_t>(_E,_N,k,kq,kp,dbits,dp_bits,dq_bits,size);
            manager.add_workload(rsa_crt2);
        }
        manager.run(th_count);
        if(!manager.any_has_found()){
            CVERBOSE<<"not found"<<std::endl;
            return {};
        }
        auto list=manager.list_workloads(true);
        BranchAndPrune_RSA_CRT<bignum_t>* found_w=dynamic_cast<BranchAndPrune_RSA_CRT<bignum_t>*>
        (*(list.begin()));
        bignum_t P=found_w->P;
        bignum_t Q=found_w->Q;
        CVERBOSE<<"result found:"<<P<<","<<Q<<std::endl;
        manager.retire_workloads();
        return {std::pair(P,Q)};

   }