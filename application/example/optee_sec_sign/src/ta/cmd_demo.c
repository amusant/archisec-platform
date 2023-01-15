#include <inttypes.h>

#include <tee_internal_api.h>
#include <stdlib.h>
#include <string.h>
#include <acipher_ta.h>
#include "m5_tools.h"
#include <mbedtls/pk.h>

#define BIG_N 1024
struct big_int_S
{size_t l[BIG_N];};

typedef struct big_int_S big_int_t;

void add(big_int_t* A, big_int_t* B,big_int_t* S){
	for(int i=0;i<BIG_N;i++){
		S->l[i]=A->l[i]+B->l[i];
	}
}
int bit(big_int_t* A,size_t b){
	return (A->l[b/sizeof(size_t)]&(1ull<<(b%sizeof(size_t))))?0x1:0;
}
void crypto_f(big_int_t* A, big_int_t* B,big_int_t* E){
		for(size_t i=0;i<BIG_N*sizeof(size_t);i++){
			if(bit(E,i))
				add(A,B,A);
			add(B,B,B);
	}
}


TEE_Result cmd_demo_func(void *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS])
{
	big_int_t A;
	memset(&A,0,sizeof(big_int_t));
	big_int_t B;
	big_int_t E;
	TEE_Result res=TEE_SUCCESS;
    DMSG("demo func");

	crypto_f(&A,&B,&E);

	return res;

}