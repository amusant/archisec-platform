
#include "host/main.h"
TEEC_Result ta_demo(TEEC_Session* sess){
    TEEC_Operation op;
    uint32_t eo;
    TEEC_Result res;
    printf("demo mode\n");
	signal_attack1();
	res = TEEC_InvokeCommand(sess, TA_ACIPHER_CMD_DEMO_FUNC, &op, &eo);
	if (eo != TEEC_ORIGIN_TRUSTED_APP || res != TEEC_SUCCESS)
		teec_err(res, eo, "TEEC_InvokeCommand(TA_ACIPHER_CMD_DEMO_FUNC)");
	signal_attack2();
	return 0;
}