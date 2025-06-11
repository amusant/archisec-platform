
#include "result.h"

//class to store all the result silently (uses the task to ensure it is cache quiet)

void PpResult_init(PpResult_t* result){
    result->sum=0;
    result->prime_id=0xdeadbeaf;
    result->next=NULL;
    result->count=0;
}

//alloc as much as possible in alloc_size return the number of entry allocated
uint32_t PpResult_alloc(uint32_t* index,uint32_t index_count,size_t alloc_size,uint32_t max_count,PpTask_t* task,PpResult_t** first,PpResult_t** last){
    char* local_unaligned_start=(char*)malloc(alloc_size);
    *local_unaligned_start=0xf0;
    char* local_unaligned_end=local_unaligned_start+alloc_size;

    size_t set_size=task->llc->set_size;
    size_t pagesize=PpBsize_to_size(task->pagesize_bsize);
    size_t linesize=task->line_size;

    uint32_t alloc_count=0;
    size_t index_per_page=set_size/pagesize;

    char* index_base_ptr=(char*)((size_t)(local_unaligned_start+linesize-1)&~(linesize-1));

    PpResult_t* local_last=(last!=NULL)?*last:NULL;
    PpResult_t* it=NULL;
    while(index_base_ptr<local_unaligned_end){
        *index_base_ptr=0xf0;
        size_t index_offset=PpTask_index_comp_llc(task,index_base_ptr);
        //printf("index_base_ptr@%lx index=%lx\n",index_base_ptr,index_offset);
        for(int i=0;i<index_count;i++){
            if(index[i]>=index_offset && index[i]<index_offset+index_per_page){
                char* ptr=index_base_ptr+(index[i]-index_offset)*linesize;
                if(ptr>=local_unaligned_start && ptr<local_unaligned_end){
                    //ptr is accepted
                    *ptr=0xf;
                    if(PpTask_index_comp_llc(task,ptr)!=index[i]){
                        printf("error on index compute\n");
                        break;//unaligned stop
                    }
                    //printf("found a Ppresult@%lx[%lx]: index=%lx\n",(size_t)ptr,ppVirt_to_Phys(ptr),PpTask_index_comp(task,ptr));
                    alloc_count+=1;
                    if(first!=NULL && it==NULL)
                        *first=(PpResult_t*)(ptr);
                    it=(PpResult_t*)(ptr);
                    PpResult_init(it);
                    if(local_last!=NULL){
                        local_last->next=it;
                    }
                    local_last=it;
                    if(alloc_count>=max_count)
                        return alloc_count;
                }
            }
        }
        index_base_ptr+=pagesize;
    }
    //printf("found:%u\n",alloc_count);
    return alloc_count;
}
//don't alloc on index
uint32_t PpResult_alloc_neg(uint32_t* index,uint32_t index_count,size_t alloc_size,uint32_t max_count,PpTask_t* task,PpResult_t** first,PpResult_t** last){
    char* local_unaligned_start=(char*)malloc(alloc_size);
    *local_unaligned_start=0xf0;
    char* local_unaligned_end=local_unaligned_start+alloc_size;

    size_t set_size=task->llc->set_size;
    size_t pagesize=PpBsize_to_size(task->pagesize_bsize);
    size_t linesize=task->line_size;

    uint32_t alloc_count=0;
    size_t index_per_page=set_size/pagesize;

    char* index_base_ptr=(char*)((size_t)(local_unaligned_start+linesize-1)&~(linesize-1));

    PpResult_t* local_last=(last!=NULL)?*last:NULL;
    PpResult_t* it=NULL;
    while(index_base_ptr<local_unaligned_end){
        *index_base_ptr=0xf0;
        size_t index_offset=PpTask_index_comp_llc(task,index_base_ptr);
        //printf("index_base_ptr@%lx index=%lx\n",index_base_ptr,index_offset);
        for(size_t i=index_offset;i<index_offset+index_per_page;i++){
            for(int j=0;j<index_count;j++)
                if(index[j]==i)
                    goto next_index;
            //index not in the exclusion list
            char* ptr=index_base_ptr+(i-index_offset)*linesize;
                if(ptr>=local_unaligned_start && ptr<local_unaligned_end){
                    //ptr is accepted
                    //printf("found a Ppresult@%lx[%lx]: index=%lx\n",(size_t)ptr,ppVirt_to_Phys(ptr),PpTask_index_comp(task,ptr));
                    alloc_count+=1;
                    if(first!=NULL && it==NULL)
                        *first=(PpResult_t*)(ptr);
                    it=(PpResult_t*)(ptr);
                    PpResult_init(it);
                    if(local_last!=NULL){
                        local_last->next=it;
                    }
                    local_last=it;
                    if(alloc_count>=max_count)
                        return alloc_count;
                }
            next_index:;
        }
        index_base_ptr+=pagesize;
    }
    //printf("found:%i\n",alloc_count);
    return alloc_count;
}


