/* See LICENSE file for license and copyright information */

#ifndef ARM_V8_TIMING_H
#define ARM_V8_TIMING_H

#include "../define.h"

//#define asm __asm
PP_INLINE uint64_t
arm_v8_get_timing(void)
{
  uint64_t result = 0;

  asm volatile("MRS %0, PMCCNTR_EL0" : "=r" (result));

  return result;
}

void arm_v8_timing_init(void);
void arm_v8_timing_terminate(void);
void arm_v8_reset_timing(void);
#endif
