#include "host/host_ta_session.h"
#include "host/acipher_ta.h"
#include <stdlib.h>
#include <string.h>
TEE_Result cmd_aes_crypt(struct acipher *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS])
{
    TEE_Result res;
	const void *inbuf;
	size_t inbuf_len;
	void *outbuf;
	size_t outbuf_len;
    //Initialisation vector
    char* iv;
    size_t iv_len;

	TEE_OperationHandle op;
	TEE_ObjectInfo key_info;
	const uint32_t exp_pt = TEE_PARAM_TYPES(TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_OUTPUT,
						TEE_PARAM_TYPE_NONE,
						TEE_PARAM_TYPE_NONE);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;

	struct key_slot_s* slot_ptr= key_slot(state,TA_AES_KEY_SLOT);
	if (!slot_ptr->key)
		return TEE_ERROR_BAD_STATE;

	res = TEE_GetObjectInfo1(slot_ptr->key, &key_info);
	if (res) {
		EMSG("TEE_GetObjectInfo1: %#" PRIx32, res);
		return res;
	}

	inbuf = params[0].memref.buffer;
	inbuf_len = params[0].memref.size;
	outbuf = params[1].memref.buffer;
	outbuf_len = params[1].memref.size;
	EMSG("Signing input@%lx input_len:0x%lx",(size_t)inbuf,(size_t)inbuf_len);
    EMSG("Signing outbuf@%lx outbuf_len:0x%lx",(size_t)outbuf,(size_t)outbuf_len);

    EMSG("TEE_AllocateOperation with info %d", key_info.maxObjectSize);
	res = TEE_AllocateOperation(&op, TEE_ALG_AES_CBC_NOPAD, TEE_MODE_ENCRYPT,
				    key_info.maxObjectSize);
	if (res) {
		EMSG("TEE_AllocateOperation(TEE_ALG_AES_CBC_NOPAD, TEE_MODE_ENCRYPT, %" PRId32 "): %#" PRIx32, key_info.objectSize, res);
		goto out;
	}
    //initializing KEY first
    EMSG("TEE_SetOperationKey using slot %d",TA_AES_KEY_SLOT);
    res = TEE_SetOperationKey(op, slot_ptr->key);
	if (res) {
		EMSG("TEE_SetOperationKey: %#" PRIx32, res);
		goto out;
	}
    

    //Initialized IV
    
    iv_len=16;
    iv=malloc(iv_len);
    EMSG("TEE_CipherInit %lx,%ld",(size_t)iv,(size_t)iv_len);
    TEE_CipherInit(op,iv,iv_len);

    //adding padding
    size_t pad_len=((inbuf_len/iv_len) + (((inbuf_len%iv_len)>0)?1:0))*iv_len;
    char* pad_buff=malloc(pad_len);
    memset(pad_buff,0,pad_len);
    memcpy(pad_buff,inbuf,inbuf_len);
    //

	if(outbuf_len>0){
            EMSG("TEE_CipherDoFinal: %lx,%lx,%lx,%lx",(size_t)pad_buff, (size_t)pad_len, (size_t)outbuf,(size_t)&outbuf_len);                                      
            //m5_roi();//ROI IN
            res=TEE_CipherDoFinal(op,pad_buff,pad_len,outbuf,&outbuf_len);
            ////m5_roi();//ROI OUT
            if (res != TEE_SUCCESS) {
	    	    EMSG("Cipher final failed: %#" PRIx32, res);
	    	    goto out;
	        }
	    
	}else{
		char outbuf_tmp;
		EMSG("Transfering output len:%li,%li",inbuf_len,pad_len);                                      
        //res=TEE_CipherDoFinal(op,pad_buff,pad_len,&outbuf_tmp,&outbuf_len);
        //if (res != TEE_SUCCESS) {
	    //	    EMSG("Cipher final failed: %#" PRIx32, res);
	    //}
		res=TEE_ERROR_SHORT_BUFFER;
		outbuf_len=pad_len;
	}
	EMSG("TEE_Cipher finished");

	params[1].memref.size = outbuf_len;

out:
	TEE_FreeOperation(op);
	return res;
}