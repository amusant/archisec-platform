

#include "../ppc/pp.h"
#include "../ppc/arm/arm_pmu.h"
#include <stdbool.h>
extern PpTask_t * ta;

void init_attack(PpCacheDescr_t* caches); 
void init_attack_victim(const char** victim_list,size_t count);
int attack_loop(PpResult_t* res_array,size_t res_size,
    bool chained_array,bool reverse,bool prime,bool* early_finish);
int full_attack_loop(PpFullResult_t* res_array,size_t res_size,bool reverse,bool prime,
bool* early_finish);


//from tool.c
void attack_unstuck(void);
void victim_unstuck(void);
void attack_opti_mod(const char* en);
void increase_priority(void);
void restore_priority(void);
void flush_all_caches();
void prefetch(void* addr);
PpPrime_t** get_prime_array(size_t* count);