
#include "task.h"
#include "cache.h"
#include <stdio.h>
#include <stdlib.h>


PpTask_t* PpTask_create(PpCacheDescr_t* caches){
    PpTask_t* new_task=(PpTask_t*)malloc(sizeof(PpTask_t));
    new_task->pagesize_bsize=12;
    new_task->caches=caches;
    new_task->min_set_size=-1;
    new_task->max_set_size=0;
    new_task->all_set_mask=0;
    new_task->total_size=0;
    new_task->cumulated_assoc=0;
    new_task->llc=caches;
    new_task->line_size=caches->line_size;
    new_task->line_bits=caches->line_bits;

    //
    new_task->alloc_table=NULL;
    new_task->alloc_start=NULL;
    new_task->alloc_size=0;

    PPCACHEDESCR_FOR(new_task->caches,it){
        new_task->total_size+=it->size;
        new_task->all_set_mask|=PpCacheDescr_getSetMask(it);
        new_task->cumulated_assoc+=it->assoc;
        if(new_task->min_set_size>it->set_size)
            new_task->min_set_size=it->set_size;
        if(new_task->max_set_size<it->set_size)
            new_task->max_set_size=it->set_size;
        if(new_task->llc->level<it->level){
            new_task->llc=it;
        }
    }
    return new_task;
};

size_t PpTask_index_comp(PpTask_t* task,void* va){
    return PpCacheDescr_index_va(task->llc,va);
}

PpBool_t PpTask_test_continuity(PpTask_t* task,char* start, char* end){
    char* addr=start;
    *addr=0xf0;
    size_t incr=PpBsize_to_size(task->pagesize_bsize);
    printf("testing continuity:%lx@%lx\n",(size_t)addr,ppVirt_to_Phys(addr));
    printf("incr:%lx to %lx\n",incr,(size_t) end);
    while(end>addr+incr){
        *(addr+incr)=0xf0;
        /*printf("cont@%lx;pa=%lx,pa+incr=%lx,pa(va+incr)=%lx\n",
            (size_t)addr,
            ppVirt_to_Phys(addr),
            ppVirt_to_Phys(addr)+incr,
            ppVirt_to_Phys(addr+incr)
        );*/
        if(ppVirt_to_Phys(addr)+incr!=ppVirt_to_Phys(addr+incr)){ 
            printf("cont_failed@%lx;pa=%lx,pa+incr=%lx,pa(va+incr)=%lx\n",
            (size_t)addr,
            ppVirt_to_Phys(addr),
            ppVirt_to_Phys(addr)+incr,
            ppVirt_to_Phys(addr+incr)
            );
            return PP_FALSE;
        }
        addr+=incr;
    }
    printf("cont_sucess@%lx->%lx\n",(size_t)start,(size_t)end);
    return PP_TRUE;
}

#define PPTASK_VICTIMC_FOR(task,it) for(PpPrime_t* it=(PpPrime_t*)task->alloc_start;(char*)it<task->alloc_end;it=(PpPrime_t*)((char*)it+task->line_size))


void* PpTask_aligned_malloc_rec(PpTask_t* task,size_t size,char** unaligned_ptr,char** aligned_end){
    size_t set_size=task->llc->set_size;
    size_t pagesize=PpBsize_to_size(task->pagesize_bsize);
    size_t set_mask=set_size-1;
    char* local_unaligned_ptr=(char*)malloc(size);
    for(char* test_ptr=local_unaligned_ptr;
        test_ptr<local_unaligned_ptr+size;
        test_ptr+=pagesize)
        *test_ptr=0xf0;
    register char* ptr=local_unaligned_ptr+set_mask-(ppVirt_to_Phys(local_unaligned_ptr+set_mask)&(set_mask));
    printf("malloc(%lx)=%lx@%lx=>%lx[index:%lx]\n",size,(size_t)local_unaligned_ptr,ppVirt_to_Phys(local_unaligned_ptr),(size_t)ptr,PpTask_index_comp(task,ptr));
    if(PpTask_test_continuity(task,ptr,local_unaligned_ptr+size)){
        //returning
        *unaligned_ptr=local_unaligned_ptr;
        *aligned_end=local_unaligned_ptr+size;
        return ptr;
    }else{
        //retrying with the former allocation not freed
        ptr=PpTask_aligned_malloc_rec(task,size,unaligned_ptr,aligned_end);
        free(local_unaligned_ptr);//freeing
        return ptr;
    }


}

