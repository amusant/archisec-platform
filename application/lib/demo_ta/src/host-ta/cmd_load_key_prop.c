#include "host/host_ta_session.h"
#include "string.h"
#include <stdlib.h>
void print_buffer(char* b, size_t size);

TEE_Result cmd_load_key_prop(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS])
{
	TEE_Result res;
	uint32_t key_type,k_slot,key_size,tee_key_attribute;
	const uint32_t exp_pt = TEE_PARAM_TYPES(TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_VALUE_INPUT,
						TEE_PARAM_TYPE_VALUE_INPUT,
						TEE_PARAM_TYPE_NONE);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;

	//handling buffer
	size_t key_p_size=params[0].memref.size;
	char* key_p=malloc(key_p_size);
	memcpy(key_p,params[0].memref.buffer,key_p_size);
	
	//Other parmas
	k_slot =params[1].value.a;
	key_type=params[1].value.b;
	key_size=params[2].value.a;
	tee_key_attribute=params[2].value.b;


	EMSG("receiving key:%li attr:0x%x",(size_t)key_size,tee_key_attribute);
	EMSG("buff :%lx size:0x%i",(size_t)key_p,key_p_size);

	//key_size=mbedtls_mpi_bitlen(&pk_pair->E);
    struct key_slot_s* slot_ptr= get_key_slot(state,k_slot,key_type,key_size);
	EMSG("key_handle:%li",(size_t)slot_ptr->key);
	TEE_InitRefAttribute(&slot_ptr->key_attr[slot_ptr->attr_filled],
    tee_key_attribute,key_p,key_p_size);
    slot_ptr->attr_filled++;
    if(key_type==TEE_TYPE_RSA_KEYPAIR && slot_ptr->attr_filled>=8){
	   transfer_attr_to_key(state,k_slot);
    }else if (key_type==TEE_TYPE_AES && slot_ptr->attr_filled==1){
		transfer_attr_to_key(state,k_slot);
	}
	return TEE_SUCCESS;
	
}
