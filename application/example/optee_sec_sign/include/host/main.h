//example .h file
/* OP-TEE TEE client API (built by optee_client) */
#include <tee_client_api.h>

/* For the UUID (found in the TA's h-file(s)) */
#include <acipher_ta.h>
#define _POSIX_SOURCE
#include <err.h>
#include <inttypes.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <string.h>
#include "m5_tools.h"
#include <openssl/bn.h>
#include <openssl/rsa.h>
#include <openssl/pem.h>


extern int DEMO_MODE;
extern int SEC_STORAGE_MODE;

void get_args(int argc, char *argv[], size_t *key_size, void **inbuf,
		     size_t *inbuf_len, char** keyfile);

TEEC_Result ta_sign(TEEC_Session* sess,char* inbuf,size_t inbuf_len);
TEEC_Result open_keys(TEEC_Session* sess,char* keyfile);
TEEC_Result ta_demo(TEEC_Session* sess);
TEEC_Result gen_keys(TEEC_Session* sess,size_t key_size);
TEEC_Result ta_store(TEEC_Session* sess);

//ta_tools.c
void teec_err(TEEC_Result res, uint32_t eo, const char *str);