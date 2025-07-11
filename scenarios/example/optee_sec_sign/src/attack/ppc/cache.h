
#include "define.h"
#pragma once
#define PP_1MB (1024*1024)
#define PP_1KB (1024)

typedef enum PpCacheLevel_E{
    PP_L1D,PP_L1I,PP_L2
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
    size_t set_size;//size of one set (-1 give you the index mask)
    uint32_t set_count;//number of set per way
    PpCacheDescr_t* next;
};


PpCacheDescr_t* PpCacheDescr_new();
void PpCacheDescr_free(PpCacheDescr_t* desc);
PpCacheDescr_t* PpCacheDescr_add(PpCacheDescr_t* desc);
PpCacheDescr_t* PpCacheDescr_getLast(PpCacheDescr_t* desc);

void PpCacheDescr_dbg(PpCacheDescr_t* desc);

#define PPCACHEDESCR_FOR(head,it) for(PpCacheDescr_t* it=head;it!=NULL;it=it->next)

size_t PpBsize_to_size(bsize_t b);
bsize_t PpSize_to_bsize(size_t s);
PpCacheDescr_t* PpCacheDescr_ARMinit(PpCacheLevel_t level,size_t size,uint32_t assoc,PpCacheDescr_t* pushed_on);

//compute the index in the cache described
inline size_t PpCacheDescr_index(PpCacheDescr_t* desc,PpAddr_t phys){
    return (phys&(desc->set_size-1))>>desc->line_bits;
}
inline size_t PpCacheDescr_index_va(PpCacheDescr_t* desc,char *va){
    return (ppVirt_to_Phys(va)&(desc->set_size-1))>>desc->line_bits;
}
inline size_t PpCacheDescr_getSetMask(PpCacheDescr_t* desc){
    return ((desc->set_size-1)>>desc->line_bits)<<desc->line_bits;
}
inline size_t PpCacheDescr_getIndexPeriod(PpCacheDescr_t* desc){
    return desc->set_size;
}