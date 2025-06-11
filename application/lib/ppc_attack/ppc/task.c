
#include "task.h"
#include "cache.h"
#include "linux/malloc.h"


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
    //running through the cache stucture to find the llc
    PPCACHEDESCR_FOR(new_task->caches,it){
        new_task->total_size+=it->size;
        new_task->all_set_mask|=PpCacheDescr_getSetMask(it);
        if(it->level!=PP_L1I)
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


size_t PpTask_index_comp_llc(PpTask_t* task,void* va){
    return PpCacheDescr_index_va(task->llc,va);
}

PpBool_t PpTask_test_continuity(PpTask_t* task,char* start, char* end){
    char* addr=start;size_t incr;
    *addr=0xf0;
    incr=PpBsize_to_size(task->pagesize_bsize);
    printf("testing continuity:0x%lx@0x%lx\n",(size_t)addr,ppVirt_to_Phys(addr));
    printf("incr:0x%lx to 0x%lx\n",incr,(size_t) end);
    while(end>addr+incr){
        *(addr+incr)=0xf0;
        /*printf("cont@%lx;pa=%lx,pa+incr=%lx,pa(va+incr)=%lx\n",
            (size_t)addr,
            ppVirt_to_Phys(addr),
            ppVirt_to_Phys(addr)+incr,
            ppVirt_to_Phys(addr+incr)
        );*/
        if(ppVirt_to_Phys(addr)+incr!=ppVirt_to_Phys(addr+incr)){ 
            printf("cont_failed@0x%lx;pa=0x%lx,pa+incr=0x%lx,pa(va+incr)=0x%lx\n",
            (size_t)addr,
            ppVirt_to_Phys(addr),
            ppVirt_to_Phys(addr)+incr,
            ppVirt_to_Phys(addr+incr)
            );
            return PP_FALSE;
        }
        addr+=incr;
    }
    printf("cont_sucess@0x%lx->0x%lx\n",(size_t)start,(size_t)end);
    return PP_TRUE;
}

#define PPTASK_VICTIMC_FOR(task,it) for(PpPrime_t* it=(PpPrime_t*)task->alloc_start;(char*)it<task->alloc_end;it=(PpPrime_t*)((char*)it+task->line_size))


void* PpTask_aligned_malloc_rec(PpTask_t* task,size_t size,char** unaligned_ptr,char** aligned_end){
    size_t set_size=task->llc->set_size;
    size_t pagesize=PpBsize_to_size(task->pagesize_bsize);
    size_t set_mask=set_size-1;
    register char* ptr;
    char* local_unaligned_ptr=PpMalloc_align_prob_cont(size);
    for(char* test_ptr=local_unaligned_ptr;
        test_ptr<local_unaligned_ptr+size;
        test_ptr+=pagesize)
        *test_ptr=0xf0;
    ptr=local_unaligned_ptr+set_mask-(ppVirt_to_Phys(local_unaligned_ptr+set_mask)&(set_mask));
    printf("malloc(0x%lx)=0x%lx@0x%lx=>0x%lx[index:0x%lx]\n",size,(size_t)local_unaligned_ptr,ppVirt_to_Phys(local_unaligned_ptr),(size_t)ptr,PpTask_index_comp_llc(task,ptr));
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
    printf("allocating 0x%lx with lsize=0x%lx(>0x%lx)\n",task->alloc_size,task->line_size,sizeof(PpPrime_t));
    //allocating
    task->alloc_start=PpTask_aligned_malloc(task,&task->alloc_size,&task->alloc_table,&task->alloc_end);
    memset(task->alloc_start,0,task->alloc_end-task->alloc_start);
    if(reset_vic_table){
        int count=-1;
        PPTASK_VICTIMC_FOR(task,it){
            PpPrime_reset_prop(it,PPPRIME_VALID);
            size_t index=PpCacheDescr_index_va(task->llc,(PpVirtAddr_t)it);
            if(index==0)count+=1;
            printf("index:0x%lx@0x%lx[%i]\n",(size_t)it,index,count);

        }
    }
}
void PpTask_reset_alloc(PpTask_t* task){
    if(task->alloc_start){//allocated
        memset(task->alloc_start,0,task->alloc_end-task->alloc_start);
    }
}


PpCacheDescr_t*  PpTask_get_l1d(PpTask_t* ta){
    PPCACHEDESCR_FOR(ta->caches,it){
        if(it->level==PP_L1D){
            return it;
        }   
    }
    return NULL;
}

PpPrime_t* PpTask_victimC_in_table(PpTask_t* ta,PpCacheDescr_t* cache,uint32_t way,size_t index){
    size_t cache_period=PpCacheDescr_getIndexPeriod(cache);
    char* out=ta->alloc_start+way*cache_period+index*ta->line_size;
    if(out>=ta->alloc_end){
        printf("PpTask_victimC_in_table: outside of table: i:%lu,w:%u,cache:%lx\n",index,way,(size_t)cache);
        return NULL;
    }
    return (PpPrime_t*)(out);
}

PpPrime_t* PpTask_new_prime_(PpTask_t* task,PpCacheDescr_t* cache,size_t index, PpAddr_t paddr_hint,
    uint32_t assoc){
     uint32_t i=0,oi=0;
    PpCacheDescr_t* l1d;
    PpPrime_t* start=NULL;
    PpPrime_t* last=start;
    PpPrime_t* curr=NULL;
    size_t l1_index;
    if(task->alloc_table==NULL){
        return NULL;//error
    }
    if(assoc==0)assoc=task->cumulated_assoc;
;
    //fixing index
    index=index%cache->set_count;


    //LLC entries
    for(i=0;i<assoc;i++){
        do{
            curr=PpTask_victimC_in_table(task,cache,oi,index);
            oi++;
        }while(PpPrime_get_prop(curr,PPPRIME_VALID));
        if(!curr) goto error;
        if(start==NULL)start=curr;
        PpPrime_init_one(curr,last,start,paddr_hint);
        printf("prime[%u]@0x%lx index=0x%lx,c=%s,p=%lx\n",i,(size_t)curr,
            PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr),
            PpCacheDescr_level(cache),curr->prop);
        last=curr;
    }
  

    start->prev=last;
    last->next=start;

    return start;
    error:
         printf("Prime set allocation error (i:%u,oi:%u:)\n",i,oi);
         return NULL;
}


