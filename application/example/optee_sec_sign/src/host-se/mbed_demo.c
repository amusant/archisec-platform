#include <mbedtls/rsa.h>
#include <stdlib.h>
#include <string.h>
#include <mbedtls/pk.h>
#include <stdio.h>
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
    //mbedtls_rsa_context *rsa = mbedtls_pk_rsa(pk);
    //ret = mbedtls_rsa_export(rsa, &N, &P, &Q, &D, &E);
    //printf("export mpi success succes=%x\n",ret);
    //ret=mbedtls_rsa_import(ctx,&N, &P, &Q, &D, &E);
    //printf("import mpi success succes=%x\n",ret);
    //ret=mbedtls_rsa_complete(ctx);
    //printf("auto complete success succes=%x\n",ret);
    //mbedtls_pk_free(&pk);
    //mbedtls_mpi_free(&N); mbedtls_mpi_free(&P); mbedtls_mpi_free(&Q);
    //mbedtls_mpi_free(&D); mbedtls_mpi_free(&E); mbedtls_mpi_free(&DP);
    //mbedtls_mpi_free(&DQ); mbedtls_mpi_free(&QP);
    /*int res;
    /*FILE* priv_file=fopen(key_file,"r");
    /*RSA* rsa_priv = PEM_read_RSAPrivateKey(priv_file, NULL, NULL, NULL);
    /*printf("file_read:%li>%li\n",(size_t)priv_file,(size_t)rsa_priv);
    /*const BIGNUM* mod_bn=NULL,*priv_bn=NULL,*pub_bn=NULL;
    /*fclose(priv_file);
	/*e is public,d is private
	/*RSA_get0_key(rsa_priv, &mod_bn,&pub_bn,&priv_bn);
	/*size_t modulus_size=BN_num_bytes(mod_bn);
	/*size_t public_size=BN_num_bytes(pub_bn);
	/*size_t private_size=BN_num_bytes(priv_bn);
	/*printf("keys_extracted:\n") ;
	/*printf("mod_bn=%li,private_bn=%li,public_bn=%li\n",(size_t)mod_bn,(size_t)priv_bn,(size_t)pub_bn);
	/*printf("mod_size=%li,private_size=%li,public_size=%li\n",modulus_size,private_size,public_size);
	/*char* modulus= malloc(modulus_size+1);
	/*char* public_key=malloc(public_size+1);
	/*char* private_key= malloc(private_size+1);
	/*BN_bn2bin(mod_bn, (unsigned char *)modulus);
	/*BN_bn2bin(pub_bn, (unsigned char *)public_key);
	/*BN_bn2bin(priv_bn, (unsigned char *)private_key);
	/*modulus[modulus_size]=0;
	/*public_key[public_size]=0;
	/*private_key[private_size]=0;
    /*res=mbedtls_rsa_import_raw(
    /*    ctx,modulus,modulus_size,
    /*    NULL,NULL,//P
    /*    NULL,NULL,//Q
    /*    private_key,private_size,
    /*    public_key,public_size
    /*    );
    /*printf("load key succes=%x\n");*/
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
    printf("res=%lx\n",-res);
    res=mbedtls_rsa_pkcs1_decrypt( ctx, f_rngd, NULL, MBEDTLS_RSA_PRIVATE,
                                   &out_rsa_plaintext_len,rsa_ciphertext,
                                   out_rsa_plaintext,PT_LEN); 
    printf("res=%lx\n",-res);
    return;
}