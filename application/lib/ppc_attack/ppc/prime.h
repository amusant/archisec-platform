#include "define.h"

#include "config.h"
#include "cache.h"
#ifndef PP_PRIME_H
#define PP_PRIME_H
//prime chain
typedef struct PpPrime_S PpPrime_t;

//Prime chain Prop
typedef int64_t PpPrime_prop_t;
enum PpPrime_prop_E{
    PPPRIME_WORRY_PRIME=0x10,
    PPPRIME_IGNORE_ENTRY=0x8,
    PPPRIME_REVERSE_DIR=0x4,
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
    uint64_t id;//8
};

PP_INLINE PpPrime_t* pp_probe_next_CVAU(PpPrime_t* it,PpBool_t backward)
{
    PpPrime_t* out =(backward)?it->prev:it->next;//it is already in cache
    //asm("DC CVAU,%[addr]\nDSB SY\nISB\n"::[addr]"r"(it):);
    return out;
}

#define PP_PROBE_NEXT(it,backward) ({\
    PpPrime_t* out =(backward)?it->prev:it->next;\
    out;})

#define PPPRIME_FORWARD(start,end,it,last) for(PpPrime_t* it=start,*last=NULL;end!=it||last==NULL;last=it,it=it->next)
#define PPPRIME_BACKWARD(start,end,it,last) for(PpPrime_t* it=start,*last=NULL;end!=it||last==NULL;last=it,it=it->prev)

PP_INLINE PpBool_t PpPrime_get_prop(PpPrime_t* vicC,PpPrime_prop_e_t prop){return (vicC->prop&prop)?PP_TRUE:PP_FALSE;}
PP_INLINE void PpPrime_set_prop(PpPrime_t* vicC,PpPrime_prop_e_t prop){vicC->prop|=prop;}
PP_INLINE void PpPrime_reset_prop(PpPrime_t* vicC,PpPrime_prop_e_t prop){vicC->prop&=~prop;}
PP_INLINE PpBool_t PpPrime_is_head(PpPrime_t* vicC){return (vicC->head==vicC)?PP_TRUE:PP_FALSE;}

void PpPrime_set_prop_all(PpPrime_t* head,PpPrime_prop_e_t prop);


PpPrime_t* PpPrime_prime(PpPrime_t* vicC);//return the first victim
PpPrime_t* PpPrime_prime_i(PpPrime_t* vicC,int16_t up_to_i);
void PpPrime_init_chain(PpPrime_t* vicC);
void PpPrime_init_one(PpPrime_t* vicC,PpPrime_t* prev,PpPrime_t* head,uint64_t id);
void PpPrime_invalid(PpPrime_t* vicC);
PpPrime_t** PpPrime_get_table(PpPrime_t* vicC,PpBool_t include_ignore);
void PpPrime_shuffle(PpPrime_t* vicC,int count,unsigned int (*rand)(void));
void PpPrime_tlru_shuffle(PpPrime_t* vicC);
void PpPrime_swap(PpPrime_t* v1,PpPrime_t* v2);

PpPrime_t* PpPrime_join(PpPrime_t* first,PpPrime_t* sec);

//ProbeF
//if up_to_i <0 it will go until the end.
PpPrime_t* PpPrime_probe(PpPrime_t* vicC,int16_t up_to_i);
PpPrime_t* PpPrime_prime_fast(PpPrime_t* vicC);
PpPrime_t* PpPrime_prime_fast_worried(PpPrime_t* vicC);
PpPrime_t* PpPrime_prime_signal(PpPrime_t* vicC,int16_t up_to_i);

PpPrime_t* PpPrime_flushI(PpPrime_t* vicC);
PpPrime_t* PpPrime_flushC(PpPrime_t* vicC);
PpPrime_t* PpPrime_probe_flushC(PpPrime_t* vicC);
PpPrime_t* PpPrime_probe_flushI(PpPrime_t* vicC);

extern PpTime_t PpPrime_res_color_low;
extern PpTime_t PpPrime_res_color_high;
void PpPrime_res(PpPrime_t* vicC,PpBool_t hide_ignore);
void PpPrime_dbg(PpPrime_t* vicC,PpCacheDescr_t* cache);



PP_INLINE PpPrime_t* PpPrime_probe_PP_INLINE(PpPrime_t* vicC){
    PpBool_t reverse __attribute__ ((unused)) =PP_FALSE;
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    //accesing head to allow getting prop
    time_access(&it->startT,&it->startT,&it->endT);
    if(PpPrime_is_head(it))
        reverse=PpPrime_get_prop(it,PPPRIME_REVERSE_DIR);
    else{
        backward=PP_TRUE;//implcit Backward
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
        }while(it->next!=it->head);//it is in cache
    }
    //implicit backward (don't take return value to only forward)
    return it;
}
#endif //PP_PRIME_H