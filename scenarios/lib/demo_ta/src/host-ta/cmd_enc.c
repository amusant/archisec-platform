#include "host/host_ta_session.h"
#include "host/acipher_ta.h"
TEE_Result cmd_enc(struct acipher *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS])
{
	TEE_Result res;
	const void *inbuf;
	size_t inbuf_len;
	void *outbuf;
	size_t outbuf_len;
	char hash[64];
	size_t hash_len=64;
	TEE_OperationHandle op,op_hash;
	TEE_ObjectInfo key_info;
	const uint32_t alg = TEE_ALG_RSASSA_PKCS1_V1_5_SHA1;
	const uint32_t exp_pt = TEE_PARAM_TYPES(TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_OUTPUT,
						TEE_PARAM_TYPE_NONE,
						TEE_PARAM_TYPE_NONE);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;

	struct key_slot_s* slot_ptr= key_slot(state,TA_RSA_KEY_SLOT);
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
	EMSG("Signing outbuf@%lx outbuf_len:0x%lx",(size_t)outbuf,outbuf_len);

	res = TEE_AllocateOperation(&op, alg, TEE_MODE_SIGN,
				    key_info.maxObjectSize);
	if (res) {
		EMSG("TEE_AllocateOperation(TEE_MODE_SIGN, %#" PRIx32 ", %" PRId32 "): %#" PRIx32, alg, key_info.objectSize, res);
		return res;
	}
	res=TEE_AllocateOperation(&op_hash ,TEE_ALG_SHA1, TEE_MODE_DIGEST, 0);
	if (res) {
		EMSG("TEE_AllocateOperation(TEE_MODE_DIGEST, %#" PRIx32 ", %" PRId32 "): %#" PRIx32, alg, key_info.objectSize, res);
		return res;
	}
	res= TEE_DigestDoFinal(op_hash, inbuf, inbuf_len, hash, &hash_len);
	

	if (res != TEE_SUCCESS) {
		EMSG("Final failed");
		return res;
	}
	res = TEE_SetOperationKey(op, slot_ptr->key);
	if (res) {
		EMSG("TEE_SetOperationKey: %#" PRIx32, res);
		goto out;
	}
	if(outbuf_len>0){
	//m5_roi();//ROI IN
	char test[120];
	test[30]=2;
	res = TEE_AsymmetricSignDigest(op, NULL, 0, hash, hash_len, outbuf,
				    &outbuf_len);
	hash_len=test[30];			
	//m5_roi();//ROI OUT
	}else{
		char outbuf_tmp;
		//EMSG("TEE_AsymmetricSignDigest: %lx,%lx,%lx,%lx",(size_t)hash, (size_t)hash_len, (size_t)&outbuf_tmp,(size_t)&outbuf_len);
		//res = TEE_AsymmetricSignDigest(op, NULL, 0, hash, hash_len, &outbuf_tmp,&outbuf_len);
		outbuf_len=(slot_ptr->key_size/8);//key size is in bit
		res=TEE_ERROR_SHORT_BUFFER;
	}
	EMSG("TEE_AsymmetricSignDigest finished");
	if (res) {
		EMSG("TEE_AsymmetricSignDigest(%" PRId64 ", %" PRId64 "): %#" PRIx32, hash_len, params[1].memref.size, res);
	}
	params[1].memref.size = outbuf_len;

out:
	TEE_FreeOperation(op);
	TEE_FreeOperation(op_hash);
	return res;

}