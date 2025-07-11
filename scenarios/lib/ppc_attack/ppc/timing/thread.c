#ifndef MODULE
#define _GNU_SOURCE   
#include <sched.h>
#include "thread.h"

PpBool_t perfc_thread_running=PP_FALSE;
pthread_t perfc_thread;
uint64_t* perfc_counter=NULL;
extern int PERFC_THREAD;
void* perfc_th_routine(void* args){
    while(perfc_thread_running){
        asm volatile("DSB SY\n ISB");
        *perfc_counter+=1;
    }
    return NULL;
}
void thread_perfc_terminate(void){
    if(! perfc_thread_running)
        return;
    perfc_thread_running=PP_FALSE;
    pthread_join(perfc_thread,NULL);
}

void thread_perfc_init(void){
    if(perfc_thread_running)
        thread_perfc_terminate();
    pthread_attr_t attr;
    pthread_attr_init(&attr);
    struct sched_param sched;
    sched.sched_priority=SCHED_FIFO;
    pthread_attr_setschedparam(&attr,&sched);
    cpu_set_t cpuset;
    CPU_ZERO(&cpuset);
    CPU_SET(PERFC_THREAD,&cpuset);
    pthread_attr_setaffinity_np(&attr,sizeof(cpu_set_t),&cpuset);

    if(!perfc_counter)
        perfc_counter=malloc(sizeof(uint64_t));

    perfc_thread_running=PP_TRUE;
    pthread_create(&perfc_thread,&attr,
        perfc_th_routine,perfc_counter);
    
}
void thread_perfc_reset(void){
    thread_perfc_terminate();
    if(perfc_counter)
        *perfc_counter=0;
    thread_perfc_init();
}
void thread_perfc_close(void){
    thread_perfc_terminate();
    free(perfc_counter);
    perfc_counter=NULL;
}
#endif