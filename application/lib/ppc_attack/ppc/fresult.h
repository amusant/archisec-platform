#include "prime.h"
#include "task.h"
#ifndef PP_FRESULT_H
#define PP_FRESULT_H
typedef struct PpFullResult_S PpFullResult_t;
struct PpFullResult_S{
    PpTime_t start;//8
    uint32_t count;//4
    uint32_t time_length;//4
    uint16_t res[24];//24*2=48
    //FIllout
    //size_t reserved[256];
};

PP_INLINE void PpFullResult_victim_account(PpFullResult_t* res,PpPrime_t* vicC,uint32_t i){
    register size_t delta=vicC->endT-vicC->startT;
       res->res[i]=delta;
       res->count++;
}
PP_INLINE void PpFullResult_prepare(PpFullResult_t* res){
    res->count=0;
    res->time_length=0;
    for (size_t i = 0; i < 24; i++)
    {
         res->res[i]=0;
    }
}

size_t PpFullResult_to_string(PpFullResult_t* fres,uint64_t id,int j,char* buffer,size_t size);
PpPrime_t* PpFullResult_probe(PpFullResult_t* curr,PpPrime_t* vicC);
PpPrime_t* PpFullResult_transfer(PpFullResult_t* curr,PpPrime_t* vicC);

#endif// PP_FRESULT_H