#include <inttypes.h>

#include <tee_internal_api.h>

//host TA session stuct
struct acipher {
	TEE_ObjectHandle key;
};

TEE_Result cmd_gen_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS]);
TEE_Result cmd_load_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS]);
TEE_Result cmd_enc(struct acipher *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS]);
TEE_Result cmd_demo_func(void *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS]);
TEE_Result delete_object(uint32_t param_types, TEE_Param params[4]);

TEE_Result create_raw_object(uint32_t param_types, TEE_Param params[4]);

TEE_Result read_raw_object(uint32_t param_types, TEE_Param params[4]);