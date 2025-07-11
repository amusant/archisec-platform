#include "host_ta_session.h"

void print_buffer(char* b, size_t size){
	EMSG("print buffer@%x>s=%li",(size_t)b,size);
	for(size_t i=0;i<size;i++){
		EMSG("\ts[%li]=%x",i,b[i]);
	}
}


TEE_Result cmd_load_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS])
{

	TEE_Result res;
	uint32_t key_size;
	TEE_ObjectHandle key;
	const uint32_t key_type = TEE_TYPE_RSA_KEYPAIR;
	const uint32_t exp_pt = TEE_PARAM_TYPES(TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_NONE);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;

	

	
	char* pub_buf=params[0].memref.buffer;
	size_t pub_size=params[0].memref.size;
	char* priv_buf=params[1].memref.buffer;
	size_t priv_size=params[1].memref.size;
	char* mod_buf=params[2].memref.buffer;
	size_t mod_size=params[2].memref.size;
	key_size=mod_size*8;
	EMSG("receiving key:%li",(size_t)key_size);
	//EMSG("private buffer");
	//print_buffer(priv_buf,priv_size);
	//EMSG("public buffer");
	//print_buffer(pub_buf,pub_size);
	//EMSG("mod buffer");
	//print_buffer(mod_buf,mod_size);
	
	TEE_Attribute  rsa_pair_attr[3];
	TEE_Attribute* modulus=&rsa_pair_attr[0];
	TEE_Attribute* pub=&rsa_pair_attr[1];
	TEE_Attribute* priv=&rsa_pair_attr[2];
	//key_size=mbedtls_mpi_bitlen(&pk_pair->E);

	res = TEE_AllocateTransientObject(key_type, key_size, &key);
	if (res) {
		EMSG("TEE_AllocateTransientObject(%#" PRIx32 ", %" PRId32 "): %#" PRIx32, key_type, key_size, res);
		return res;
	}
	TEE_BigInt* priv_BI,public_BI,modulus_BI;
	//priv_BI=TEE_Malloc(TEE_BigIntSizeInU32(key_size) * sizeof(TEE_BigInt),TEE_MALLOC_NO_FILL | TEE_MALLOC_NO_SHARE);
	//public_BI=TEE_Malloc(TEE_BigIntSizeInU32(key_size) * sizeof(TEE_BigInt),TEE_MALLOC_NO_FILL | TEE_MALLOC_NO_SHARE);
	//modulus_BI=TEE_Malloc(TEE_BigIntSizeInU32(key_size) * sizeof(TEE_BigInt),TEE_MALLOC_NO_FILL | TEE_MALLOC_NO_SHARE);
	//TEE_BigIntInit(

	//TEE_BigIntConvertFromOctetString
	TEE_InitRefAttribute(modulus,TEE_ATTR_RSA_MODULUS,mod_buf,mod_size);
	TEE_InitRefAttribute(pub,TEE_ATTR_RSA_PUBLIC_EXPONENT ,pub_buf,pub_size);
	TEE_InitRefAttribute(priv,TEE_ATTR_RSA_PRIVATE_EXPONENT ,priv_buf,priv_size);
	//populate modulus
	
	res = TEE_PopulateTransientObject(key, rsa_pair_attr,3);
	if (res) {
		EMSG("TEE_PopulateTransientObject(): %#", res);
		TEE_FreeTransientObject(key);
		return res;
	}

	TEE_FreeTransientObject(state->key);
	state->key = key;
	return TEE_SUCCESS;
	
}

static TEE_Result cmd_load_priv_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS])
{
	TEE_Result res;
	uint32_t key_size;
	TEE_ObjectHandle key;
	const uint32_t key_type = TEE_TYPE_RSA_KEYPAIR;
	const uint32_t exp_pt = TEE_PARAM_TYPES(TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_NONE,
						TEE_PARAM_TYPE_NONE);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;

	

	
	char* priv_buf=params[0].memref.buffer;
	size_t priv_size=params[0].memref.size;
	char* mod_buf=params[1].memref.buffer;
	size_t mod_size=params[1].memref.size;
	key_size=mod_size*8;
	EMSG("receiving key:%li",(size_t)key_size);
	//EMSG("private buffer");
	//print_buffer(priv_buf,priv_size);
	//EMSG("public buffer");
	//print_buffer(pub_buf,pub_size);
	//EMSG("mod buffer");
	//print_buffer(mod_buf,mod_size);
	
	TEE_Attribute  rsa_pair_attr[3];
	TEE_Attribute* modulus=&rsa_pair_attr[0];
	TEE_Attribute* pub=&rsa_pair_attr[1];
	TEE_Attribute* priv=&rsa_pair_attr[2];
	//key_size=mbedtls_mpi_bitlen(&pk_pair->E);

	res = TEE_AllocateTransientObject(key_type, key_size, &key);
	if (res) {
		EMSG("TEE_AllocateTransientObject(%#" PRIx32 ", %" PRId32 "): %#" PRIx32, key_type, key_size, res);
		return res;
	}
	//TEE_BigInt* priv_BI,public_BI,modulus_BI;
	//priv_BI=TEE_Malloc(TEE_BigIntSizeInU32(key_size) * sizeof(TEE_BigInt),TEE_MALLOC_NO_FILL | TEE_MALLOC_NO_SHARE);
	//public_BI=TEE_Malloc(TEE_BigIntSizeInU32(key_size) * sizeof(TEE_BigInt),TEE_MALLOC_NO_FILL | TEE_MALLOC_NO_SHARE);
	//modulus_BI=TEE_Malloc(TEE_BigIntSizeInU32(key_size) * sizeof(TEE_BigInt),TEE_MALLOC_NO_FILL | TEE_MALLOC_NO_SHARE);
	//TEE_BigIntInit(

	//TEE_BigIntConvertFromOctetString
	TEE_InitRefAttribute(modulus,TEE_ATTR_RSA_MODULUS,mod_buf,mod_size);
	TEE_InitRefAttribute(priv,TEE_ATTR_RSA_PRIVATE_EXPONENT ,priv_buf,priv_size);
	//populate modulus
	
	res = TEE_PopulateTransientObject(key, rsa_pair_attr,3);
	if (res) {
		EMSG("TEE_PopulateTransientObject(): %#", res);
		TEE_FreeTransientObject(key);
		return res;
	}

	TEE_FreeTransientObject(state->key);
	state->key = key;
	return TEE_SUCCESS;
	
}


