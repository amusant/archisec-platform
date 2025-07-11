#include <inttypes.h>

#include <tee_internal_api.h>
#include <stdlib.h>
#include <string.h>
#include <acipher_ta.h>
#include "m5_tools.h"
#include <mbedtls/pk.h>

#define BIG_N_B (64)
#define BIG_N BIG_N_B/(sizeof(size_t)*8)
struct big_int_S
{size_t l[BIG_N];};

typedef struct big_int_S big_int_t;
void add(big_int_t* A, big_int_t* B,big_int_t* S);
int bit(big_int_t* A,size_t b);


void crypto_f(big_int_t* A, big_int_t* B,big_int_t* E,big_int_t* S,big_int_t* S2){
		memcpy(S,A,sizeof(big_int_t));
		memcpy(S2,A,sizeof(big_int_t));
		big_int_t* X=S;
		for(size_t i=0;i<BIG_N_B;i++){
			if(bit(E,i)){
				asm("bit_1:");
				add(A,B,A);
				asm("bit_1b:");
			}
			asm("bit_a:");
			add(B,B,B);
			asm("bit_ab:");
	}
}
void rand_big(big_int_t* A){
	for(int i=0;i<BIG_N;i++){
		TEE_GenerateRandom(&A->l[i],sizeof(size_t));
	}
}

int bit(big_int_t* A,size_t b){
	size_t l=b/(sizeof(size_t)*8);
	size_t off=b%(sizeof(size_t)*8);
	if(l>BIG_N){
		DMSG("Error in bit");
		TEE_Panic(TEE_ERROR_GENERIC);
	}
	return (A->l[l]&(1ull<<(off)))?0x1:0;
}

void init(big_int_t* A, big_int_t* B,big_int_t* E){
	DMSG("init");
	rand_big(A);rand_big(E);rand_big(B);
	return ;
}
void result(big_int_t* A, big_int_t* B,big_int_t* E){
	DMSG("result");
	return ;
}


void add(big_int_t* A, big_int_t* B,big_int_t* S){
	size_t carry = 0;
	for(int i=0;i<BIG_N;i++){
		S->l[i]=A->l[i]+B->l[i]+carry;
		if(S->l[i]<A->l[i] || S->l[i]<B->l[i] || 
			A->l[i]==(-1ull) || B->l[i]==(-1ull)){
			carry=1;
		}else{
			carry=0;
		}
	}
	for(int i=0;i<1000;i++){
		asm("padding:nop");
		}
	asm("end_padding:");
}




TEE_Result cmd_demo_func(void *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS])
{
	
	big_int_t* A=TEE_Malloc(sizeof(big_int_t),TEE_MALLOC_FILL_ZERO);
	big_int_t* B=TEE_Malloc(sizeof(big_int_t),TEE_MALLOC_FILL_ZERO);
	big_int_t* E=TEE_Malloc(sizeof(big_int_t),TEE_MALLOC_FILL_ZERO);
	big_int_t* S=TEE_Malloc(sizeof(big_int_t),TEE_MALLOC_FILL_ZERO);
	big_int_t* S2=TEE_Malloc(sizeof(big_int_t),TEE_MALLOC_FILL_ZERO);
	TEE_Result res=TEE_SUCCESS;
    DMSG("demo func");

	init(A,B,E);


	crypto_f(A,B,E,S,S2);

	result(A,B,E);

	return res;
}