// SPDX-License-Identifier: BSD-2-Clause
/*
 * Copyright (c) 2018, Linaro Limited
 */


#include <host/acipher_ta.h>
#include "host/m5_tools.h"
#include <mbedtls/pk.h>
#include "host/host_ta_session.h"


TEE_Result TA_CreateEntryPoint(void)
{
	/* Nothing to do */
	return TEE_SUCCESS;
}

void TA_DestroyEntryPoint(void)
{
	/* Nothing to do */
}

TEE_Result TA_OpenSessionEntryPoint(uint32_t __unused param_types,
					TEE_Param __unused params[4],
					void **session)
{
	struct acipher *state;

	/*
	 * Allocate and init state for the session.
	 */
	state = TEE_Malloc(sizeof(*state), 0);
	if (!state)
		return TEE_ERROR_OUT_OF_MEMORY;
	for (int i=0;i<KEY_SLOT_COUNT;i++)
		state->key_slots[i].key = TEE_HANDLE_NULL;
		

	*session = state;

	return TEE_SUCCESS;
}

void TA_CloseSessionEntryPoint(void *session)
{
	struct acipher *state = session;
		for (int i=0;i<KEY_SLOT_COUNT;i++)
			TEE_FreeTransientObject(state->key_slots[i].key);
	TEE_Free(state);
}


TEE_Result TA_InvokeCommandEntryPoint(void *session, uint32_t cmd,
				      uint32_t param_types,
				      TEE_Param params[TEE_NUM_PARAMS])
{
	switch (cmd) {
	case TA_ACIPHER_CMD_GEN_KEY:
		return cmd_gen_key(session, param_types, params);
	case TA_ACIPHER_CMD_ENCRYPT:
		return cmd_enc(session, param_types, params);
	case TA_ACIPHER_CMD_LOAD_KEY:
		return cmd_load_key(session, param_types, params);
	case TA_ACIPHER_CMD_LOAD_KEY_PROP:
		return cmd_load_key_prop(session, param_types, params);
	case TA_ACIPHER_CMD_DEMO_FUNC:
		return cmd_demo_func(session, param_types, params);
	case TA_SECURE_STORAGE_CMD_WRITE_RAW:
		return create_raw_object(param_types, params);
	case TA_SECURE_STORAGE_CMD_READ_RAW:
		return read_raw_object(param_types, params);
	case TA_SECURE_STORAGE_CMD_DELETE:
		return delete_object(param_types, params);
	case TA_AES_CMD_ENCRYPT:
		return cmd_aes_crypt(session,param_types,params);
	default:
		EMSG("Command ID %#" PRIx32 " is not supported", cmd);
		return TEE_ERROR_NOT_SUPPORTED;
	}
}
