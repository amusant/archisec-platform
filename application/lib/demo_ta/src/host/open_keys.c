#include "host/main.h"
#include <stdio.h>
TEEC_Result open_keys_priv(TEEC_Session* sess,char* keyfile){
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
	op.paramTypes = TEEC_PARAM_TYPES(
					TEEC_VALUE_INPUT,
					TEEC_MEMREF_TEMP_INPUT,TEEC_MEMREF_TEMP_INPUT,
					 TEEC_MEMREF_TEMP_INPUT);
	op.params[0].value.a=TA_RSA_KEY_SLOT;//
	op.params[0].value.b=BN_num_bytes(mod_bn)*8;//key_size
	op.params[1].tmpref.size=public_size;				 
	op.params[1].tmpref.buffer=public_key;
	op.params[1].tmpref.size=public_size;
	op.params[2].tmpref.buffer=private_key;
	op.params[2].tmpref.size=private_size;
	op.params[3].tmpref.buffer=modulus;
	op.params[3].tmpref.size=modulus_size;
	res = TEEC_InvokeCommand(sess, TA_ACIPHER_CMD_LOAD_KEY, &op, &eo);
	if (res){
		teec_err(res, eo, "TEEC_InvokeCommand(TA_ACIPHER_CMD_LOAD_KEY)");
		return res;
	}
	printf("keys loaded\n");
	return res;	
		 
}

TEEC_Result send_key_bn_prop(TEEC_Session* sess,
	const BIGNUM* bn,uint32_t prop,uint32_t key_slot,
		uint32_t key_type, uint32_t key_size){
	size_t buff_size=BN_num_bytes(bn);
	char* buff= malloc(buff_size+1);
	BN_bn2bin(bn, (unsigned char *)buff);
	return send_key_prop(sess,buff,buff_size,prop,
	key_slot,key_type,key_size);
}



#define TEE_TYPE_AES                        0xA0000010
#define TEE_TYPE_RSA_PUBLIC_KEY             0xA0000030
#define TEE_TYPE_RSA_KEYPAIR                0xA1000030

#define TEE_ATTR_RSA_MODULUS                0xD0000130
#define TEE_ATTR_RSA_PUBLIC_EXPONENT        0xD0000230
#define TEE_ATTR_RSA_PRIVATE_EXPONENT       0xC0000330
#define TEE_ATTR_RSA_PRIME1                 0xC0000430
#define TEE_ATTR_RSA_PRIME2                 0xC0000530
#define TEE_ATTR_RSA_EXPONENT1              0xC0000630
#define TEE_ATTR_RSA_EXPONENT2              0xC0000730
#define TEE_ATTR_RSA_COEFFICIENT            0xC0000830

TEEC_Result open_keys_crt(TEEC_Session* sess,char* keyfile){

	TEEC_Result res;
	uint32_t eo;
	printf("Loading Keys from %s\n",keyfile);
	FILE* priv_file=fopen(keyfile,"r");
	RSA* rsa_priv = PEM_read_RSAPrivateKey(priv_file, NULL, NULL, NULL);
	printf("file_read:%li>%li\n",(size_t)priv_file,(size_t)rsa_priv);

	//printf("RSA_check_key:%li\n"RSA_check_key(rsa));
	fclose(priv_file);
	const BIGNUM* mod_bn=NULL,*priv_bn=NULL,*pub_bn=NULL;
	BIGNUM* p_bn=NULL,*q_bn=NULL;
	BIGNUM* dp_bn=NULL,*dq_bn=NULL,*iqmp_bn=NULL;
	//e is public,d is private
	size_t key_size=RSA_size(rsa_priv)*8;
	RSA_get0_key(rsa_priv, &mod_bn,&pub_bn,&priv_bn);
	p_bn=RSA_get0_p(rsa_priv);
	q_bn=RSA_get0_q(rsa_priv);
	dp_bn=RSA_get0_dmp1(rsa_priv);
	dq_bn=RSA_get0_dmq1(rsa_priv);
	iqmp_bn=RSA_get0_iqmp(rsa_priv);


	printf("Passing keys to the TA\n");

	res = send_key_bn_prop(sess,mod_bn,TEE_ATTR_RSA_MODULUS,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}
	res = send_key_bn_prop(sess,pub_bn,TEE_ATTR_RSA_PUBLIC_EXPONENT,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}
	res = send_key_bn_prop(sess,priv_bn,TEE_ATTR_RSA_PRIVATE_EXPONENT,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}

	res = send_key_bn_prop(sess,p_bn,TEE_ATTR_RSA_PRIME1,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}
	res = send_key_bn_prop(sess,q_bn,TEE_ATTR_RSA_PRIME2,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}
	res = send_key_bn_prop(sess,dp_bn,TEE_ATTR_RSA_EXPONENT1,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}
	res = send_key_bn_prop(sess,dq_bn,TEE_ATTR_RSA_EXPONENT2,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}
	res = send_key_bn_prop(sess,iqmp_bn,TEE_ATTR_RSA_COEFFICIENT,
		TA_RSA_KEY_SLOT,TEE_TYPE_RSA_KEYPAIR,key_size);
	if (res){
		return res;
	}
	printf("keys loaded\n");
	return res;	 
}

