extern "C"{
    #include "ppc/pp.h"
    #include "ppc/arm/mutex.h"
}
extern "C"{
    #include "fast_attack/main.h"
    void *get_uncached_mem( size_t size);
    void last_opti(void);;
    void start_attack_signal(void);
    void end_attack_signal(void);
}
#include <vector>
#include <cstdlib>
#include <cstring>
#include <array>
#include "stdio.h"
#include <thread>
#include <pthread.h>
#include <unistd.h>
#include <time.h>
#include <algorithm>
#include <pthread.h>
#include <mutex>
#include "attack/main.hh"
#include <random>
#include <map>

//from caches.cpp
PpCacheDescr_t* get_caches_struct();

void exit_run(int);
int main_attack(std::vector<std::string> victim_list,size_t res_size,
    bool volatile* signal_start, bool volatile* signal_stop);

namespace rev_demo {
    PpTask_t* victim_task=nullptr;
    PpPrime_t* victim_signal=nullptr;

     bool volatile signal_start=false;
     bool volatile signal_stop=false;

    struct victim_param{
        size_t index;
    };
    pthread_t victim_pthread;
    void* victim_thread(void* param_ptr);
    void launch_vic_thread(int cpu_n, victim_param param){

        pthread_attr_t th_attr;
        pthread_attr_init(&th_attr);
        cpu_set_t cpuset;
        CPU_ZERO(&cpuset);
        CPU_SET(cpu_n,&cpuset);
        pthread_attr_setaffinity_np(&th_attr,sizeof(cpu_set_t),&cpuset);
        victim_param* param_ptr=new victim_param(param);
        pthread_create(&victim_pthread,&th_attr,victim_thread,param_ptr);
        //pthread_join(victim_pthread,NULL);
    }

/// Convert seconds to milliseconds
#define SEC_TO_MS(sec) ((sec)*1000)
/// Convert seconds to microseconds
#define SEC_TO_US(sec) ((sec)*1000000)
/// Convert seconds to nanoseconds
#define SEC_TO_NS(sec) ((sec)*1000000000)

/// Convert nanoseconds to seconds
#define NS_TO_SEC(ns)   ((ns)/1000000000)
/// Convert nanoseconds to milliseconds
#define NS_TO_MS(ns)    ((ns)/1000000)
/// Convert nanoseconds to microseconds
#define NS_TO_US(ns)    ((ns)/1000)
/// Get a time stamp in nanoseconds.
uint64_t nanos()
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC_RAW, &ts);
    uint64_t ns = SEC_TO_NS((uint64_t)ts.tv_sec) + (uint64_t)ts.tv_nsec;
    return ns;
}
uint64_t micros()
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC_RAW, &ts);
    uint64_t us = SEC_TO_US((uint64_t)ts.tv_sec) + NS_TO_US((uint64_t)ts.tv_nsec);
    return us;
}



PP_CACHE_ALIGNED void* victim_thread(void* param_ptr){
    victim_param *param=(victim_param*)param_ptr;
    PpCacheDescr_t* caches;
    caches=get_caches_struct();
    size_t index=param->index;
    uint16_t j=0;    int dir=1;
    std::vector<int> period(ASSOC*2+1);
    for(j=0;j<ASSOC+1;j++){
        period[j]=j;
        period[ASSOC*2-j]=j;
    }
    uint32_t l1_alias=0;//L1_ALIAS;
    victim_task=PpTask_create(caches);
    PpTask_allocate(victim_task,PP_FALSE);
    victim_signal=PpTask_new_prime_(victim_task,victim_task->llc,index,index,ASSOC);
    victim_signal=PpTask_add_l1_aliases(victim_task,victim_signal,victim_task->llc,index,l1_alias);
    PpPrime_t** table=PpPrime_get_table(victim_signal,PP_FALSE);
    usleep(50000);
    int i=0;
    
    PP_TIMING_INIT();
    PP_TIMING_START();
    signal_start=true;
    do{
        j=period[((PP_TIMING_GET())/2000000)%period.size()];
        for(int k=0;k<(j+l1_alias);k++){
                _access((void*)table[k]);
        }
        //PpPrime_prime_signal(victim_signal,l1_alias)

    }while(true);
    signal_stop=true;
    delete param;
    return nullptr;
}

    int rev_demo(int index){
         int curr_cpu=sched_getcpu();
        printf("REV DEMO: SELF TEST\n");
        printf("attack on cpu=%i\n",curr_cpu);

        signal_start=false;
        signal_stop=false;
       // PpInfo_probe();


        //PpCacheDescr_dbg(caches);



        std::vector<std::string> victim_list={"s_"+std::to_string(index)};
        launch_vic_thread(VICTIM_THREAD,{index});
        
   
        //launch full attack
        main_attack(victim_list,RES_SIZE_FROM_ARGS,&signal_start,&signal_stop);

        exit_run(1);
        return 0;
    }
};