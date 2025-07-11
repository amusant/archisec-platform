#include <inttypes.h>

#include <tee_internal_api.h>
#define KEY_SLOT_COUNT 8
//host TA session stuct

//Key slot
struct key_slot_s{
	TEE_ObjectHandle key;
	TEE_Attribute  key_attr[8];
	int attr_filled;
	size_t key_size;
};
struct acipher {
	struct key_slot_s key_slots[KEY_SLOT_COUNT];
	//TEE_ObjectHandle key;
	//TEE_Attribute  rsa_pair_attr[8];
	//int rsa_pair_attr_filled;
};

TEE_Result cmd_gen_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS]);
TEE_Result cmd_load_key(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS]);
TEE_Result cmd_enc(struct acipher *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS]);

//DEMO TA
TEE_Result cmd_demo_func(void *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS]);


//AES
TEE_Result cmd_aes_crypt(struct acipher *state, uint32_t pt,
			  TEE_Param params[TEE_NUM_PARAMS]);

//Secure storage
TEE_Result delete_object(uint32_t param_types, TEE_Param params[4]);

TEE_Result create_raw_object(uint32_t param_types, TEE_Param params[4]);

TEE_Result read_raw_object(uint32_t param_types, TEE_Param params[4]);


//Keyslots
TEE_Result cmd_load_key_prop(struct acipher *state, uint32_t pt,
			      TEE_Param params[TEE_NUM_PARAMS]);

struct key_slot_s* key_slot(struct acipher *state,uint32_t slot);
struct key_slot_s* get_key_slot(struct acipher *state,uint32_t slot,
    TEE_ObjectType key_type,uint32_t key_size);
void del_key_slot(struct acipher *state,uint32_t slot);
void transfer_attr_to_key(struct acipher *state,uint32_t slot);