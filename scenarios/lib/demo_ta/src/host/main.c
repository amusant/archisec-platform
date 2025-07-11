// SPDX-License-Identifier: BSD-2-Clause
/*
 * Copyright (c) 2018, Linaro Limited
 */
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

#include "host/main.h"


int DEMO_MODE=0;
int CRT_MODE=0;
int AES_MODE=0;


int main(int argc, char *argv[])
{
	TEEC_Result res;
	uint32_t eo;
	TEEC_Context ctx;
	TEEC_Session sess;

	size_t key_size=1024;
	void *inbuf;
	char* keyfile;
	size_t inbuf_len;
	const TEEC_UUID uuid = TA_ACIPHER_UUID;
	
	get_args(argc, argv, &key_size, &inbuf, &inbuf_len,&keyfile);
	printf("launching the Host application with:\n");
	//printf("key_size:%li\n",key_size);
	printf("message(%li):",inbuf_len);
	for(size_t i=0;i<inbuf_len;i++)
		printf("%c",((char*)inbuf)[i]);
	printf("\n");
	res = TEEC_InitializeContext(NULL, &ctx);
	if (res)
		errx(1, "TEEC_InitializeContext(NULL, x): %#" PRIx32, res);
	printf("Opening session\n");
	res = TEEC_OpenSession(&ctx, &sess, &uuid, TEEC_LOGIN_PUBLIC, NULL,
			       NULL, &eo);
	if (res)
		teec_err(res, eo, "TEEC_OpenSession(TEEC_LOGIN_PUBLIC)");
	//Session intialized
	
	if(DEMO_MODE){//DEMO function
		ta_demo(&sess);
	}else if(AES_MODE){
		ta_aes(&sess,AES_MODE,inbuf,inbuf_len);
	}else if(CRT_MODE){
		open_keys_crt(&sess,keyfile);
		ta_sign(&sess,inbuf,inbuf_len);
	}else{
		open_keys_priv(&sess,keyfile);
		ta_sign(&sess,inbuf,inbuf_len);
	}
	TEEC_CloseSession(&sess);
	return 0;
}
