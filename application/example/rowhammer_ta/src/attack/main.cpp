#include <vector>
#include <fstream>
#include <sstream> 
#include <signal.h>
#include <sys/types.h>
#include <sys/stat.h>

#include "main.hh"


volatile bool USR_READY=false;
volatile bool USR_FINISH=false;



long long unsigned start,end;

static void user_signal1(int no){
    printf("signal received:USR1\n");
    USR_READY=true;
}
static void user_signal2(int no){
    printf("signal received:USR2\n");
    USR_FINISH=true;
}
int main(int argc, char* argv[]) {
    
    if(signal(SIGUSR1, user_signal1) == SIG_ERR){
        printf("signal error\n");
    }
    if(signal(SIGUSR2, user_signal2) == SIG_ERR){
        printf("signal error\n");
    }
   arm_v8_timing_init();
   printf("hello i'm an attack \n");
  m5_exit(0);
}