PpPrime_t* PpTask_add_l1_aliases(PpTask_t* task,PpPrime_t* prime,PpCacheDescr_t* cache,PpAddr_t paddr_hint,
    uint32_t l1_alias){
     uint32_t j=0,oj=0;
    PpCacheDescr_t* l1d;
    PpPrime_t* start=NULL;
    PpPrime_t* last=start;
    PpPrime_t* curr=NULL;
    size_t l1_index;
    size_t l2_index=PpCacheDescr_index_va(cache,(PpVirtAddr_t)prime);
    if(task->alloc_table==NULL){
        return NULL;//error
    }
   if(prime==0){
        return NULL;
   }
;

    l1d=PpTask_get_l1d(task);
    l1_index=PpCacheDescr_index(l1d,PpCacheDescr_getExampleAddress(cache,l2_index));
    if(l1_alias==0){
        //nothing to do return start point
        return prime;
    }

    oj=0;//reseting L1 alias parcours itterator
    //L1 Alias (skip if l1_alias==0)
    for(j=0;j<l1_alias;j++){
        do{
            curr=PpTask_victimC_in_table(task,l1d,oj,l1_index);
            if(!curr) goto error;
            oj++;
        //valid entry are already in used and/or conflict with an already defined set
        }while(PpPrime_get_prop(curr,PPPRIME_VALID) 
        || PpPrime_get_prop(curr,PPPRIME_IGNORE_ENTRY) 
        ||PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr)==l2_index);
        if(start==NULL)start=curr;
        PpPrime_init_one(curr,last,start,paddr_hint);
        PpPrime_set_prop(curr,PPPRIME_IGNORE_ENTRY);
        printf("prime_l1alias[%u]@0x%lx index=0x%lx,c=%s (llc=%s,index=%lx), p=%lx\n",
            j,(size_t)curr,
            PpCacheDescr_index_va(l1d,(PpVirtAddr_t)curr),
            PpCacheDescr_level(l1d),
            PpCacheDescr_level(cache),
            PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr),
            curr->prop
          );
            ;
        last=curr;
    }
    //recording LLC entries from prime
    start=PpPrime_join(start,prime);
    last=start->prev;//other end of the cycle
    //L1 Alias (skip if l1_alias==0)
    for(j=0;j<l1_alias;j++){
        do{
            curr=PpTask_victimC_in_table(task,l1d,oj,l1_index);
            if(!curr) goto error;
            oj++;
        //valid entry are already in used and/or conflict with an already defined set
        }while(
        PpPrime_get_prop(curr,PPPRIME_VALID) 
        || PpPrime_get_prop(curr,PPPRIME_IGNORE_ENTRY) 
        || PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr)==l2_index);
        PpPrime_init_one(curr,last,start,paddr_hint);
        PpPrime_set_prop(curr,PPPRIME_IGNORE_ENTRY);
        printf("prime_l1alias[%u]@0x%lx index=0x%lx,c=%s (llc=%s,index=%lx),p=%lx\n",
            j,(size_t)curr,
            PpCacheDescr_index_va(l1d,(PpVirtAddr_t)curr),
            PpCacheDescr_level(l1d),
            PpCacheDescr_level(cache),
            PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr),
            curr->prop
          );
        last=curr;
    }

    start->prev=last;
    last->next=start;

    return start;
    error:
         printf("L1 alias Prime set allocation error (j:%u,oj:%u)\n",j,oj);
         return NULL;
}


