#include "branch_prune_rsa/bnp_rsa_base.hh"

using bignum_t=mpz_class;
template<>
void BranchAndPrune_RSA_Base<bignum_t>::update_score(size_t i){
    bignum_t* ptr=(bignum_t*)this_thread_store().score_ptr;
        if(!ptr){
            ptr=new bignum_t(0);
            this_thread_store().score_ptr=(void*)ptr;
        }
        *ptr+=(bignum_t(1)<<(max_i-1-i));
        //we should use thread local data;
        //score_mutex.lock();
        //internal_score-=(bignum_t(1)<<(512-i));
        //score_mutex.unlock();
}
template<>
bignum_t BranchAndPrune_RSA_Base<bignum_t>::_score(){
    bignum_t _score=(bignum_t(1)<<(max_i-2));
    for(auto p:my_thread_stores()){
        bignum_t* sub_score=(bignum_t*)p->score_ptr;
        if(sub_score)
            _score-=*sub_score;
    }
    return _score;
}
template<>
double BranchAndPrune_RSA_Base<bignum_t>::score_eta_s(double s){
    bignum_t _curr_score=_score();
    bignum_t evo=last_score-_curr_score;
    if(evo<=0)return 0.;
    //finish when score is zero
    evo=((_curr_score)/evo);
    return double_(evo)*s;
}
template<>
std::string BranchAndPrune_RSA_Base<bignum_t>::score(){
    std::stringstream sout;
    bignum_t s=_score();
    sout<<double_(s);
    return sout.str();
}
template<>
std::string BranchAndPrune_RSA_Base<bignum_t>::score_delta(void){
    bignum_t _curr_score=_score();
    bignum_t evo=last_score-_curr_score;
    last_score=_curr_score;
    std::stringstream sstream;
    sstream<<double_(evo);
    //evo=((bignum_t(1)<<max_i)/evo);
    return sstream.str();  
}
template<>
void* BranchAndPrune_RSA_Base<bignum_t>::build_param_pqd(bignum_ptr& p,bignum_ptr& q, bignum_ptr& d,
    char pbit, char qbit, char dbit,size_t i){
        params* para_ptr=new params;
        para_ptr->p=p;para_ptr->q=q;
        para_ptr->d=d;para_ptr->i=i;
        para_ptr->pbit=pbit;
        para_ptr->qbit=qbit;
        para_ptr->dbit=dbit;
        return (void*) para_ptr;
}
template<>
void* BranchAndPrune_RSA_Base<bignum_t>::build_param_pqdpdq(bignum_ptr& p,bignum_ptr& q, 
    bignum_ptr& dp, bignum_ptr& dq,
    char pbit, char qbit, char dpbit,char dqbit,size_t i){
        params* para_ptr=new params;
        para_ptr->p=p;para_ptr->q=q;
        para_ptr->dp=dp;
        para_ptr->dq=dq;
        para_ptr->i=i;
        para_ptr->pbit=pbit;
        para_ptr->qbit=qbit;
        para_ptr->dpbit=dpbit;
        para_ptr->dqbit=dqbit;
        return (void*) para_ptr;
}
template<>
void* BranchAndPrune_RSA_Base<bignum_t>::build_param_pqddpdq(bignum_ptr& p,bignum_ptr& q, 
    bignum_ptr& d,bignum_ptr& dp, bignum_ptr& dq,
    char pbit, char qbit, 
    char dbit,char dpbit,char dqbit,size_t i){
        params* para_ptr=new params;
        para_ptr->p=p;para_ptr->q=q;
        para_ptr->dp=dp;
        para_ptr->dq=dq;
        para_ptr->d=d;
        para_ptr->i=i;
        para_ptr->pbit=pbit;
        para_ptr->qbit=qbit;
        para_ptr->dbit=dbit;
        para_ptr->dpbit=dpbit;
        para_ptr->dqbit=dqbit;
        return (void*) para_ptr;
}
template<>
void BranchAndPrune_RSA_Base<bignum_t>::restore_param_pqd(void* param,bignum_ptr& p,bignum_ptr& q, bignum_ptr& d,size_t& i){
    params* para=(params*)param;
    i=para->i;
    p=para->p;q=para->q;d=para->d;
    if(i>1)
        extend_pqd(p,q,d,para->pbit,para->qbit,para->dbit,i-1);
    //consume params
    delete para;
}
template<>
void BranchAndPrune_RSA_Base<bignum_t>::restore_param_pqdpdq(void* param,bignum_ptr& p,bignum_ptr& q,
    bignum_ptr& dp, bignum_ptr& dq ,size_t& i){
    params* para=(params*)param;
    i=para->i;
    p=para->p;q=para->q;
    dp=para->dp;dq=para->dq;
    if(i>1)
        extend_pqdpdq(p,q,dp,dq,para->pbit,para->qbit,para->dpbit,para->dqbit,i-1);
    //consume params
    delete para;
}
template<>
void BranchAndPrune_RSA_Base<bignum_t>::restore_param_pqddpdq(void* param,bignum_ptr& p,bignum_ptr& q,
    bignum_ptr& d,bignum_ptr& dp, bignum_ptr& dq ,size_t& i){
    params* para=(params*)param;
    i=para->i;
    p=para->p;q=para->q;
    d=para->d;
    dp=para->dp;dq=para->dq;
    if(i>1)
        extend_pqddpdq(p,q,d,dp,dq,para->pbit,para->qbit,para->dbit,para->dpbit,para->dqbit,i-1);
    //consume params
    delete para;
}