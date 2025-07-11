#include "fast.h"
#include <stdlib.h>


PpTask_t* ta;

//Extern defintion passed as ARGS
extern uint16_t ASSOC;
extern uint16_t L1_ALIAS;
extern bool VIC_UNCACHED;
extern const char* PP_SHUFFLE_C_STR;


//#define PRIME_INIT(i,pa_vic,assoc,l1alias) P(i)=PpTask_new_prime(ta,pa_vic,assoc,l1alias);
//PRIME DECLARE
PRIME_STRUCT_DECLARE;
void *get_uncached_mem( size_t size);
void prefetch(void* addr);

PpPrime_t** get_prime_array(size_t* count){
  if(count!=NULL){
    *count=VICTIM_COUNT;
  }
  return PRIME_ARRAY;
}

//fast implementation of the attack in C 
bool cache_quiet_result=false;
size_t PpSize_to_power2(size_t);
PpTask_t* init_attack(PpCacheDescr_t* caches){
    //PpCacheDescr_dbg(caches);
    prefetch(PpFullResult_probe);
    ta=PpTask_create(caches);
    PpTask_allocate(ta,PP_FALSE);
    return ta;
}
int attack_rand(){
  return rand();
}


void init_attack_victim_idx(char** victim_code_list,size_t count){

}



void init_attack_victim(const char** victim_list,size_t count){
  uint16_t assoc=ASSOC;
  bool uncached_vic=VIC_UNCACHED;
  srand(0);

  //INIT VICTI_ARRAY
  VICTIM_COUNT=0;
  size_t parray_size=sizeof(PpPrime_t*)*count;
  if(uncached_vic){
    PRIME_ARRAY=get_uncached_mem(parray_size);
  }else{
    posix_memalign((void*)&PRIME_ARRAY,PpSize_to_power2(parray_size),parray_size);
  }
  struct PpTaskPrimeGenConfig_S config;
  config.l1_alias=L1_ALIAS;
  config.shuffle_mode=PP_SHUFFLE_NONE;
  config.assoc=ASSOC;
  config.shuffle_mode=PpTask_ShuffleMode_decode_string(PP_SHUFFLE_C_STR);
  int res=PpTask_new_prime_list_victimcode(ta,ta->llc,victim_list,count,&config ,PRIME_ARRAY,&VICTIM_COUNT);
  if(res==PP_FAILURE){
    printf("Prime set init failure\n");
    exit(1);
  }
}

PpResult_t* init_chained_result_array(size_t count){
 //noisy set are 0,1,2,3
  //if(cache_quiet_result){
  //  res=PpResult_table_init(RES_SIZE,silent_set.data(),silent_set.size(),PP_TRUE,ta);
  //  printf("attack inited. res[%li]\n",RES_SIZE);
  //}
  return NULL;
}