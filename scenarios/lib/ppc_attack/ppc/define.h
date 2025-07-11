
#define PP_CACHE_ALIGNED __attribute__((aligned (0x4000)))
#define PP_CACHE_ALIGNED_(offset) __attribute__((aligned (16384)))
#define PP_CACHE_ALIGNED2 __attribute__((aligned (0x2000)))
#define PP_NOINLINE __attribute__((noinline))
#define PP_REALIGNING_SKIP __asm("b 1f\n .align 14\n 1:");
#define PP_INLINE __attribute__((always_inline)) static inline
#ifdef MODULE
//#include <stdint-gcc.h>
#include "linux/module.h"
#else
#include <stdint.h>
#include <stddef.h>
//#define  asm __asm
#include <unistd.h> /* pread, sysconf */
#include <fcntl.h>
#include <stdlib.h>
#include <stdio.h>
#include <math.h>
#include <string.h> 
#endif

#ifndef PP_DEFINE_H
#define PP_DEFINE_H


#define STRINGIFY(s) stringify_expansion(s)
#define stringify_expansion(s) #s

typedef uint32_t bsize_t;//-> sign error if casted to size_t
typedef uint64_t PpTime_t ;
typedef size_t PpAddr_t;
typedef char * PpVirtAddr_t;
typedef enum PpBool_E {
    PP_FALSE=0ul,
    PP_TRUE=0XFFFFFFFFFul
} PpBool_t;

#define PP_SUCCESS 0x00000000
#define PP_FAILURE 0xFFFF0000


#endif// PP_DEFINE_H