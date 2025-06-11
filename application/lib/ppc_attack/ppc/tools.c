

#include "result.h"
#include "fresult.h"
#define SIZEOF_PRINT(type_t) \
    printf("sizeof("STRINGIFY(type_t)")=%li",sizeof(type_t))

void PpSizeof_test(void){
    SIZEOF_PRINT(PpPrime_t);
    SIZEOF_PRINT(PpResult_t);
    SIZEOF_PRINT(PpFullResult_t);
}

PP_CACHE_ALIGNED void PpNoisy_test(void){
    asm volatile(".align 9\n nop \n .align 9");
}

PP_CACHE_ALIGNED void PpInfo_probe(void){
    printf("Probe_func="STRINGIFY(PP_PROBE_FUNCTION)"\n");
}

