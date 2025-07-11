#include <vector>
#include <fstream>
#include <sstream> 
#include <signal.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <err.h>
#include "attack/main.hh"


volatile bool USR_READY=false;
volatile bool USR_FINISH=false;



long long unsigned start,end;

static void user_signal1(int no){
    printf("signal received:USR1\n");
    USR_READY=true;
}
static void user_signal2(int no){
    printf("signal received:USR2\n");
    USR_FINISH=true;
}
static void teec_err(TEEC_Result res, uint32_t eo, const char *str)
{
	errx(1, "%s: %#" PRIx32 " (error origin %#" PRIx32 ")", str, res, eo);
}
int main(int argc, char* argv[]) {
    
    if(signal(SIGUSR1, user_signal1) == SIG_ERR){
        printf("signal error\n");
    }
    if(signal(SIGUSR2, user_signal2) == SIG_ERR){
        printf("signal error\n");
    }
   arm_v8_timing_init();
   printf("hello i'm an attack \n");

	TEEC_Result res;
	uint32_t eo;
	TEEC_Context ctx;
	TEEC_Session sess;
	TEEC_Operation op;
	const TEEC_UUID uuid = TA_ATTACK_UUID;
	
	printf("launching the Attack Trusted application\n");

	res = TEEC_InitializeContext(NULL, &ctx);
	if (res)
		errx(1, "TEEC_InitializeContext(NULL, x): %#" PRIx32, res);

	printf("Opening session\n");
	res = TEEC_OpenSession(&ctx, &sess, &uuid, TEEC_LOGIN_PUBLIC, NULL,
			       NULL, &eo);
	if (res)
		teec_err(res, eo, "TEEC_OpenSession(TEEC_LOGIN_PUBLIC)");
    
    //passing parameters
    memset(&op, 0, sizeof(op));
    op.paramTypes = TEEC_PARAM_TYPES(TEEC_NONE, TEEC_NONE,TEEC_NONE,TEEC_NONE);
	//op.params[0].tmpref.buffer = inbuf;
	//op.params[0].tmpref.size = inbuf_len;
	//op.params[1].tmpref.size=0;
	res = TEEC_InvokeCommand(&sess, TA_ATTACK_INIT, &op, &eo);
		if (eo != TEEC_ORIGIN_TRUSTED_APP || res != TEEC_SUCCESS)
				teec_err(res, eo, "TEEC_InvokeCommand(TA_ATTACK_INIT)");
    memset(&op, 0, sizeof(op));
	op.paramTypes = TEEC_PARAM_TYPES(TEEC_NONE, TEEC_NONE,TEEC_NONE,TEEC_NONE);
    //op.paramTypes = TEEC_PARAM_TYPES(TEEC_MEMREF_TEMP_INPUT,
	//				 TEEC_MEMREF_TEMP_OUTPUT,
	//				 TEEC_NONE, TEEC_NONE);
	//op.params[0].tmpref.buffer = inbuf;
	//op.params[0].tmpref.size = inbuf_len;
	//op.params[1].tmpref.size=0;
	res = TEEC_InvokeCommand(&sess, TA_ATTACK_START, &op, &eo);
		if (eo != TEEC_ORIGIN_TRUSTED_APP || res != TEEC_SUCCESS)
				teec_err(res, eo, "TEEC_InvokeCommand(TA_ATTACK_INIT)");
    
    memset(&op, 0, sizeof(op));
	op.paramTypes = TEEC_PARAM_TYPES(TEEC_NONE, TEEC_NONE,TEEC_NONE,TEEC_NONE);
    //op.paramTypes = TEEC_PARAM_TYPES(TEEC_MEMREF_TEMP_INPUT,
	//				 TEEC_MEMREF_TEMP_OUTPUT,
	//				 TEEC_NONE, TEEC_NONE);
	//op.params[0].tmpref.buffer = inbuf;
	//op.params[0].tmpref.size = inbuf_len;
	//op.params[1].tmpref.size=0;
	res = TEEC_InvokeCommand(&sess, TA_ATTACK_RESULT, &op, &eo);
		if (eo != TEEC_ORIGIN_TRUSTED_APP || res != TEEC_SUCCESS)
				teec_err(res, eo, "TEEC_InvokeCommand(TA_ATTACK_INIT)");
	
	
  m5_exit(0);
  return 0;
}

