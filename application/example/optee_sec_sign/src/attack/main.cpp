
#include <stdio.h>
#include <unistd.h>
#include "timing.h"
#include "pp.h"
#include "m5_tools.h"
#include <iostream>
#include <array>
#include <fstream>
#include <sstream> 
#include <signal.h>
#include <sys/types.h>
#include <sys/stat.h>

#include "main.hh"

volatile bool USR_READY=false;
volatile bool USR_FINISH=false;
std::array<QuietCacheAccess<PpSynResult_t>,ARRAY_SIZE> array;



void main_attack();

PpCacheInfo_t ci;
PpTask_t* ta;

//in generated/core.cpp
void victim_init(PpTask_t* ta,size_t* manual_vic=NULL);
size_t attack_core_loop(PpTask_t* ta);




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
   // printf() displays the string inside quotation
   printf("hello i'm an attack @ %lx\n",ppVirt_to_Phys((void*)0x0000000000400000));
   ci=PpCacheInfo_ARMinit(PP_1MB,16);
   ta=PpTask_init(&ci);
   ta->aberrant_ct=6000;
   bool nullify=false;
   size_t tmp=0;
   int k=0;
   size_t* manual_vic=new size_t[argc];
   for(int i=1;i<argc;i++){
    if(strcmp(argv[i],"-null")==0){
        nullify=true;
        tmp=(i+1<argc)?atol(argv[i+1]):0;
        for(int j=0;j<VICTIM_COUNT;j++)  
            manual_vic[j]=tmp;
        break;
    }else if((tmp=atol(argv[i]))!=0){
        if (k<VICTIM_COUNT){
            manual_vic[k]=tmp;
            k++;
        }
    }
   }
   //
   if(nullify)
        victim_init(ta,manual_vic);
    else
        victim_init(ta,NULL);
   //

    //preloading TLB
    register size_t i;
    i=0;
    while(!USR_READY){
        auto& a=array[i];
        auto& ap=a();
        ap.victim_addr=0xdeadbeef;
        i+=2000;
        if(i>=array.size())i=0;
    };

    main_attack();
   return 0;
}


void output_function(size_t last_i);

void main_attack() {
    size_t last_i=0;
    arm_v8_timing_init();
    std::cout<<"start tick:"<<m5_rpns()<<";"<<arm_v8_get_timing()<<std::endl;
    arm_v8_timing_init();
   while(1){

       last_i=attack_core_loop(ta);
       std::cout<<"last i"<<last_i<<std::endl;
       ////fast reacess
        //for(size_t j=0;j<last_i;j+=1000){
        //    auto a=array[j];
        //    std::cout<<a().victim_addr<<std::endl;
        //}
       output_function(last_i);
       
       m5_exit(0);
   }
   //m5_roi();
   while(1){
       start= arm_v8_get_timing();
        sleep(1);
       end= arm_v8_get_timing();
       printf("Attack : hi i'm still running %llu\n",end-start);
       
   }
   arm_v8_timing_terminate();
}


char buffer[255];
void output_function(size_t last_i){
    std::cout<<"outputing batch"<<std::endl;
    size_t curr_offset=0;
    
    
    
    
    for(size_t j=0;j<last_i;j++){
        auto a=array[j];
        if(j%1000==0){
            std::cout<<"batch:"<<j<<std::endl;
        }
        //std::stringstream ss;
        //ss<<"["<<j<<"]"<<std::hex<<a().victim_addr<<std::dec<<":["<<a().start<<","<<a().end<<"]>m="<<a().max<<",av="<<a().average<<",sec="<<a().sec_max<<";"<<std::endl;
        size_t len=snprintf(buffer,255,"[%li]%lx:[%li,%li]>m=%li,av=%li,sec=%li;\n",j,
        a().victim_addr,
        a().start,a().end,
        a().max,a().average,a().sec_max
        );
        //size_t len=ss.str().length();
        m5_write_file(buffer,len,curr_offset,"output.log");
        curr_offset+=len;
    }
    //f_out<<"batch end:"<<std::endl;
    std::cout<<"batch finish"<<std::endl;
    //f_out.close();
}