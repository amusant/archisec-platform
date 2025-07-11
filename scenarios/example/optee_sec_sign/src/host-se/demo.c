#include <string.h>
#include <stdlib.h> 
#include <stdio.h>

#define BIG_N_B (64)
#define BIG_N BIG_N_B/(sizeof(size_t)*8)
#define asm __asm__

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
				asm volatile("bit_1:");
				add(A,B,A);
			}
			asm volatile("bit_a:");
			add(B,B,B);
	}
}
void rand_big(big_int_t* A){
	for(int i=0;i<BIG_N;i++){
        ((int*)&A->l[i])[0]=rand();
        ((int*)&A->l[i])[1]=rand();
	}
}

int bit(big_int_t* A,size_t b){
	return (A->l[b/(sizeof(size_t)*8)]&(1ull<<(b%(sizeof(size_t)*8))))?0x1:0;
}

void init(big_int_t* A, big_int_t* B,big_int_t* E){
	printf("init\n");
	rand_big(A);rand_big(E);rand_big(B);
	return ;
}
void result(big_int_t* A, big_int_t* B,big_int_t* E){
	printf("result\n");
    asm("nop");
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
			carry==0;
		}
	}
	//for(int i=0;i<1000;i++){
	//	asm("padding:nop");
	//	}
	//asm("end_padding:");
}


void demo_func()
{
	
	big_int_t* A=malloc(sizeof(big_int_t));
	big_int_t* B=malloc(sizeof(big_int_t));
	big_int_t* E=malloc(sizeof(big_int_t));
	big_int_t* S=malloc(sizeof(big_int_t));
	big_int_t* S2=malloc(sizeof(big_int_t));
    printf("demo func\n");

	init(A,B,E);


	crypto_f(A,B,E,S,S2);

	result(A,B,E);

	return;
}