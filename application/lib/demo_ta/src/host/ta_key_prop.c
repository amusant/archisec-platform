#include "host/main.h"
#include <stdio.h>
#include <string.h>
TEEC_Result send_key_prop(TEEC_Session* sess,
	const char* prop_ptr,size_t prop_size,uint32_t prop,uint32_t key_slot,
		uint32_t key_type, uint32_t key_size){
		uint32_t eo;
	
	TEEC_Operation op;
	memset(&op, 0, sizeof(op));
	TEEC_Result res;
	op.paramTypes = TEEC_PARAM_TYPES(TEEC_MEMREF_TEMP_INPUT,TEEC_VALUE_INPUT,
					 TEEC_VALUE_INPUT, TEEC_NONE);
	char* buff= malloc(prop_size+1);
	memcpy(buff,prop_ptr,prop_size);
	buff[prop_size]=0;
	op.params[0].tmpref.buffer=buff;
	op.params[0].tmpref.size=prop_size;
	op.params[1].value.a=key_slot;//slot
	op.params[1].value.b=key_type;//key_type
	op.params[2].value.a=key_size;
	op.params[2].value.b=prop;
;
	res = TEEC_InvokeCommand(sess, TA_ACIPHER_CMD_LOAD_KEY_PROP, &op, &eo);
	if (res){
		teec_err(res, eo, "TEEC_InvokeCommand(TA_ACIPHER_CMD_LOAD_KEY_PROP)");
		return res;
	}
	free(buff);
	return TEEC_SUCCESS;
}
