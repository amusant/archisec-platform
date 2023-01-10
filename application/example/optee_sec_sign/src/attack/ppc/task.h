
#include "prime.h"
#include "cache.h"
#include <stdio.h>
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
    size_t cumulated_assoc;
    //hightest level cache
    PpCacheDescr_t* llc;
};

PpTask_t* PpTask_create(PpCacheDescr_t* caches);

size_t PpTask_index_comp(PpTask_t* task,void* va);
PpBool_t PpTask_test_continuity(PpTask_t* task,char* start, char* end);

void* PpTask_aligned_malloc(PpTask_t* task,size_t* size,char** unaligned_ptr,char** aligned_end);
PpPrime_t* PpTask_prime_in_table(PpTask_t* ta,uint32_t way,size_t index);
void PpTask_allocate(PpTask_t* task,PpBool_t reset_vic_table);

//if assoc=0, used suggested value
PpPrime_t* PpTask_new_prime(PpTask_t* task,PpAddr_t paddr,uint32_t assoc);

void PpTask_dbg(PpTask_t *task);