#include "host/main.h"
TEEC_Result open_keys(TEEC_Session* sess,char* keyfile){
	TEEC_Operation op;
	TEEC_Result res;
	uint32_t eo;
	memset(&op, 0, sizeof(op));
	printf("Loading Keys from %s\n",keyfile);
	FILE* priv_file=fopen(keyfile,"r");
	RSA* rsa_priv = PEM_read_RSAPrivateKey(priv_file, NULL, NULL, NULL);
	printf("file_read:%li>%li\n",(size_t)priv_file,(size_t)rsa_priv);

	//printf("RSA_check_key:%li\n"RSA_check_key(rsa));
	fclose(priv_file);
	const BIGNUM* mod_bn=NULL,*priv_bn=NULL,*pub_bn=NULL;
	//e is public,d is private
	RSA_get0_key(rsa_priv, &mod_bn,&pub_bn,&priv_bn);
	size_t modulus_size=BN_num_bytes(mod_bn);
	size_t public_size=BN_num_bytes(pub_bn);
	size_t private_size=BN_num_bytes(priv_bn);
	printf("keys_extracted:\n") ;
	printf("mod_bn=%li,private_bn=%li,public_bn=%li\n",(size_t)mod_bn,(size_t)priv_bn,(size_t)pub_bn);
	printf("mod_size=%li,private_size=%li,public_size=%li\n",modulus_size,private_size,public_size);
	char* modulus= malloc(modulus_size+1);
	char* public_key=malloc(public_size+1);
	char* private_key= malloc(private_size+1);
	BN_bn2bin(mod_bn, (unsigned char *)modulus);
	BN_bn2bin(pub_bn, (unsigned char *)public_key);
	BN_bn2bin(priv_bn, (unsigned char *)private_key);
	modulus[modulus_size]=0;
	public_key[public_size]=0;
	private_key[private_size]=0;
	printf("Passing keys to the TA\n");
	op.paramTypes = TEEC_PARAM_TYPES(TEEC_MEMREF_TEMP_INPUT,TEEC_MEMREF_TEMP_INPUT,
					 TEEC_MEMREF_TEMP_INPUT, TEEC_NONE);
	op.params[0].tmpref.buffer=public_key;
	op.params[0].tmpref.size=public_size;
	op.params[1].tmpref.buffer=private_key;
	op.params[1].tmpref.size=private_size;
	op.params[2].tmpref.buffer=modulus;
	op.params[2].tmpref.size=modulus_size;
	res = TEEC_InvokeCommand(sess, TA_ACIPHER_CMD_LOAD_KEY, &op, &eo);
	if (res){
		teec_err(res, eo, "TEEC_InvokeCommand(TA_ACIPHER_CMD_LOAD_KEY)");
		return res;
	}
	printf("keys loaded\n");
	return res;	
		 
}