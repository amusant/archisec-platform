
#include "host/main.h"
void vopti_mod(char* en);
#define TEE_ATTR_SECRET_VALUE 0xC0000000
#define TEE_TYPE_AES                        0xA0000010
TEEC_Result ta_aes(TEEC_Session* sess,size_t key_size,char* inbuf,size_t inbuf_len){
    TEEC_Operation op;
    TEEC_Result res;
    uint32_t eo;
    int n;
	memset(&op, 0, sizeof(op));
	op.paramTypes = TEEC_PARAM_TYPES(TEEC_MEMREF_TEMP_INPUT,
					 TEEC_MEMREF_TEMP_OUTPUT,
					 TEEC_NONE, TEEC_NONE);
	op.params[0].tmpref.buffer = inbuf;
	op.params[0].tmpref.size = inbuf_len;
	op.params[1].tmpref.size=0;

    //Loading keys
    printf("loading key:0xdeadbeef\n");
    size_t prop_len=key_size/8;//128, 192, or 256 bits
    char* prop_ptr=malloc(prop_len);
    memset(prop_ptr,0xdeadbeef,prop_len);
    send_key_prop(sess,prop_ptr,prop_len,TEE_ATTR_SECRET_VALUE,
        TA_AES_KEY_SLOT,TEE_TYPE_AES,key_size);
    

	printf("Calling to Prepare out buffer\n");
	res = TEEC_InvokeCommand(sess, TA_AES_CMD_ENCRYPT, &op, &eo);
	if (eo != TEEC_ORIGIN_TRUSTED_APP || res != TEEC_ERROR_SHORT_BUFFER)
		teec_err(res, eo, "TEEC_InvokeCommand(TA_AES_CMD_ENCRYPT)");

    //Allocating outbuffer
	op.params[1].tmpref.buffer = malloc(op.params[1].tmpref.size);
	if (!op.params[1].tmpref.buffer)
		err(1, "Cannot allocate out buffer of size %zu",
		    op.params[1].tmpref.size);
    

	printf("Launching hash and sign process\n");
	signal_attack1();
	vopti_mod("1");
	res = TEEC_InvokeCommand(sess, TA_AES_CMD_ENCRYPT, &op, &eo);
	if (res)
		teec_err(res, eo, "TEEC_InvokeCommand(TA_ACIPHER_CMD_ENCRYPT)");
    vopti_mod("0");
	signal_attack2();

    //Printing result
	printf("Encrypted buffer: ");
	for (n = 0; n < op.params[1].tmpref.size; n++)
		printf("%02x ", ((uint8_t *)op.params[1].tmpref.buffer)[n]);
	printf("\n");


	return res;	 
}