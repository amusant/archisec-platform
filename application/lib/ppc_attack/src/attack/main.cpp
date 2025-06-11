
#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <iostream>
#include <array>
#include <vector>
#include <fstream>
#include <sstream> 
#include <signal.h>
#include <sys/types.h>
#include <sys/stat.h>

#include "attack/main.hh"

extern "C"{
    #include "ppc/pp.h"
    #include "ppc/arm/arm_pmu.h"
}

[[noreturn]] void terminate();
int main_attack(std::vector<std::string> victim_list,size_t res_size,
  bool volatile* signal_start, bool volatile* signal_stop);

int kernel_module_attack(std::vector<std::string> victim_code_list,size_t res_size);
int auto_attack(bool x_mode,bool no_victim);
int caches();
namespace rev_demo{
  int rev_demo(int index);
};
int busy(size_t max_itt);
extern "C"{
    void increase_priority();
    extern char __executable_start;
    size_t micros(void);
}


bool nullify=false;

long long unsigned start,end;

void register_signals();

void* mode_dispatch(void* arg);
void get_args(int argc, char *argv[]);
int main(int argc, char* argv[]) {
  PROGRAM_START=micros();
  register_signals();

  std::set_terminate(terminate);;
   printf("hello i'm an attack @ %lx, va=%lx , __executable_start=%lx, time=%lx\n",
    ppVirt_to_Phys((void*) main),(size_t)main,(size_t)&__executable_start,
    PROGRAM_START);
   for(int i=0;i<argc;i++){
      printf("\t-arg[%i]=%s\n",i,argv[i]);
   }
  //attack init zone
  get_args(argc,argv);
  std::cout<<"M5_MODE:"<<M5_MODE<<std::endl;
    for(size_t i=0;i<victim_code_list.size();i++){
        printf("vic[%li]=%s\n",i,victim_code_list[i].c_str());
    }
  int res=0;
  if (ATTACK_THREAD==-1 || ATTACK_MODE==KERNEL_MODULE){
    res=reinterpret_cast<size_t>(mode_dispatch(nullptr));
  }else{
    pthread_t attack_th;
    pthread_attr_t th_attr;
    pthread_attr_init(&th_attr);
    cpu_set_t cpuset;
    CPU_ZERO(&cpuset);
    CPU_SET(ATTACK_THREAD,&cpuset);
    pthread_attr_setaffinity_np(&th_attr,sizeof(cpu_set_t),&cpuset);
    pthread_create(&attack_th,&th_attr,mode_dispatch,nullptr);
    pthread_join(attack_th,(void**)&res);
  }
  return res;
}


void* mode_dispatch(void* arg){

  printf("Attack running on CPU=%i\n",sched_getcpu());
  //increase_priority();
  int res=0;
  switch(ATTACK_MODE){
    case AUTO:
      res=auto_attack(false,NO_VICTIM_MODE);
    break;
    case AUTO_X:
      res=auto_attack(true,NO_VICTIM_MODE);
    break;
    case CACHES:
      res=caches();
    break;
    default:
    case FULL:
      res=main_attack(victim_code_list,RES_SIZE_FROM_ARGS,&USR_READY,&USR_FINISH);
    break;
    case DEMO:
      res=rev_demo::rev_demo(DEMO_INDEX);
    break;
    case BUSY:
      res=busy(MAX_ITT);
    break;
    case KERNEL_MODULE:
      res=kernel_module_attack(victim_code_list,RES_SIZE_FROM_ARGS);
    break;

  }
  return (void*)res;
}