
#include "define.h"
#include "config.h"
#include "tran/virt_to_phys.h"
#ifndef PP_CACHE_H
#define PP_CACHE_H
#define PP_1MB (1024*1024)
#define PP_1KB (1024)

typedef enum PpCacheLevel_E{
    PP_L1I=0,PP_L1D=1,PP_L2=2,PP_L3=3,PP_L4=4,PP_L5=5
}PpCacheLevel_t;
char* PpCacheLevel_string(PpCacheLevel_t lev);

typedef struct PpCacheDescr_S PpCacheDescr_t;
struct PpCacheDescr_S {
    PpCacheLevel_t level;
    size_t size;
    uint32_t assoc;
    uint32_t line_size;
    //auto computed
    bsize_t index_bits;//number of bit in the index
    bsize_t line_bits;//number of bit in the line
    bsize_t assoc_bits;//number of bit to store the way index
    size_t set_size;//size of one set (-1 give you the index mask)
    uint32_t set_count;//number of set per way
    PpCacheDescr_t* next;
};

PpCacheDescr_t* PpCacheDescr_init(PpCacheLevel_t level,size_t size,uint32_t assoc,uint32_t line_size,PpCacheDescr_t* pushed_on);
PpCacheDescr_t* PpCacheDescr_new(void);
void PpCacheDescr_free(PpCacheDescr_t* desc);
PpCacheDescr_t* PpCacheDescr_add(PpCacheDescr_t* desc);
PpCacheDescr_t* PpCacheDescr_getLast(PpCacheDescr_t* desc);
char* PpCacheLevel_string(PpCacheLevel_t lev);
char* PpCacheDescr_level(PpCacheDescr_t* cache);



void PpCacheDescr_dbg(PpCacheDescr_t* desc);

#define PPCACHEDESCR_FOR(head,it) for(PpCacheDescr_t* it=head;it!=NULL;it=it->next)

size_t PpBsize_to_size(bsize_t b);
bsize_t PpSize_to_bsize(size_t s);

//compute the index in the cache described
PP_INLINE size_t PpCacheDescr_index(PpCacheDescr_t* desc,PpAddr_t phys){
    return (phys&(desc->set_size-1))>>desc->line_bits;
}
PP_INLINE size_t PpCacheDescr_index_va(PpCacheDescr_t* desc,PpVirtAddr_t va){
    return (ppVirt_to_Phys(va)&(desc->set_size-1))>>desc->line_bits;
}
PP_INLINE size_t PpCacheDescr_getSetMask(PpCacheDescr_t* desc){
    return ((desc->set_size-1)>>desc->line_bits)<<desc->line_bits;
}
PP_INLINE size_t PpCacheDescr_getIndexPeriod(PpCacheDescr_t* desc){
    return desc->set_size;
}
PP_INLINE PpAddr_t PpCacheDescr_getExampleAddress(PpCacheDescr_t* desc,size_t index){
    return index*desc->line_size;
}
#endif //PP_CACHE_H