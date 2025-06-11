
#ifndef THREAD_COUNTER_H
#define THREAD_COUNTER_H
#include "../define.h"
#include <pthread.h>
extern uint64_t* perfc_counter;
void thread_perfc_init(void);

PP_INLINE uint64_t 
thread_perfc_get(void){
    return *perfc_counter;
}

void thread_perfc_reset(void);
void thread_perfc_close(void);
inline void timer_load_thread_perfc(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "LDR x17,=perfc_counter\n"
        "DSB SY\n"
        "ISB\n"
        "LDR x15,[x17]\n"
        "ISB\n"
        "LDR x16,[%[addr]]\n"
        "DSB SY\nISB\n"
        "LDR x15,[x17]\n"
        "ISB\n"
        "STP x15,X16,[%[start]]\n"//assume start is next to end
        ::[addr]"r"(addr),[start]"r"(start): "x15","x16","x17");
}
#endif