
#include <attack_ta_session.h>

TEE_Result cmd_result(void *state, uint32_t param_types,
			  TEE_Param params[TEE_NUM_PARAMS]){
    TEE_Result res;
	const uint32_t exp_pt = TEE_PARAM_TYPES(TEE_PARAM_TYPE_VALUE_INPUT,
						TEE_PARAM_TYPE_NONE,
						TEE_PARAM_TYPE_NONE,
						TEE_PARAM_TYPE_NONE);

	if (param_types != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;
	struct attack_ta_session* session= state;
	DMSG("result");
    return TEE_SUCCESS;
}