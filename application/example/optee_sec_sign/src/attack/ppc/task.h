
#include "victim.h"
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
PpBool_t PpTask_test_continuity(PpTask_t* task);

void PpTask_allocate(PpTask_t* task);


void PpTask_dbg(PpTask_t *task);