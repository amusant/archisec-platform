#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <stdbool.h>
#include <execinfo.h>
#include <signal.h>

#include <sched.h>
#include <sys/resource.h>
#include <sys/time.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <assert.h>
#include <pthread.h>
#include <stdint.h>
#include <string.h>
#include <map>
#include "attack/main.hh"
using handler_t=void(int);

void kernel_mode_signal(int no);

static void user_signal1(int no){
    //printf("signal received:USR1\n");
    USR_READY=true;
    if(ATTACK_MODE==KERNEL_MODULE){
        kernel_mode_signal(no);
    }
}
static void user_signal2(int no){
    printf("signal received:USR2\n");
    USR_FINISH=true;
    if(ATTACK_MODE==KERNEL_MODULE){
        kernel_mode_signal(no);
    }
}


void traceback_handler(int sig) {
  void *array[10];
  size_t size;

  // get void*'s for all entries on the stack
  size = backtrace(array, 10);

  // print out all the frames to stderr
  fprintf(stderr, "Error: signal %d:\n", sig);
  backtrace_symbols_fd(array, size, STDERR_FILENO);
  exit(1);
}

std::map<int,handler_t*> signal_map={
    {SIGUSR1,user_signal1},
    {SIGUSR2,user_signal2},
    {SIGSEGV,traceback_handler},
    {SIGILL,traceback_handler}
};

void register_signals(){
    for(auto item: signal_map){
        int sig=item.first;
        handler_t* handler=item.second;
        if(signal(sig, handler) == SIG_ERR){
            printf("signal error:%i\n",sig);
            exit(1);
        }
    }
}