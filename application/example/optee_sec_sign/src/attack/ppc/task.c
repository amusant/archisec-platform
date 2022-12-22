
#include "victim.h"
#include "cache.h"
#include <stdio.h>
#include <stdlib.h>
typedef struct PpTask_S PpTask_t;
struct PpTask_S{
    char* alloc_table;
    size_t alloc_size;
    char* alloc_start;//all_set_mask==0
    char* alloc_end;//alloc_start+total_size
    PpCacheDescr_t* caches;
    bsize_t pagesize_bsize;
    size_t line_size;
    bsize_t line_bits;
    size_t min_set_size;//continuity
    size_t max_set_size;
    size_t all_set_mask;
    size_t total_size;
    uint32_t cumulated_assoc;
    //hightest level cache
    PpCacheDescr_t* llc;
};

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
    PpAddr_t pa=ppVirt_to_Phys(va);
    return (task->all_set_mask&pa)>>task->line_bits;
}

PpBool_t PpTask_test_continuity(PpTask_t* task){
    char* addr=task->alloc_start;
    char* end =task->alloc_end;
    size_t incr=PpBsize_to_size(task->pagesize_bsize)/2;
    while(end>addr+incr){
        printf("cont@%lx;pa=%lx,pa+incr=%lx,pa(va+incr)=%lx\n",
            (size_t)addr,
            ppVirt_to_Phys(addr),
            ppVirt_to_Phys(addr)+incr,
            ppVirt_to_Phys(addr+incr)
        );
        if(ppVirt_to_Phys(addr)+incr!=ppVirt_to_Phys(addr+incr)) return PP_FALSE;
        addr+=incr;
    }
    return PP_TRUE;
}

void PpTask_allocate(PpTask_t* task){
    size_t page_size=PpBsize_to_size(task->pagesize_bsize);
    task->alloc_size=page_size+task->total_size;
    //allocating
    task->alloc_table=malloc(task->alloc_size);
    task->alloc_start=(char*)(((size_t)task->alloc_table+(page_size-1))&(page_size-1));//0page=0
    task->alloc_end=task->alloc_start+task->total_size;
    while(!PpTask_test_continuity(task)){
        task->alloc_table=malloc(task->alloc_size);
        task->alloc_start=(char*)(((size_t)task->alloc_table+(page_size-1))&(page_size-1));//0page=0
        task->alloc_end=task->alloc_start+task->total_size;
    }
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
    printf("\t-cumulated_assoc: %u\n",task->cumulated_assoc);
    //hightest level cache
    printf("\t-llc: %lx\n",(size_t)task->llc);
    PpCacheDescr_dbg(task->caches);
}