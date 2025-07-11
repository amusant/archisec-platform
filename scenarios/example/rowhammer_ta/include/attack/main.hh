


#include <array>
#include <gem5/m5ops.h>
#include "timing.h"
#include <inttypes.h>
#include <tee_client_api.h>
#include <attack_ta.h>

//notifies the victim has entered the critical part
extern volatile bool USR_READY;

//notifies that the victim has finished
extern volatile bool USR_FINISH;