
#include <stdio.h>
#include <unistd.h>
#include "timing.h"

#include "m5_tools.h"
#include <iostream>
#include <array>
#include <vector>
#include <fstream>
#include <sstream> 
#include <signal.h>
#include <sys/types.h>
#include <sys/stat.h>

#include "main.hh"

extern "C"{
    #include "ppc/pp.h"
}

volatile bool USR_READY=false;
volatile bool USR_FINISH=false;


void init_attack(std::vector<size_t> victim_list);
void attack_loop();
void output_function();


bool nullify=false;

long long unsigned start,end;

static void user_signal1(int no){
    printf("signal received:USR1\n");
    USR_READY=true;
}
static void user_signal2(int no){
    printf("signal received:USR2\n");
    USR_FINISH=true;
}
#define VICTIM_COUNT 16
int main(int argc, char* argv[]) {
    
    if(signal(SIGUSR1, user_signal1) == SIG_ERR){
        printf("signal error\n");
    }
    if(signal(SIGUSR2, user_signal2) == SIG_ERR){
        printf("signal error\n");
    }
   arm_v8_timing_init();
   printf("hello i'm an attack @ %lx\n",ppVirt_to_Phys((void*)0x0000000000400000));
  std::vector<size_t> victim_list;
  size_t tmp;
  for(int i=1;i<argc;i++){
    if(strcmp(argv[i],"-null")==0){
        nullify=true;
        tmp=(i+1<argc)?atol(argv[i+1]):0;
        size_t count=(i+2<argc)?atol(argv[i+2]):0;
        for(size_t j=0;j<count;j++)
            victim_list.push_back(tmp);
        break;
    }else if((tmp=strtoll(argv[i],0,0))!=0){
        victim_list.push_back(tmp);
    }
  }
  //attack init zone
  init_attack(victim_list);
  while(!USR_READY);
  attack_loop();
  output_function();
  m5_exit(0);
}


