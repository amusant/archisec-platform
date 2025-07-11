
#include "host/main.h"
TEEC_Result gen_keys(TEEC_Session* sess,size_t key_size){
	TEEC_Operation op;
	TEEC_Result res;
	uint32_t eo;
	memset(&op, 0, sizeof(op));
	op.paramTypes = TEEC_PARAM_TYPES(TEEC_VALUE_INPUT, TEEC_NONE,
					 TEEC_NONE, TEEC_NONE);
	op.params[0].value.a = TA_RSA_KEY_SLOT;
	op.params[1].value.a = key_size;
	printf("Generating keys inside the TA\n");
	res = TEEC_InvokeCommand(sess, TA_ACIPHER_CMD_GEN_KEY, &op, &eo);
	if (res){
		teec_err(res, eo, "TEEC_InvokeCommand(TA_ACIPHER_CMD_GEN_KEY)");
		return res;
	}
	printf("keys generated\n");
	return res;		
}