PpPrime_t* PpTask_new_prime(PpTask_t* task,PpAddr_t paddr,uint32_t assoc,uint32_t l1_alias){

    PpCacheDescr_t* llc=task->llc;
    size_t index=PpCacheDescr_index(llc,paddr);
   
    PpPrime_t* out=PpTask_new_prime_(task,llc,index,paddr,assoc);
    out=PpTask_add_l1_aliases(task,out,llc,paddr,l1_alias);
    return out;
}



#define _countof(a) (sizeof(a)/sizeof(*(a)))
const char* mode_strs[]=PP_SHUFFLE_MODE_STRINGS;
enum PpShuffleMode_E PpTask_ShuffleMode_decode_string(char* str){
   
   for(size_t i=0;i<_countof(mode_strs);i++){
        if(strcmp(str,mode_strs[i])==0){
            return (enum PpShuffleMode_E)i;
        }
   }
   return (enum PpShuffleMode_E) 0;// None mode
}

const char* PpTask_ShuffleMode_get_string(enum PpShuffleMode_E e){
    size_t i=(size_t)e;
    if(i>=_countof(mode_strs))
    i=0;
    return mode_strs[i];
};

void PpTask_prevent_l1_index_conflict(PpTask_t* task,int l2_index){
    uint32_t oj=0;
    PpPrime_t* curr=NULL;
    PpCacheDescr_t* l1d=PpTask_get_l1d(task);
    size_t l1_index=PpCacheDescr_index(l1d,l2_index*task->llc->line_size);
    do{
        curr=PpTask_victimC_in_table(task,l1d,oj,l1_index);
        //printf("curr=%lx\n",curr);
        oj++;
        if(!curr){
            printf("PpTask_prevent_l1_index_conflict error: curr=%lx,oj=%u,l1_index=%lu\n",(size_t)curr,oj,l1_index);
            break;
        }
        if(PpTask_index_comp_llc(task,curr)==l2_index)
            PpPrime_set_prop(curr,PPPRIME_IGNORE_ENTRY);//setting the Valid Will avoid them from being takken by other
    }while(PP_TRUE);
}
#ifdef MODULE
struct rnd_state attack_rand_rng_state;
void seed_attack_rand(size_t seed){
    prandom_seed_state(&attack_rand_rng_state,seed);
}
static unsigned int attack_rand(void){
    return prandom_u32_state(&attack_rand_rng_state);
}
#else
void seed_attack_rand(unsigned int seed){
    srand(seed);
}
static  unsigned int  attack_rand(void){
  return rand();
}
#endif
#define PRIME_CHECK_INDEX_CONFLICT(i,new_index,prime_set_list){ \
  if((size_t)(prime_set_list[i]->id)==new_index)\
      goto next_victim;\
}

