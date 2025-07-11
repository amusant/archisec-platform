#include "host_ta_session.h"

TEE_Result cmd_enc(struct acipher *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS])
{
	TEE_Result res;
	const void *inbuf;
	uint32_t inbuf_len;
	void *outbuf;
	uint32_t outbuf_len;
	char hash[64];
	uint32_t hash_len=64;
	TEE_OperationHandle op,op_hash;
	TEE_ObjectInfo key_info;
	const uint32_t alg = TEE_ALG_RSASSA_PKCS1_V1_5_SHA1;
	const uint32_t exp_pt = TEE_PARAM_TYPES(TEE_PARAM_TYPE_MEMREF_INPUT,
						TEE_PARAM_TYPE_MEMREF_OUTPUT,
						TEE_PARAM_TYPE_NONE,
						TEE_PARAM_TYPE_NONE);

	if (pt != exp_pt)
		return TEE_ERROR_BAD_PARAMETERS;
	if (!state->key)
		return TEE_ERROR_BAD_STATE;

	res = TEE_GetObjectInfo1(state->key, &key_info);
	if (res) {
		EMSG("TEE_GetObjectInfo1: %#" PRIx32, res);
		return res;
	}

	inbuf = params[0].memref.buffer;
	inbuf_len = params[0].memref.size;
	outbuf = params[1].memref.buffer;
	outbuf_len = params[1].memref.size;
	EMSG("Signing outbuf_len:0x%x",outbuf_len);

	res = TEE_AllocateOperation(&op, alg, TEE_MODE_SIGN,
				    key_info.maxObjectSize);
	if (res) {
		EMSG("TEE_AllocateOperation(TEE_MODE_SIGN, %#" PRIx32 ", %" PRId32 "): %#" PRIx32, alg, key_info.keySize, res);
		return res;
	}
	res=TEE_AllocateOperation(&op_hash ,TEE_ALG_SHA1, TEE_MODE_DIGEST, 0);
	if (res) {
		EMSG("TEE_AllocateOperation(TEE_MODE_DIGEST, %#" PRIx32 ", %" PRId32 "): %#" PRIx32, alg, key_info.keySize, res);
		return res;
	}
	res= TEE_DigestDoFinal(op_hash, inbuf, inbuf_len, hash, &hash_len);
	

	if (res != TEE_SUCCESS) {
		EMSG("Final failed");
		return res;
	}
	res = TEE_SetOperationKey(op, state->key);
	if (res) {
		EMSG("TEE_SetOperationKey: %#" PRIx32, res);
		goto out;
	}
	if(outbuf_len>0){
	//m5_roi();//ROI IN
	res = TEE_AsymmetricSignDigest(op, NULL, 0, hash, hash_len, outbuf,
				    &outbuf_len);
	//m5_roi();//ROI OUT
	}else{
		res = TEE_AsymmetricSignDigest(op, NULL, 0, hash, hash_len, outbuf,
				    &outbuf_len);
	}
	EMSG("TEE_AsymmetricSignDigest finished");
	if (res) {
		EMSG("TEE_AsymmetricSignDigest(%" PRId32 ", %" PRId32 "): %#" PRIx32, hash_len, params[1].memref.size, res);
	}
	params[1].memref.size = outbuf_len;

out:
	TEE_FreeOperation(op);
	TEE_FreeOperation(op_hash);
	return res;

}