
#ifdef MODULE
//timing config in module
#define PP_TIMING_PMUCCTNR
#else
#include "linux/malloc.h"
#include "arm/mutex.h"
//timing config in linux mode
#define PP_TIMING_COUNTING_THREAD
#endif


#include "timing/config.h"