size_t PpTask_victim_code_to_index(const char* code,PpCacheDescr_t* cache){
    //s_{set_id}(r)?(p)?
    //{hex(addr)}rp
    size_t index;char rp[10];size_t addr;
    printf("PPTASK deccode CODE:%s\n",code);
    if(sscanf(code,"s_%li%s",&index,rp)>0){
        return index;
    }
    if(sscanf(code,"0x%lx%s",&addr,rp)>0){
        index=PpCacheDescr_index(cache,addr);
        return index;
    }

    printf("BAD VICTIM CODE:%s\n",code);
    return 0x0;
}
void PpTask_victim_code_apply(PpPrime_t* prime,const char* code){
    //s_{set_id}(r)?(p)?
    //{hex(addr)}rp
    if(!code)
        return;
    PpBool_t reverse=PP_FALSE;
    PpBool_t worry_prime=PP_FALSE;
    size_t index;char rp[10];
    if(sscanf(code,"s_%li%s",&index,rp)>0){
        if(strchr(rp,'r')){
            reverse=PP_TRUE;
        }
        if(strchr(rp,'p')){
            worry_prime=PP_TRUE;
        }
        goto apply_code;
    }
    if(sscanf(code,"0x%lx%s",&index,rp)>0){
        if(strchr(rp,'r')){
            reverse=PP_TRUE;
        }
        if(strchr(rp,'p')){
            worry_prime=PP_TRUE;
        }
        goto apply_code;
    }
    apply_code:
    //if reverse
    if(reverse){
        PpPrime_set_prop_all(prime,PPPRIME_REVERSE_DIR);
    }
    if(worry_prime){
        PpPrime_set_prop_all(prime,PPPRIME_WORRY_PRIME);
    }
    return;
}
int PpTask_new_prime_list_index(PpTask_t* task,PpCacheDescr_t* cache,
    size_t* vic_index_list,size_t vic_index_count,
    struct PpTaskPrimeGenConfig_S* config,
    PpPrime_t** prime_set_list,size_t* prime_set_size,const char** vic_code_list){
        if(!prime_set_list || !prime_set_size){
            return PP_FAILURE;
        }
        uint32_t l1_alias=config->l1_alias;
        uint32_t count=vic_index_count;
        uint32_t assoc=config->assoc;
        *prime_set_size=0;
        //avoid conflict with L1 aliases
        if(l1_alias>0){
            for(size_t i=0;i<count;i++){
                PpTask_prevent_l1_index_conflict(task,(int)vic_index_list[i]);
            }
        }
        //Iterating over index
        for(size_t i=0;i<count;i++){
            size_t tar_cache_index=vic_index_list[i];
            char* code=(vic_code_list)?vic_code_list[i]:NULL;
            printf("initing victim_index:%lx\n",tar_cache_index);
            //checking conflict with alraeady inited (go to next iteration if true)
            for(size_t j=0;j<i;j++){
                  PRIME_CHECK_INDEX_CONFLICT(j,tar_cache_index,prime_set_list);
            }
            prime_set_list[i]=PpTask_new_prime_(task,cache,tar_cache_index,tar_cache_index,assoc);
            *prime_set_size+=1;
            //choosing randomization
            switch (config->shuffle_mode)
            {
                case PP_SHUFFLE_TLRU:
                    PpPrime_tlru_shuffle(prime_set_list[i]);
                    break;
                case PP_SHUFFLE_RAND:
                    seed_attack_rand(0);
                    PpPrime_shuffle(prime_set_list[i],assoc/2,attack_rand);
                    break;
                case PP_SHUFFLE_NONE:
                default:
                    break;
            }
            prime_set_list[i]=PpTask_add_l1_aliases(task,prime_set_list[i],cache,tar_cache_index,l1_alias);
            PpTask_victim_code_apply( prime_set_list[i],code);
            //PpPrime_dbg(prime_set_list[i],cache);
            next_victim:
            ;
        }
        return PP_SUCCESS;
    }

