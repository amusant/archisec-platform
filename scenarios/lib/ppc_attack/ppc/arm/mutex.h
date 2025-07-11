#include "asm.h"
#include "../define.h"
#include <sched.h>
#ifndef PP_MUTEX_H
#define PP_MUTEX_H
typedef volatile struct mutex_s  {
    volatile char m;
    volatile int32_t last_owner;
} PpMutex_t;
#define PP_INIT_MUTEX   { .m = 0,.last_owner = -1 }
int sched_getcpu(void);
#define PP_GET_CPUID sched_getcpu



PP_INLINE void PpMutex_lock(PpMutex_t *mutex){
     asm volatile("DSB SY\n ISB\n ":: "r"(mutex));
	if (mutex->m) {
		if (mutex->last_owner == PP_GET_CPUID()) return;
	}
	while (_test_and_set(&mutex->m)){
		//asm volatile ("wfe\n wfe\n");//WFE make mutex 
		if(mutex->last_owner == PP_GET_CPUID())break;
	}
	mutex->last_owner = PP_GET_CPUID();
	asm volatile ("DSB SY\n ISB\n ":: "r"(&mutex->m));
}

PP_INLINE void PpMutex_unlock(PpMutex_t *mutex){
    __asm volatile ("DSB SY\n ISB\n":: "r"(mutex));
	if (mutex->last_owner == PP_GET_CPUID() && mutex->m) {
		char_atomic_set(&mutex->m,0);
		//asm volatile ("SEV");//
	}
	//__asm volatile ("DC CIVAC, %0":: "r"());
	asm volatile ("DSB SY\n ISB\n":: "r"(mutex));


}
#endif //PP_MUTEX_H