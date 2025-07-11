#include <inttypes.h>

#include <tee_internal_api.h>

struct attack_ta_session{
    void * buffer;
};

TEE_Result cmd_init(void *state, uint32_t param_types,
			  TEE_Param params[TEE_NUM_PARAMS]);

TEE_Result cmd_start(void *state, uint32_t param_types,
			  TEE_Param params[TEE_NUM_PARAMS]);

TEE_Result cmd_result(void *state, uint32_t param_types,
			  TEE_Param params[TEE_NUM_PARAMS]);