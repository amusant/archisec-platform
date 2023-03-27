#include <stdint.h>
#include <stddef.h>
#define  asm __asm
#include "timing.h"
#include <stdio.h>
#include <unistd.h> /* pread, sysconf */
#include <fcntl.h> 
#pragma once
typedef uint32_t bsize_t;//-> sign error if casted to size_t
typedef uint64_t PpTime_t ;
typedef size_t PpAddr_t;
typedef enum PpBool_E {
    PP_FALSE=0,
    PP_TRUE=0XFFFFFFFFFFFFFFFF
} PpBool_t;

#define PP_CACHE_ALIGNED __attribute__((aligned (16384)))
#define PP_CACHE_ALIGNED2 __attribute__((aligned (8192)))
#define PP_REALIGNING_SKIP __asm("b 1f\n .align 14\n 1:");

int virt_to_phys_user(uintptr_t *paddr, pid_t pid, uintptr_t vaddr);
inline size_t ppVirt_to_Phys(void* addr){
    uintptr_t phy=-1;
    if(virt_to_phys_user(&phy,getpid(),(uintptr_t)addr)!=0)
        printf("address translation failure : %lx\n",(size_t)addr);
    return phy;
}