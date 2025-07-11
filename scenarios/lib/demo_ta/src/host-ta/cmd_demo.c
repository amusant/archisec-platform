#include <inttypes.h>

#include <tee_internal_api.h>
#include <stdlib.h>
#include <string.h>
#include <host/acipher_ta.h>
#include "host/m5_tools.h"
#include <mbedtls/pk.h>
#include "host/host_ta_session.h"

#define BIG_N_B (64)
#define BIG_N BIG_N_B/(sizeof(size_t)*8)
struct big_int_S
{size_t l[BIG_N];};

typedef struct big_int_S big_int_t;
void add(big_int_t* A, big_int_t* B,big_int_t* S);
int bit(big_int_t* A,size_t b);
void crypto_f(big_int_t* A, big_int_t* B,big_int_t* E,big_int_t* S,big_int_t* S2);
void rand_big(big_int_t* A);
void init(big_int_t* A, big_int_t* B,big_int_t* E);
void result(big_int_t* A, big_int_t* B,big_int_t* E);

void crypto_f(big_int_t* A, big_int_t* B,big_int_t* E,big_int_t* S,big_int_t* S2){
		memcpy(S,A,sizeof(big_int_t));
		memcpy(S2,A,sizeof(big_int_t));
		big_int_t* X=S;
		for(size_t i=0;i<BIG_N_B;i++){
			if(bit(E,i)){
				asm("bit_1:");
				add(A,B,S);
				memcpy(B,S,sizeof(big_int_t));
				asm("bit_1b:");
			}
			asm("bit_a:");
			add(B,B,S2);
			memcpy(B,S2,sizeof(big_int_t));
			asm("bit_ab:");
	}
}
void rand_big(big_int_t* A){
	for(size_t i=0;i<BIG_N;i++){
		TEE_GenerateRandom(&A->l[i],sizeof(size_t));
	}
}

int bit(big_int_t* A,size_t b){
	return (A->l[b/(sizeof(size_t)*8)]&(1ull<<(b%(sizeof(size_t)*8))))?0x1:0;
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
	//#pragma GCC unroll 100
	for(size_t i=0;i<BIG_N;i++){
		S->l[i]=A->l[i]+B->l[i]+carry;
		if(S->l[i]<A->l[i] || S->l[i]<B->l[i] || 
			A->l[i]==(-1ull) || B->l[i]==(-1ull)){
			carry=1;
		}else{
			carry=0;
		}
	}

	asm("start_padding:");
	for(int i=0;i<10000;i++){
		asm("padding:nop");
		}
	asm("end_padding:");
}
//inline size_t elem_mul(size_t A ,size_t B, size_t* C,size_t Cin){
//	size_t U_A=0xffffffff&(A>>32);
//	size_t L_A=0xffffffff&(A>>0);
//	size_t L_B=0xffffffff&(B>>0);
//	size_t U_B=0xffffffff&(B>>32);
//
//	// / <(1<<31)\    / <(1<<31)  \ 
//	*C=(Cin+(L_A*L_B))+(L_A*U_B+L_B*U_A)<<32
//	return U_A*U_B+ (*C< (1<<31))
//}
//
//void mul(big_int_t* A, big_int_t* B,big_int_t* S){
//	size_t carry = 0;
//	for(size_t i=0;i<BIG_N;i++){
//		
//	}
//	for(int i=0;i<1000;i++){
//		asm("padding:nop");
//		}
//	asm("end_padding:");
//}

big_int_t* alloc_big_int(void){
	//return malloc(sizeof(big_int_t));
	return TEE_Malloc(sizeof(big_int_t), TEE_MALLOC_NO_FILL |  TEE_MALLOC_NO_SHARE);
}

TEE_Result cmd_demo_func(void *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS])
{
	
	big_int_t* A=alloc_big_int();
	big_int_t* B=alloc_big_int();
	big_int_t* E=alloc_big_int();
	big_int_t* S=alloc_big_int();
	big_int_t* S2=alloc_big_int();
	TEE_Result res=TEE_SUCCESS;
    DMSG("demo func");
	DMSG("A=%lx, B=%lx, E=%lx\n",(size_t)A,(size_t)B,(size_t)E);

	init(A,B,E);


	crypto_f(A,B,E,S,S2);

	result(A,B,E);

	return res;
}