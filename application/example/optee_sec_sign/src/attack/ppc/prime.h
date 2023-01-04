#include "define.h"
#include "asm.h"
#include "cache.h"
#pragma once
//prime chain
typedef struct PpPrime_S PpPrime_t;

//Prime chain Prop
typedef int64_t PpPrime_prop_t;
enum PpPrime_prop_E{
    PPPRIME_REVERSE_DIR=0x4,//Head only prop
    PPPRIME_TIME_FILLED=0x2,
    PPPRIME_VALID=0x1
};
typedef enum PpPrime_prop_E PpPrime_prop_e_t;

//this class can not be bigger than the line size (64 bytes)
struct PpPrime_S {
    //Prime is a circular chain : next and prev are always non NULL
    PpPrime_t* head;//8
    PpPrime_t* next;//8
    PpPrime_t* prev;//8
    PpTime_t startT;//8
    PpTime_t endT;//8
    PpAddr_t phy_addr;//8
    PpPrime_prop_t prop;//8
    PpAddr_t victim_addr;//8
};

#define PPPRIME_FORWARD(start,end,it,last) for(PpPrime_t* it=start,*last=NULL;end!=it||last==NULL;last=it,it=it->next)
#define PPPRIME_BACKWARD(start,end,it,last) for(PpPrime_t* it=start,*last=NULL;end!=it||last==NULL;last=it,it=it->prev)

inline PpBool_t PpPrime_get_prop(PpPrime_t* vicC,PpPrime_prop_e_t prop){return (vicC->prop&prop)?PP_TRUE:PP_FALSE;}
inline void PpPrime_set_prop(PpPrime_t* vicC,PpPrime_prop_e_t prop){vicC->prop|=prop;}
inline void PpPrime_reset_prop(PpPrime_t* vicC,PpPrime_prop_e_t prop){vicC->prop&=~prop;}
inline PpBool_t PpPrime_is_head(PpPrime_t* vicC){return (vicC->head==vicC)?PP_TRUE:PP_FALSE;}

PpPrime_t* PpPrime_prime(PpPrime_t* vicC);//return the first victim
void PpPrime_init_chain(PpPrime_t* vicC);
void PpPrime_init_one(PpPrime_t* vicC,PpPrime_t* prev,PpPrime_t* head,PpAddr_t victim_addr);
void PpPrime_invalid(PpPrime_t* vicC);

void PpPrime_dbg(PpPrime_t* vicC,PpCacheDescr_t* cache);

inline PpPrime_t* PpPrime_probe(PpPrime_t* vicC){
    register PpBool_t reverse=PP_FALSE;
    register PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    //accesing head to allow getting prop
    time_access(&it->startT,&it->startT,&it->endT);
    if(PpPrime_is_head(it))
                reverse=PpPrime_get_prop(it,PPPRIME_REVERSE_DIR);
    else{
        backward=PP_TRUE;
    }
    if(backward){
        do{//backward
            it=it->prev;//it is already in cache
            //it is no longer in cache
            time_access(&it->startT,&it->startT,&it->endT);
        }while(it!=it->head);//it is in cache
        if(PpPrime_is_head(it))//last victim is the head
                reverse=PpPrime_get_prop(it,PPPRIME_REVERSE_DIR);

    }else{
        do{//forward
            it=it->next;//it is in in cache
            //it is no longer in cache
            time_access(&it->startT,&it->startT,&it->endT);
        }while(it->next==it->head);//it is in cache
    }
    if(reverse)
        return it;
    else
        return vicC;
}
