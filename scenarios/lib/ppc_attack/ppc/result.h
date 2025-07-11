
#include "define.h"
#include "prime.h"
#include "task.h"
#ifndef PP_RESULT_H
#define PP_RESULT_H

//class to store all the result silently (uses the task to ensure it is cache quiet)
typedef struct PpResult_S PpResult_t;

struct PpResult_S{
    PpResult_t* next;//8
    uint64_t prime_id;//8
    PpTime_t start;//8
    PpTime_t end;//8
    PpTime_t max;//8
    PpTime_t sum;//8
    uint32_t count;//4
    uint32_t entry_n;//4
};
//init a single result entry (deadbeaf as victim addr)
void PpResult_init(PpResult_t* result);



//allocate a result table
PpResult_t* PpResult_table_init(size_t count,uint32_t* index,uint32_t index_count,PpBool_t exclusion_list,PpTask_t* task);

PpResult_t* PpResult_table_get(PpResult_t* head,size_t i);

PpResult_t* PpResult_extract(PpResult_t* curr,PpPrime_t* vicC,PpTime_t abnormal);

size_t PpResult_to_string( PpResult_t* res,int j,char* buffer,size_t size);

void PpResult_dbg(PpResult_t* res,PpCacheDescr_t* cache);


//Inline tool
PP_INLINE void PpResult_victim_account(PpResult_t* res,PpPrime_t* vicC,PpTime_t abnormal,uint32_t entry_n){
    register size_t delta=vicC->endT-vicC->startT;
        if(delta<abnormal){
            res->sum+=delta;
            if(res->count==entry_n){
                res->entry_n=delta;
            }
            res->count+=1;
            if(res->max<delta){
                res->max=delta;
            }
    }
}

PP_INLINE void PpResult_prepare(PpResult_t* res,uint64_t prime_id){
    res->count=0;res->sum=0;res->max=0;
    res->prime_id=prime_id;
}


    
PP_INLINE PpPrime_t* PpResult_probe_and_extract(PpResult_t* curr,PpPrime_t* vicC,PpTime_t abnormal,uint32_t entry_n){
    register PpBool_t reverse __attribute__ ((unused))=PP_FALSE;
    register PpBool_t backward=PP_FALSE;
    register PpPrime_t* it=vicC;
    //accesing head to allow getting prop
    time_access(&it->startT,&it->startT,&it->endT);
    //it is now in cache
    if(PpPrime_is_head(it))
                reverse=PpPrime_get_prop(it,PPPRIME_REVERSE_DIR);
    else{
        backward=PP_TRUE;//implicit backward
    }
    PpResult_prepare(curr,it->id);
    PpResult_victim_account(curr,it,abnormal,entry_n);//account for the first
    curr->start=it->startT;//startT
    if(backward){
        do{//backward
            it=it->prev;//it is already in cache
            //it is no longer in cache
            time_access(&it->startT,&it->startT,&it->endT);
            PpResult_victim_account(curr,it,abnormal,entry_n);
        }while(it!=it->head);//it is in cache
        curr->end=it->next->endT;//last measure
        if(PpPrime_is_head(it))//last victim is the head
                reverse=PpPrime_get_prop(it,PPPRIME_REVERSE_DIR);
    }else{   
        do{//forward
            it=it->next;//it is in in cache
            //it is no longer in cache
            time_access(&it->startT,&it->startT,&it->endT);
            PpResult_victim_account(curr,it,abnormal,entry_n);
        }while(it->next!=it->head);//it is in cache
        curr->end=it->prev->endT;//last measure
    }
    //implicit backward
    return it;

}
#endif //PP_RESULT_H
