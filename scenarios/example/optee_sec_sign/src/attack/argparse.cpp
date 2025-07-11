#include <iostream>
#include "attack/main.hh"
#include <vector>
#include <string.h>
#include "gem5/m5ops.h"
#define M5ENV_ATTACK_ARGS "attack_args"
void extract_m5_env(){
    char* buffer=NULL;size_t len=0;
    len=m5_env(buffer, len,M5ENV_ATTACK_ARGS);
    buffer=(char*)malloc(len);
    len=m5_env(buffer, len,M5ENV_ATTACK_ARGS);
    std::string m5args(buffer,len);
    free(buffer);
    std::cout<< m5args << std::endl;
}


#define INCR_ARG(i,argc) i++; if(i>=argc) break;
void get_args(int argc, char *argv[])
{
    if(argc<2){
        printf("argc=%i\n",argc);
    }
    int i=1;//skipping first args
    size_t tmp;
    while(i<argc){
        if(argv[i][0]=='-'){//optional
            if(strcmp(argv[i],"--no-signal"))
                USR_READY=true;
            INCR_ARG(i,argc);
        }else{
            tmp=strtoll(argv[i],0,0);
            victim_list.push_back(tmp);
            INCR_ARG(i,argc);
        }
       
    }	
    if(victim_list.size()==0){
        extract_m5_env();
    }
}