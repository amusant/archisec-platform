#include<stdio.h>
#include <string.h>
#include "timing.h"
#include "gem5/m5ops.h"
void mbed_demo(char* );

char* filename="mnt/private.pem";
void argparse(int argc,char** argv){

    int i=0;
    while(argc>i)
    {
        if(strcmp(argv[i],"-key")==0){
            i++;
            if(argc>i)
                filename=argv[i];
        }
        i++;
    }
    
}

int main(int argc,char** argv){
   arm_v8_timing_init();
   argparse(argc,argv);
   printf("Hello world @t=%lx\n",arm_v8_get_timing());
   mbed_demo(filename);
   m5_exit(0);
}