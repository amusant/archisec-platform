#include "host/host_ta_session.h"
void print_buffer(char* b, size_t size);
void print_buffer(char* b, size_t size){
	EMSG("print buffer@%lx>s=%li",(size_t)b,size);
	for(size_t i=0;i<size;i++){
		EMSG("\ts[%li]=%x",i,b[i]);
	}
}
TEE_Result cmd_load_priv_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS]);

TEE_Result cmd_load_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS])
{

	TEE_Result res;
	TEE_ObjectHandle key;
	const uint32_t key_type = TEE_TYPE_RSA_KEYPAIR;
	const uint32_t exp_pt = TEE_PARAM_TYPES(
						TEE_PARAM_TYPE_VALUE_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT
						);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;

	

	uint32_t k_slot=params[0].value.a;
	uint32_t key_size=params[0].value.b;
	del_key_slot(state,k_slot);
	struct key_slot_s* slot_ptr= get_key_slot(state,k_slot,key_type,key_size);

	char* pub_buf=params[1].memref.buffer;
	size_t pub_size=params[1].memref.size;
	char* priv_buf=params[2].memref.buffer;
	size_t priv_size=params[2].memref.size;
	char* mod_buf=params[3].memref.buffer;
	size_t mod_size=params[3].memref.size;

	EMSG("receiving key:%li",(size_t)key_size);
	//EMSG("private buffer");
	//print_buffer(priv_buf,priv_size);
	//EMSG("public buffer");
	//print_buffer(pub_buf,pub_size);
	//EMSG("mod buffer");
	//print_buffer(mod_buf,mod_size);
	
	TEE_Attribute* modulus=&slot_ptr->key_attr[0];
	TEE_Attribute* pub=&slot_ptr->key_attr[1];
	TEE_Attribute* priv=&slot_ptr->key_attr[2];
	
	//3 attr filled
	TEE_InitRefAttribute(modulus,TEE_ATTR_RSA_MODULUS,mod_buf,mod_size);
	TEE_InitRefAttribute(pub,TEE_ATTR_RSA_PUBLIC_EXPONENT ,pub_buf,pub_size);
	TEE_InitRefAttribute(priv,TEE_ATTR_RSA_PRIVATE_EXPONENT ,priv_buf,priv_size);
	slot_ptr->attr_filled=3;

	//populate key
	transfer_attr_to_key(state,k_slot);

	return TEE_SUCCESS;
	
}


TEE_Result cmd_load_priv_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS])
{
	TEE_Result res;
	TEE_ObjectHandle key;
	const uint32_t key_type = TEE_TYPE_RSA_KEYPAIR;
	const uint32_t exp_pt = TEE_PARAM_TYPES(
						TEE_PARAM_TYPE_VALUE_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_NONE);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;

	

	int32_t k_slot=params[0].value.a;
	uint32_t key_size=params[0].value.b;
	char* priv_buf=params[1].memref.buffer;
	size_t priv_size=params[1].memref.size;
	char* mod_buf=params[2].memref.buffer;
	size_t mod_size=params[2].memref.size;

	EMSG("receiving key:%li",(size_t)key_size);

	del_key_slot(state,k_slot);
	struct key_slot_s* slot_ptr= get_key_slot(state,k_slot,key_type,key_size);
	TEE_Attribute* modulus=&slot_ptr->key_attr[0];
	TEE_Attribute* pub=&slot_ptr->key_attr[1];
	TEE_Attribute* priv=&slot_ptr->key_attr[2];


	//TEE_BigIntConvertFromOctetString
	TEE_InitRefAttribute(modulus,TEE_ATTR_RSA_MODULUS,mod_buf,mod_size);
	TEE_InitRefAttribute(priv,TEE_ATTR_RSA_PRIVATE_EXPONENT ,priv_buf,priv_size);
	slot_ptr->attr_filled=2;


	//populate key
	transfer_attr_to_key(state,k_slot);

	return TEE_SUCCESS;
	
}
