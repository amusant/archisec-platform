#include "branch_prune_rsa/nocrt.hh"

using bignum_t=mpz_class;

template<>
BranchAndPrune_RSA_NOCRT<bignum_t>::BranchAndPrune_RSA_NOCRT(bignum_ptr E, bignum_ptr N,bignum_t k, std::vector<char> dbits)
: BranchAndPrune_RSA_BranchTool<bignum_t>(E,N,k,dbits){

    bignum_t d=d_from_bits(d_bit_vector,0,tk+1);

    bignum_ptr _d=std::make_shared<bignum_t>(d);
    bignum_ptr _p=std::make_shared<bignum_t>(1);
    bignum_ptr _q=std::make_shared<bignum_t>(1);
    void* para=build_param_pqd(_p,_q,_d,1,1,0,1);
    spawnSlowBranch(para,1);
}

template<>
bool BranchAndPrune_RSA_NOCRT<bignum_t>::forward_pqd(bignum_ptr& _p,bignum_ptr& _q, bignum_ptr& _d,
    char pbit, char qbit, char dbit, size_t i){
    //print(branch_name(*_p,*_q,*_d,i),"->\n");
    spawnBranch(build_param_pqd(_p,_q,_d,pbit,qbit,dbit,i+1),i+1);
    return false;
}


template<>
bool BranchAndPrune_RSA_NOCRT<bignum_t>::branch_pqd(bignum_ptr& p,bignum_ptr& q, bignum_ptr& d,size_t i){
    bignum_t d_i=mask_(*d,i);
    char c_pq=pq_cond(*p,*q,i);
    char c_pqd=pqd_cond(*p,*q,d_i,i);
    enum BIT_E  dbit=d_bit(i+tk);
    enum BIT_E c_pqd_bit=(c_pqd==1)?ONE:ZERO;
    char ndbit=(~c_pqd)&1;//!dbit
    //bool r=true;
    //print(branch_name(*p,*q,*dp,*dq,i),":"
    //,(int)c_pq,",",(int)c_pqd,":",dbit,"\n");

    if(i==0){
        if(c_pq==0){
            if(cond_bit_match_e(dbit,c_pqd_bit)){
                forward_pqd(p,q,d,1,1,c_pqd,i);
                update_score(i+1);//pruning one branch
                return false;//branching
            }
        }
    }else{
        switch (c_pq)
        {
        case 0:
            //{0,0} or {1,1}
            if(cond_bit_match_e(dbit,c_pqd_bit)){
                forward_pqd(p,q,d,0,0,c_pqd,i);//update_score(i+1);
                forward_pqd(p,q,d,1,1,c_pqd,i);//update_score(i+1);
                return false;//branching
            }
            break;
        case 1:
            //{0,1} or {1,0}
            if(cond_bit_differ_e(dbit,c_pqd_bit)){
                forward_pqd(p,q,d,0,1,ndbit,i);//update_score(i+1);
                
                forward_pqd(p,q,d,1,0,ndbit,i);//update_score(i+1);
                return false;//branching
            }
            break;
        default:
            throw std::runtime_error("bit error in branch_pqd");
            break;
        }
    }
    //print(branch_name(*p,*q,*d,i),"->()\n");
    update_score(i);
    //branch pruned
    return false;
}

template<>
bool BranchAndPrune_RSA_NOCRT<bignum_t>::branch_compute(queue_data_ptr args){
    bignum_ptr p,q,d;
    size_t i;
    //alllocate potentially new pointers
    restore_param_pqd(args,p,q,d,i);

    if(i>max_i-2){
        update_score(i);
        return factor_check(*p,*q);
    }
    if(i+tk>last_ukn_d_bit){
        update_score(i);
        return check_d_complete(d,i);
    }
    return branch_pqd(p,q,d,i);
}

template<>
std::optional<std::pair<bignum_t,bignum_t>>
BranchAndPrune_RSA_NOCRT<bignum_t>::solve(bignum_t E, bignum_t N,std::vector<char> dbits,size_t th_count){

    using BranchAndPrune_RSA_workload=BranchAndPrune_RSA_NOCRT<bignum_t>;
    bignum_ptr _E;*_E=E;
    bignum_ptr _N;*_N=N;
    //finding k
    std::vector<bignum_t> ordered_klist=RSA_solver_helper<bignum_t>::find_k(E,N,dbits);
    //bignum_t kp,kq;
    //for(auto k:k_hints){
    //    auto it=std::find(ordered_klist.begin(),ordered_klist.end(),bignum_t(k));
    //    CVERBOSE<<"K_HINT already in list at "<<it-ordered_klist.begin()<<std::endl;
    //    ordered_klist.insert(ordered_klist.begin(),bignum_t(k));
    //}
    WorkloadManager manager=WorkloadManager(WorkloadManager::ANY_HAS_FOUND);

    for(size_t i=0;i<ordered_klist.size();i++){
        bignum_t k=ordered_klist[i];
        CVERBOSE<<"trying with k="<<k<<"("<<std::setprecision(4)<<(i*100.0f)/ordered_klist.size()<<"%:"<<i<<"/"<<ordered_klist.size()<<")"<<std::endl;
        BranchAndPrune_RSA_workload* rsa_crt=
            new BranchAndPrune_RSA_workload(_E,_N,k,dbits);
        manager.add_workload(rsa_crt);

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