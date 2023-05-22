#include <iostream>
#include "attack/main.hh"
#include <vector>
#include <string.h>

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
}