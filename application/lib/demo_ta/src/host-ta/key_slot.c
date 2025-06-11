#include "host/host_ta_session.h"

struct key_slot_s* get_key_slot(struct acipher *state,uint32_t slot,
    TEE_ObjectType key_type,uint32_t key_size){
    if(slot>=KEY_SLOT_COUNT)
        return NULL;
    struct key_slot_s* slot_ptr=&state->key_slots[slot];
    if(slot_ptr->key==TEE_HANDLE_NULL){
	    TEE_Result res = TEE_AllocateTransientObject(key_type, key_size, &slot_ptr->key);
        slot_ptr->attr_filled=0;
        slot_ptr->key_size=key_size;
	    if (res) {
	    	EMSG("TEE_AllocateTransientObject(%#" PRIx32 ", %" PRId32 "): %#" PRIx32, key_type, key_size, res);
	    	return NULL;
	    }
    }
    return &state->key_slots[slot];
}
void del_key_slot(struct acipher *state,uint32_t slot){
    if(slot>=KEY_SLOT_COUNT)
            return;
    struct key_slot_s* slot_ptr=&state->key_slots[slot];  
    if(slot_ptr->key==TEE_HANDLE_NULL)
        return;
    slot_ptr->attr_filled=0;
    TEE_FreeTransientObject(slot_ptr->key);
}
void transfer_attr_to_key(struct acipher *state,uint32_t slot){
    TEE_Result res;
    if(slot>=KEY_SLOT_COUNT)
        return;
    struct key_slot_s* slot_ptr=&state->key_slots[slot];  
	EMSG("transfering attribute key_handle:%li",(size_t)slot_ptr->key);
	res = TEE_PopulateTransientObject(slot_ptr->key,slot_ptr->key_attr,slot_ptr->attr_filled);
	if (res) {
		EMSG("TEE_PopulateTransientObject(): %i", res);
		return ;
     }
}

struct key_slot_s* key_slot(struct acipher *state,uint32_t slot){
    if(slot>=KEY_SLOT_COUNT)
        return NULL;
    return &state->key_slots[slot];
}