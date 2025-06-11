#include "../ppc/pp.h"

#include <stdbool.h>
#include "stdio.h"
#include "../ppc/arm/arm_pmu.h"

#define ABNORMAL 30000
#define P(i) PRIME_STRUCT.array[i] 
#define PRIME_ARRAY PRIME_STRUCT.array
#define VICTIM_COUNT PRIME_STRUCT.count

#define PRIME_PRIME(i)  if(i<VICTIM_COUNT)P(i)=PpPrime_prime_fast_worried(P(i));
#define PP_ALWAYS_INLINE __attribute__((always_inline));


extern PpTask_t* ta;
struct PRIME_STRUCT_S
  {size_t count;PpPrime_t** array;};

#define PRIME_STRUCT_DEF PP_CACHE_ALIGNED struct PRIME_STRUCT_S PRIME_STRUCT;
#define PRIME_STRUCT_DECLARE_EXTERN extern  PRIME_STRUCT_DEF;
#define PRIME_STRUCT_DECLARE PRIME_STRUCT_DEF;

PRIME_STRUCT_DECLARE_EXTERN;
//PRIME_DECLARE_EXTERN(4) 
//PRIME_DECLARE_EXTERN(5) 
//PRIME_DECLARE_EXTERN(6) 
//PRIME_DECLARE_EXTERN(7)
//PRIME_DECLARE_EXTERN(8) 
//PRIME_DECLARE_EXTERN(9) 
//PRIME_DECLARE_EXTERN(10)  