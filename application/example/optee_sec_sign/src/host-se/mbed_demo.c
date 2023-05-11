#include <mbedtls/rsa.h>
#include <stdlib.h>
#include <string.h>

void f_rngd(void *rng_state, unsigned char *output,
			size_t len){
                for(int i=0;i<len;i++){
                    output[i]=rand();
                }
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
void mbed_demo(){
    unsigned char rsa_ciphertext[KEY_LEN];
    unsigned char rsa_decrypted[PT_LEN];
    unsigned char rsa_plaintext[PT_LEN];
    mbedtls_rsa_context ctx;
    mbedtls_rsa_init(&ctx,MBEDTLS_RSA_PKCS_V15,0);
    mbedtls_rsa_gen_key(&ctx,f_rngd,NULL,1024,127);
    memcpy( rsa_plaintext, RSA_PT, PT_LEN );
    mbedtls_rsa_pkcs1_encrypt( &ctx, f_rngd, NULL, MBEDTLS_RSA_PUBLIC,
                                   PT_LEN, rsa_plaintext,
                                   rsa_ciphertext ); 
    return;
}