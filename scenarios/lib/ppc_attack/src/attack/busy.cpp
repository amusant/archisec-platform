
extern "C"{
    #include "ppc/pp.h"
}
#include <vector>
#include <array>
#include "stdio.h"
#include "attack/main.hh"

void exit_run(int);
int busy(size_t max_itt){
    printf("BUSY: just monopolizing CPU\n");
    for(size_t i=0;i<max_itt || max_itt==0; i++){
        PpNoisy_test();
        if(USR_FINISH)break;
    }
    exit_run(1);
    return 0;
}
