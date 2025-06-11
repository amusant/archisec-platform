
#include <vector>
#include <array>
#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <execinfo.h>
#include <signal.h>
#include <map>
#include "stdio.h"
#include <sched.h>
#include "m5_tools.h"
#include <string>
#include <algorithm>
#include "file_out.hh"
#include "attack/main.hh"

extern bool M5_MODE;
extern bool EXIT_RESET;
extern uint16_t ANGRY_FLUSHER;
extern "C"{
    void launch_angry_flusher_th(uint16_t cpu_n);
    void kill_angry_flusher_th(void);
    size_t micros(void);
}


void launch_angry_flusher(void){
     if(ANGRY_FLUSHER!=0xffff){
        launch_angry_flusher_th(ANGRY_FLUSHER);
     }
}
void close_angry_flusher(void){
     if(ANGRY_FLUSHER!=0xffff){
        kill_angry_flusher_th();
    }
}

void hardware_reset(void){
    system("devmem 0xff760500 32 0xfdb9");

    //volatile uint32_t * reset_addr=(uint32_t*)0xff760500;
    //uint32_t magic_word=0xfdb9u;
    //*reset_addr=magic_word;
   
}

extern size_t PROGRAM_END;

extern size_t PROGRAM_START;
void exit_run(int val){
    BaseFileOutput::close_all_files();
    fflush(stdout);
    PROGRAM_END=micros();
    fprintf(stderr,"exiting run:%i @ time=%lx, length=%li\n",
    val,PROGRAM_END,PROGRAM_END-PROGRAM_START);

     if(M5_MODE){
        usleep(100000);
        m5_exit(val);
     }else if(EXIT_RESET){
        hardware_reset();
     }else{
        exit(val);
     }
}
[[noreturn]] void terminate(){
    void *array[50];
    size_t size = backtrace(array, 50);
    backtrace_symbols_fd(array, size, STDERR_FILENO);
    exit(1);
}

extern "C"{
    void czoom_launch(void){
        if(CZOOM_KTHREAD.size()>0){
            FILE* fp=fopen("/sys/kernel/attack/pp_czoom_launch","r+");
            fwrite(CZOOM_KTHREAD.c_str(),CZOOM_KTHREAD.size(),1,fp);
            fclose(fp);
        }
    }
    void czoom_stop(void){
        if(CZOOM_KTHREAD.size()>0){
            FILE* fp=fopen("/sys/kernel/attack/pp_czoom_launch","r+");
            fwrite("",0,1,fp);
            fclose(fp);
        }
    }
}