//allocate a result table
PpResult_t* PpResult_table_init(size_t count,uint32_t* index,uint32_t index_count,PpBool_t exclusion_list,PpTask_t* task){
    
    PpResult_t* last=NULL,*head=NULL;
    size_t cache_period __attribute__ ((unused));
    cache_period=PpCacheDescr_getIndexPeriod(task->llc);
    size_t i=0;
    size_t alloc_size=2*1024*PpBsize_to_size(task->pagesize_bsize);
    if(exclusion_list){
        while(i<count){
        if(head==NULL){
             i+=PpResult_alloc_neg(index,index_count,alloc_size,count-i,task,&head,&last);
        }else{
             i+=PpResult_alloc_neg(index,index_count,alloc_size,count-i,task,NULL,&last);
        }
        
    }
    }else{
        while(i<count){
        if(head==NULL){
             i+=PpResult_alloc(index,index_count,alloc_size,count-i,task,&head,&last);
        }else{
             i+=PpResult_alloc(index,index_count,alloc_size,count-i,task,NULL,&last);
        }
        
    }
    }
    return head;
};

PpResult_t* PpResult_table_get(PpResult_t* head,size_t i){
    PpResult_t* it=head;
    for(size_t j=0;j<i;j++){
        if(it->next==NULL) return it;
        it=it->next;
    }
    return it;
}


size_t PpResult_to_string( PpResult_t* res,int j,char* buffer,size_t size){
    PpTime_t average =res->count>0?res->sum/res->count:0;
    size_t out_len=snprintf(buffer,size,"[%i]%lx:[%li,%li]>m=%li,av=%li;\n",j,
        res->prime_id,
        res->start,res->end,
        res->max,average
    );
    return out_len;
 }


PpResult_t* PpResult_extract(PpResult_t* curr,PpPrime_t* vicC,PpTime_t abnormal){
    PpResult_prepare(curr,vicC->id);
    curr->start=vicC->startT;
    PPPRIME_FORWARD(vicC,vicC,it,last){
        PpResult_victim_account(curr,it,abnormal,0);
    }
    curr->end=vicC->prev->endT;
    return curr->next;
 };//return next



void PpResult_dbg(PpResult_t* res,PpCacheDescr_t* cache){
    printf("PpResult_t@%lx:\n",(size_t)res);
    PpResult_t* it=res; int i=0;
    while(it!=NULL){
        printf(">it[%i]@%lx,p=0x%lx:\n",i,(size_t)it,ppVirt_to_Phys(it));
        printf("\t-prime_id=0x%lx\n",it->prime_id);
        printf("\t-start=0x%lx\n",it->start);
        printf("\t-end=0x%lx\n",it->end);
        printf("\t-max=0x%lx\n",it->max);
        printf("\t-next=0x%lx\n",(size_t)it->next);
        printf("\t-sum=0x%lx\n",it->sum);
        printf("\t-count=%u\n",it->count);
        if(cache!=NULL)
            printf("\t-index=0x%lx\n",PpCacheDescr_index_va(cache,((PpVirtAddr_t)it)));
        i++;it=it->next;
    }
}