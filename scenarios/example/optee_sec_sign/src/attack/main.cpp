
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


std::vector<size_t> victim_list;
void init_attack(std::vector<size_t> victim_list);
void attack_wait_loop();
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

void get_args(int argc, char *argv[]);
int main(int argc, char* argv[]) {
    
    if(signal(SIGUSR1, user_signal1) == SIG_ERR){
        printf("signal error\n");
    }
    if(signal(SIGUSR2, user_signal2) == SIG_ERR){
        printf("signal error\n");
    }
   arm_v8_timing_init();
   printf("hello i'm an attack @ %lx, va=%lx\n", ppVirt_to_Phys((void*) main),(size_t)main);
    
  size_t tmp;
  //attack init zone
  get_args(argc,argv);
    for(int i=0;i<victim_list.size();i++){
        printf("vic[%i]=%llx\n",i,victim_list[i]);
    }
  if(victim_list.size()==0){
    exit(1);
  }
  init_attack(victim_list);

  if(!USR_READY)attack_wait_loop();
  attack_loop();
  output_function();
  m5_exit(0);
}


