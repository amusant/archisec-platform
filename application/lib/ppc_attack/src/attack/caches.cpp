
extern "C"{
    #include "ppc/pp.h"
    #include "ppc/arm/cache.h"
}
#include <vector>
#include <array>
#include "stdio.h"
#include "attack/main.hh"

void exit_run(int);
int caches(){
    printf("CACHES: testing caches\n");
    PpCacheDescr_t* caches;
    caches=PpCacheDescr_attack_ko_arm();
    PpCacheDescr_dbg(caches);
    exit_run(1);
    return 0;
}

PpCacheDescr_t* get_caches_struct(){
    PpCacheDescr_t* caches;
    caches=PpCacheDescr_attack_ko_arm();
    return caches;
}