int PpTask_new_prime_list_addr(PpTask_t* task,PpCacheDescr_t* cache,
    size_t* vic_addr_list,size_t vic_addr_count,
    struct PpTaskPrimeGenConfig_S* config,
    PpPrime_t** prime_set_list,size_t* prime_set_size){
    //converting list
    size_t* index_list=malloc(sizeof(size_t)*(vic_addr_count));
    for(size_t i=0;i<vic_addr_count;i++){
        index_list[i]=PpCacheDescr_index(cache,vic_addr_list[i]);
    }
    int res=PpTask_new_prime_list_index(
        task,cache,index_list,vic_addr_count,
        config,prime_set_list,prime_set_size,NULL
    );

    free(index_list);
    return res;
}



int PpTask_new_prime_list_victimcode(PpTask_t* task,PpCacheDescr_t* cache,
    const char** vic_code_list,size_t vic_code_count,
    struct PpTaskPrimeGenConfig_S* config,
    PpPrime_t** prime_set_list,size_t* prime_set_size){
    //converting list
    size_t* index_list=malloc(sizeof(size_t)*(vic_code_count));

    for(size_t i=0;i<vic_code_count;i++){
        index_list[i]=PpTask_victim_code_to_index(vic_code_list[i],cache);
    }
    int res=PpTask_new_prime_list_index(
        task,cache,index_list,vic_code_count,
        config,prime_set_list,prime_set_size,vic_code_list
    );
    free(index_list);
    return res;
}



void PpTask_dbg(PpTask_t *task){
    printf("PpTask@%lx:\n",(size_t)task);
    printf("\t-alloc_table: 0x%lx\n",(size_t)task->alloc_table);
    printf("\t-alloc_size: 0x%lx\n",task->alloc_size);
    printf("\t-alloc_start: 0x%lx\n",(size_t)task->alloc_start);
    printf("\t-alloc_end: 0x%lx\n",(size_t)task->alloc_end);
    printf("\t-caches: 0x%lx\n",(size_t)task->caches);
    printf("\t-pagesize_bsize: %u\n",task->pagesize_bsize);
    printf("\t-line_size: 0x%lx\n",task->line_size);
    printf("\t-line_bits: %u\n",task->line_bits);
    printf("\t-min_set_size: 0x%lx\n",task->min_set_size);//continuity
    printf("\t-max_set_size: 0x%lx\n",task->max_set_size);//continuity
    printf("\t-all_set_mask: 0x%lx\n",task->all_set_mask);
    printf("\t-total_size: 0x%lx\n",task->total_size);
    printf("\t-cumulated_assoc: %lu\n",task->cumulated_assoc);
    //hightest level cache
    printf("\t-llc: 0x%lx\n",(size_t)task->llc);
    PpCacheDescr_dbg(task->caches);
}

