#include "../arm/timing.h"

#include "../arm/asm.h"

#include "../arm/arm_pmu.h"

#if defined(PP_TIMING_PMUCCTNR)

#define PP_TIMING_INIT arm_v8_timing_init

#define PP_TIMING_GET arm_v8_get_timing

#define PP_TIMING_START arm_v8_reset_timing

#define PP_TIMING_CLOSE arm_v8_timing_terminate

#define PP_PROBE_FUNCTION time_load_turbo

#elif defined(PP_TIMING_COUNTING_THREAD)
#include "thread.h"
#define PP_TIMING_INIT thread_perfc_init

#define PP_TIMING_GET thread_perfc_get

#define PP_TIMING_START thread_perfc_reset

#define PP_TIMING_CLOSE thread_perfc_close

#define PP_PROBE_FUNCTION timer_load_thread_perfc

#endif