
#include "prime.h"
#include "cache.h"
#ifndef PP_TASK_H
#define PP_TASK_H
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

size_t PpTask_index_comp_llc(PpTask_t* task,void* va);
PpBool_t PpTask_test_continuity(PpTask_t* task,char* start, char* end);

void* PpTask_aligned_malloc(PpTask_t* task,size_t* size,char** unaligned_ptr,char** aligned_end);

void PpTask_allocate(PpTask_t* task,PpBool_t reset_vic_table);
void PpTask_reset_alloc(PpTask_t* task);

//if assoc=0, used suggested value
//l1_alias add alias that are only alias for L1 at the end of the prime set
PpPrime_t* PpTask_new_prime(PpTask_t* task,PpAddr_t paddr,uint32_t assoc,uint32_t l1_alias);
PpPrime_t* PpTask_new_prime_(PpTask_t* task,PpCacheDescr_t* cache,size_t index, PpAddr_t paddr_hint,
    uint32_t assoc);
PpPrime_t* PpTask_add_l1_aliases(PpTask_t* task,PpPrime_t* prime,PpCacheDescr_t* cache,PpAddr_t paddr_hint,
        uint32_t l1_alias);

enum PpShuffleMode_E{
    PP_SHUFFLE_NONE=0,
    PP_SHUFFLE_TLRU=1,
    PP_SHUFFLE_RAND=2,
};
#define PP_SHUFFLE_MODE_STRINGS {\
    "none",\
    "tlru",\
    "rand"\
}
//unsafe macro don't use outside of this specific case

enum PpShuffleMode_E PpTask_ShuffleMode_decode_string(char* str);
const char* PpTask_ShuffleMode_get_string(enum PpShuffleMode_E e);

struct PpTaskPrimeGenConfig_S{
    uint32_t assoc;
    uint32_t l1_alias;
    enum PpShuffleMode_E shuffle_mode;
};

int PpTask_new_prime_list_index(PpTask_t* task,PpCacheDescr_t* cache,
    size_t* vic_index_list,size_t vic_index_count,
    struct PpTaskPrimeGenConfig_S* config,
    PpPrime_t** prime_set_list,size_t* prime_set_size,const char** vic_code_list);

int PpTask_new_prime_list_addr(PpTask_t* task,PpCacheDescr_t* cache,
    size_t* vic_addr_list,size_t vic_addr_count,
    struct PpTaskPrimeGenConfig_S* config,
    PpPrime_t** prime_set_list,size_t* prime_set_size);

int PpTask_new_prime_list_victimcode(PpTask_t* task,PpCacheDescr_t* cache,
        const char** vic_code_list,size_t vic_code_count,
        struct PpTaskPrimeGenConfig_S* config,
        PpPrime_t** prime_set_list,size_t* prime_set_size);

void PpTask_prevent_l1_index_conflict(PpTask_t* task,int l2_index);

void PpTask_dbg(PpTask_t *task);
#endif //PP_TASK_H