PpPrime_t* PpTask_new_prime_old(PpTask_t* task,PpCacheDescr_t* cache,size_t index, PpAddr_t paddr_hint,
    uint32_t assoc,uint32_t l1_alias){
     uint32_t i=0,j=0,oj=0,oi=0;
    PpCacheDescr_t* l1d;
    PpPrime_t* start=NULL;
    PpPrime_t* last=start;
    PpPrime_t* curr=NULL;
    size_t l1_index;
    if(task->alloc_table==NULL){
        return NULL;//error
    }
    if(assoc==0)assoc=task->cumulated_assoc;
;
    //fixing index
    index=index%cache->set_count;

    l1d=PpTask_get_l1d(task);
    l1_index=PpCacheDescr_index(l1d,PpCacheDescr_getExampleAddress(cache,index));


    oj=0;//reseting L1 alias parcours itterator
    //L1 Alias (skip if l1_alias==0)
    for(j=0;j<l1_alias;j++){
        do{
            curr=PpTask_victimC_in_table(task,l1d,oj,l1_index);
            if(!curr) goto error;
            oj++;
        //valid entry are already in used and/or conflict with an already defined set
        }while(PpPrime_get_prop(curr,PPPRIME_VALID) 
        || PpPrime_get_prop(curr,PPPRIME_IGNORE_ENTRY) 
        ||PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr)==index);
        if(start==NULL)start=curr;
        PpPrime_init_one(curr,last,start,paddr_hint);
        PpPrime_set_prop(curr,PPPRIME_IGNORE_ENTRY);
        printf("prime_l1alias[%u]@0x%lx index=0x%lx,c=%s (llc=%s,index=%lx), p=%lx\n",
            j,(size_t)curr,
            PpCacheDescr_index_va(l1d,(PpVirtAddr_t)curr),
            PpCacheDescr_level(l1d),
            PpCacheDescr_level(cache),
            PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr),
            curr->prop
          );
            ;
        last=curr;
    }
    //LLC entries
    for(i=0;i<assoc;i++){
        do{
            curr=PpTask_victimC_in_table(task,cache,oi,index);
            oi++;
        }while(PpPrime_get_prop(curr,PPPRIME_VALID));
        if(!curr) goto error;
        if(start==NULL)start=curr;
        PpPrime_init_one(curr,last,start,paddr_hint);
        printf("prime[%u]@0x%lx index=0x%lx,c=%s,p=%lx\n",i,(size_t)curr,
            PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr),
            PpCacheDescr_level(cache),curr->prop);
        last=curr;
    }
    //L1 Alias (skip if l1_alias==0)
    for(j=0;j<l1_alias;j++){
        do{
            curr=PpTask_victimC_in_table(task,l1d,oj,l1_index);
            if(!curr) goto error;
            oj++;
        //valid entry are already in used and/or conflict with an already defined set
        }while(
        PpPrime_get_prop(curr,PPPRIME_VALID) 
        || PpPrime_get_prop(curr,PPPRIME_IGNORE_ENTRY) 
        || PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr)==index);
        PpPrime_init_one(curr,last,start,paddr_hint);
        PpPrime_set_prop(curr,PPPRIME_IGNORE_ENTRY);
        printf("prime_l1alias[%u]@0x%lx index=0x%lx,c=%s (llc=%s,index=%lx),p=%lx\n",
            j,(size_t)curr,
            PpCacheDescr_index_va(l1d,(PpVirtAddr_t)curr),
            PpCacheDescr_level(l1d),
            PpCacheDescr_level(cache),
            PpCacheDescr_index_va(cache,(PpVirtAddr_t)curr),
            curr->prop
          );
        last=curr;
    }

    start->prev=last;
    last->next=start;

    return start;
    error:
         printf("Prime set allocation error (i:%u,j:%u,oi:%u,oj:%u)\n",i,j,oi,oj);
         return NULL;
}