void* PpTask_aligned_malloc(PpTask_t* task,size_t* size,char** unaligned_ptr,char** aligned_end){
    size_t set_size=task->llc->set_size;
    *size=*size+set_size;
    void* ptr=PpTask_aligned_malloc_rec(task,*size,unaligned_ptr,aligned_end);
    return ptr;
}

void PpTask_allocate(PpTask_t* task,PpBool_t reset_vic_table){
    //size_t page_size=PpBsize_to_size(task->pagesize_bsize);
    task->alloc_size=task->cumulated_assoc*task->max_set_size;//cumulated assoc*max_set_size (c'est probablement mieux)
    printf("allocating %lx with lsize=%lx(>%lx)\n",task->alloc_size,task->line_size,sizeof(PpPrime_t));
    //allocating
    task->alloc_start=PpTask_aligned_malloc(task,&task->alloc_size,&task->alloc_table,&task->alloc_end);
    if(reset_vic_table){
        int count=-1;
        PPTASK_VICTIMC_FOR(task,it){
            PpPrime_reset_prop(it,PPPRIME_VALID);
            size_t index=PpCacheDescr_index_va(task->llc,it);
            if(index==0)count+=1;
            printf("index:%lx@%lx[%i]\n",(size_t)it,index,count);

        }
    }
}

PpPrime_t* PpTask_victimC_in_table(PpTask_t* ta,uint32_t way,size_t index){
    size_t cache_period=PpCacheDescr_getIndexPeriod(ta->llc);
    return (PpPrime_t*)(ta->alloc_start+way*cache_period+index*ta->line_size);
}

PpPrime_t* PpTask_new_prime(PpTask_t* task,PpAddr_t paddr,uint32_t assoc){
    if(task->alloc_table==NULL){
        return NULL;//error
    }
    if(assoc==0)assoc=task->cumulated_assoc;
    size_t index=PpCacheDescr_index(task->llc,paddr);
    uint32_t i=0;
    PpPrime_t* start=PpTask_victimC_in_table(task,0,index);
    PpPrime_t* last=start;
    PpPrime_init_one(start,NULL,start,paddr);
    printf("prime[%u]@%lx index=%lx\n",i,(size_t)start,PpTask_index_comp(task,start));
    for(i=1;i<assoc;i++){
        PpPrime_t* curr=PpTask_victimC_in_table(task,i,index);
        PpPrime_init_one(curr,last,start,paddr);
        printf("prime[%u]@%lx index=%lx\n",i,(size_t)curr,PpTask_index_comp(task,curr));
        last=curr;
    }
    start->prev=last;
    last->next=start;
    return start;
}



void PpTask_dbg(PpTask_t *task){
    printf("PpTask@%lx:\n",(size_t)task);
    printf("\t-alloc_table: %lx\n",(size_t)task->alloc_table);
    printf("\t-alloc_size: %lx\n",task->alloc_size);
    printf("\t-alloc_start: %lx\n",(size_t)task->alloc_start);
    printf("\t-alloc_end: %lx\n",(size_t)task->alloc_end);
    printf("\t-caches=%lx\n",(size_t)task->caches);
    printf("\t-pagesize_bsize: %u\n",task->pagesize_bsize);
    printf("\t-line_size: %lx\n",task->line_size);
    printf("\t-line_bits: %u\n",task->line_bits);
    printf("\t-min_set_size: %lx\n",task->min_set_size);//continuity
    printf("\t-max_set_size: %lx\n",task->max_set_size);//continuity
    printf("\t-all_set_mask: %lx\n",task->all_set_mask);
    printf("\t-total_size: %lx\n",task->total_size);
    printf("\t-cumulated_assoc: %lu\n",task->cumulated_assoc);
    //hightest level cache
    printf("\t-llc: %lx\n",(size_t)task->llc);
    PpCacheDescr_dbg(task->caches);
}