#include "cache.h"
#include "arm/asm.h"





PpCacheDescr_t* PpCacheDescr_new(void){
    PpCacheDescr_t* temp=(PpCacheDescr_t*)malloc(sizeof(PpCacheDescr_t));
    temp->next=NULL;
    return temp;
}
void PpCacheDescr_free(PpCacheDescr_t* desc){
    if(desc==NULL) return;
    if(desc->next!=NULL)PpCacheDescr_free(desc->next);
    free(desc);
}

PpCacheDescr_t* PpCacheDescr_add(PpCacheDescr_t* desc){
    if(desc==NULL) return NULL;
    if(desc->next!=NULL) return NULL;
    desc->next=PpCacheDescr_new();
    return desc->next;
}
PpCacheDescr_t* PpCacheDescr_getLast(PpCacheDescr_t* desc){
    if(desc==NULL) return NULL;
    if(desc->next!=NULL) return PpCacheDescr_getLast(desc->next);
    return desc;
}


PP_CACHE_ALIGNED size_t PpBsize_to_size(bsize_t b){
    return 1ul<<b;
};

PP_CACHE_ALIGNED bsize_t PpSize_to_bsize(size_t s){
    bsize_t out=0;
    while(s>1){
        out+=1;
        s>>=1;
    }
    return out;
}

PpCacheDescr_t* PpCacheDescr_init(PpCacheLevel_t level,size_t size,uint32_t assoc,uint32_t line_size,PpCacheDescr_t* pushed_on){
    PpCacheDescr_t* new_desc=PpCacheDescr_new();
    new_desc->level=level;
    new_desc->size=size;
    new_desc->assoc=assoc;
    new_desc->line_size=line_size;
    //computing
    new_desc->line_bits=PpSize_to_bsize(new_desc->line_size);
    new_desc->assoc_bits=PpSize_to_bsize(new_desc->assoc);
    new_desc->set_size=(size/assoc);
    new_desc->index_bits=PpSize_to_bsize(new_desc->set_size/new_desc->line_size);
    new_desc->set_count=new_desc->set_size/new_desc->line_size;
    //pushed on?
    if(pushed_on!=NULL){
        PpCacheDescr_t* last=PpCacheDescr_getLast(pushed_on);
        last->next=new_desc;
    }
    return new_desc;
}


char* PpCacheDescr_level(PpCacheDescr_t* cache){
    return PpCacheLevel_string(cache->level);
}


char* PpCacheLevel_string(PpCacheLevel_t lev){
    switch(lev) {
        case PP_L1D: return "L1D";
        case PP_L1I: return "L1I";
        case PP_L2: return "L2";
        case PP_L3: return "L3";
    }
    return "unknown";
}



void PpCacheDescr_dbg(PpCacheDescr_t* desc){
    PPCACHEDESCR_FOR(desc,it){
        printf("cacheDesc@0x%lx:\n",(size_t)it);
        printf("\t-level=%s\n",PpCacheLevel_string(it->level));
        printf("\t-size=0x%lx\n",it->size);
        printf("\t-assoc=%u\n",it->assoc);
        printf("\t-line_size=0x%x\n",it->line_size);
        printf("\t-index_bits=%u\n",it->index_bits);
        printf("\t-line_bits=%u\n",it->line_bits);
        printf("\t-set_size=0x%lx\n",it->set_size);
        printf("\t-set_count=%u\n",it->set_count);
        printf("\t-next=0x%lx\n",(size_t)it->next);
    }
}