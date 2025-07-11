#include <mbedtls/rsa.h>
#include <stdlib.h>
#include <string.h>
#include <mbedtls/pk.h>
#include <stdio.h>
#include <signal.h>
#define MBEDTLS_PK_PARSE_C 
#define MBEDTLS_FS_IO
int f_rngd(void *rng_state, unsigned char *output,
			size_t len){
                for(int i=0;i<len;i++){
                    output[i]=1;
                }
    return 0;
}

#define KEY_LEN 128
#define PT_LEN 24
#define RSA_PT  "\xAA\xBB\xCC\x03\x02\x01\x00\xFF\xFF\xFF\xFF\xFF" \
                "\x11\x22\x33\x0A\x0B\x0C\xCC\xDD\xDD\xDD\xDD\xDD"

void mempool_free(struct mempool *pool, void *ptr){
    free(ptr);
}


void *mempool_calloc(struct mempool *pool, size_t nmemb, size_t size){
    return calloc(nmemb,size);
}
void *mempool_alloc(struct mempool *pool, size_t size){
    return malloc(size);
}
void load_key( mbedtls_pk_context* pk,char* key_file){
    int ret;
    mbedtls_mpi N, P, Q, D, E, DP, DQ, QP;
    mbedtls_mpi_init(&N); mbedtls_mpi_init(&P); mbedtls_mpi_init(&Q);
    mbedtls_mpi_init(&D); mbedtls_mpi_init(&E); mbedtls_mpi_init(&DP);
    mbedtls_mpi_init(&DQ); mbedtls_mpi_init(&QP);
    printf("opening file:%s\n",key_file);
    FILE* priv_file=fopen(key_file,"r");
    int priv_len;
    if(priv_file==NULL){
        printf("fail opening file:%s\n",key_file);
    }
    fseek( priv_file, 0, SEEK_END );
    
    fgetpos(priv_file,&priv_len);
    priv_len+=1;
    rewind(priv_file);
    char* priv_buff=calloc(1,priv_len);
    fread(priv_buff,1,priv_len,priv_file);
    fclose(priv_file);
    ret =mbedtls_pk_parse_key(pk, priv_buff,priv_len, NULL,0);

    printf("load key succes=%x\n",ret);
}
void mbed_demo(char* key_file){

    int res;
    unsigned char rsa_ciphertext[KEY_LEN];
    unsigned char rsa_decrypted[PT_LEN];
    unsigned char rsa_plaintext[PT_LEN];
    unsigned char out_rsa_plaintext[PT_LEN];
    unsigned out_rsa_plaintext_len;
    mbedtls_pk_context pk;
    mbedtls_pk_init(&pk);
    //mbedtls_rsa_gen_key(&ctx,f_rngd,NULL,1024,127);
    load_key(&pk,key_file);
    mbedtls_rsa_context *ctx = mbedtls_pk_rsa(pk);
    memcpy( rsa_plaintext, RSA_PT, PT_LEN );
    res=mbedtls_rsa_pkcs1_encrypt( ctx, f_rngd, NULL, MBEDTLS_RSA_PUBLIC,
                                   PT_LEN, rsa_plaintext,
                                   rsa_ciphertext ); 
    printf("mbedtls_rsa_pkcs1_encrypt=-%lx\n",-res);
    kill(101,SIGUSR1);
    res=mbedtls_rsa_pkcs1_decrypt( ctx, f_rngd, NULL, MBEDTLS_RSA_PRIVATE,
                                   &out_rsa_plaintext_len,rsa_ciphertext,
                                   out_rsa_plaintext,PT_LEN); 
    printf("mbedtls_rsa_pkcs1_decrypt=-%lx\n",-res);
    kill(101,SIGUSR2);
    return;
}