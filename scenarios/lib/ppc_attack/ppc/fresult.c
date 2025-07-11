#include "fresult.h"


//struct PpFullResult_S{
//    PpTime_t start;//8 x19
//    uint32_t count;//4        }X20_0
//    uint32_t time_length;//4 }
//    uint16_t res[24];//24*2=48}x21,x22,x23,x24,x25,x26 (48=6*8)
//    //FIllout
//    //size_t reserved[256];
//};

#define X_A x9 // res->start
#define X_B x10//res->count,res->time_length
#define X_C x11//res->res[0..3]
#define X_D x12//res->res[4..7]
#define X_E x13//res->res[8..11]
#define X_F x14//res->res[12..15]
#define X_G x26//res->res[16..19]
#define X_H x27//res->res[20..23]

#define REGISTER_DEF(xn) static size_t xn asm(#xn);
#define INIT_REGISTER_DEF(xn) xn=0;

#define MASK_INT(size_bit) ((1ull<<(size_bit))-1)
#define OFFSET_INT(n,size_bit) ((n)*(size_bit))
#define DEFINE_MASK_INT(v,n,size_bit) ((MASK_INT(size_bit)&(v))<<OFFSET_INT(n,size_bit))
#define DEFINE_SUB_INT(r,v,n,size_bit) r=(DEFINE_MASK_INT(v,n,size_bit)|((r)&(~(MASK_INT(size_bit)<<OFFSET_INT(n,size_bit)))))
#define GET_SUB_INT(r,n,size_bit) (((r)>>OFFSET_INT(n,size_bit))&(MASK_INT(size_bit)))
#define RES_COUNT(X) GET_SUB_INT(X,0,32) 

#define _CASE_FULL_RESULT_RES(n,delta,r,res_count,size_bit) \
if(res_count<(n))\
    DEFINE_SUB_INT(r,delta,res_count-((n)-(64/size_bit)),size_bit);

#define _TERNARY_FULL_RESULT_RES(n,r,res_count,size_bit) \
(res_count<(n))?GET_SUB_INT(r,(res_count)-((n)-(64/(size_bit))),size_bit)

#define DEFINE_FULL_RESULT_RES(delta,X_count,X_C,X_D,X_E,X_F,X_G,X_H){\
_CASE_FULL_RESULT_RES(4,delta,X_C ,RES_COUNT(X_count),16)\
else _CASE_FULL_RESULT_RES(8,delta,X_D,RES_COUNT(X_count),16)\
else _CASE_FULL_RESULT_RES(12,delta,X_E,RES_COUNT(X_count),16)\
else _CASE_FULL_RESULT_RES(16,delta,X_F,RES_COUNT(X_count),16)\
else _CASE_FULL_RESULT_RES(20,delta,X_G,RES_COUNT(X_count),16)\
else _CASE_FULL_RESULT_RES(24,delta,X_H,RES_COUNT(X_count),16)\
}

#define GET_FULL_RESULT_RES(index,X_C,X_D,X_E,X_F,X_G,X_H)\
_TERNARY_FULL_RESULT_RES(4,X_C,index,16):\
_TERNARY_FULL_RESULT_RES(8,X_D,index,16):\
_TERNARY_FULL_RESULT_RES(12,X_E,index,16):\
_TERNARY_FULL_RESULT_RES(16,X_F,index,16):\
_TERNARY_FULL_RESULT_RES(20,X_G,index,16):\
_TERNARY_FULL_RESULT_RES(24,X_H,index,16):\
printf("ERROR!index=%lx,X_C=%lx,X_D=%lx,X_E=%lx,X_F=%lx,X_G=%lx,X_H=%lx\n",index,X_C,X_D,X_E,X_F,X_G,X_H)\


#define ACCOUNT_START(vicC,X_A){ \
    /*account start*/ \
    X_A=vicC->startT;\
}
//unused
#define ACCOUNT_TIME_LENGTH(vicC,length,X_count){ \
    /*account length*/ \
    DEFINE_SUB_INT(X_count,length,1,32);\
}


#define ACCOUNT_VICTIM(vicC,X_B,X_C,X_D,X_E,X_F,X_G,X_H){\
    DEFINE_FULL_RESULT_RES((vicC->endT-vicC->startT),X_B,X_C,X_D,X_E,X_F,X_G,X_H);/*res->res[i]=delta;*/\
    DEFINE_SUB_INT(X_B,RES_COUNT(X_B)+1,0,32);\
}\

#define STORE_VICTIM(curr,X_A,X_B,X_C,X_D,X_E,X_F,X_G,X_H){\
    curr->start=X_A;\
    curr->count=RES_COUNT(X_B);\
    for(X_A=0;X_A<curr->count;X_A++){\
        curr->res[X_A]=GET_FULL_RESULT_RES(X_A,X_C,X_D,X_E,X_F,X_G,X_H);\
    }/*Complete the result*/\
    for(;X_A<24;X_A++){\
        curr->res[X_A]=0;\
    }\
}

PP_CACHE_ALIGNED PpPrime_t* PpFullResult_probe_reg(PpFullResult_t* curr,PpPrime_t* vicC){
        REGISTER_DEF(X_A);REGISTER_DEF(X_B);REGISTER_DEF(X_C);REGISTER_DEF(X_D);
    REGISTER_DEF(X_E);REGISTER_DEF(X_F);REGISTER_DEF(X_G);REGISTER_DEF(X_H);
    register PpBool_t backward=PP_FALSE;
    register PpPrime_t* it=vicC;
    //register uint32_t i=0;

    INIT_REGISTER_DEF(X_A);INIT_REGISTER_DEF(X_B);INIT_REGISTER_DEF(X_C);INIT_REGISTER_DEF(X_D);
    INIT_REGISTER_DEF(X_E);INIT_REGISTER_DEF(X_F);INIT_REGISTER_DEF(X_G);INIT_REGISTER_DEF(X_H);
    //accesing head to allow getting prop
    PP_PROBE_FUNCTION(&it->startT,&it->startT,&it->endT);
    //it is now in cache
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implicit backward
    }
    //PpFullResult_prepare(curr);
    //PpFullResult_victim_account(curr,it,i);//account for the first
    ACCOUNT_VICTIM(it,X_B,X_C,X_D,X_E,X_F,X_G,X_H);
    //i++;
    //curr->start=it->startT;//startT
    ACCOUNT_START(it,X_A);
    
    do{
        //it=(backward)?it->prev:it->next;//it is already in cache
        PP_PROBE_NEXT(it,backward);
        //it is no longer in cache
        PP_PROBE_FUNCTION(&it->startT,&it->startT,&it->endT);
        //it is now in cache
        ACCOUNT_VICTIM(it,X_B,X_C,X_D,X_E,X_F,X_G,X_H);
        //i++;
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    //Storing result to curr
    STORE_VICTIM(curr,X_A,X_B,X_C,X_D,X_E,X_F,X_G,X_H);
    //No extra care needed
    curr->time_length=(it->endT-curr->start);//last measure is still on it
    //PP_PROBE_NEXT(it,PP_FALSE);
    //cleaning from cache
    flush_clean_invalidate(curr);
    //implicit backward
    return it;

}

PP_CACHE_ALIGNED PpPrime_t* PpFullResult_probe(PpFullResult_t* curr,PpPrime_t* vicC){
    register PpBool_t backward=PP_FALSE;
    register PpPrime_t* it=vicC;
    register uint32_t i=0;
    //accesing head to allow getting prop
    PP_PROBE_FUNCTION(&it->startT,&it->startT,&it->endT);
    //it is now in cache
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implicit backward
    }
    PpFullResult_prepare(curr);
    if(!PpPrime_get_prop(it,PPPRIME_IGNORE_ENTRY)){
        PpFullResult_victim_account(curr,it,i);//account for the first
        i++;
    }
    curr->start=it->startT;//startT
    do{
        //it=(backward)?it->prev:it->next;//it is already in cache
        it=PP_PROBE_NEXT(it,backward);
        //it is no longer in cache
        PP_PROBE_FUNCTION(&it->startT,&it->startT,&it->endT);
        //it is now in cache
        if(!PpPrime_get_prop(it,PPPRIME_IGNORE_ENTRY)){
            PpFullResult_victim_account(curr,it,i);
            i++;
        }
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache

    curr->time_length=(it->endT-curr->start);//last measure is still on it
    //PP_PROBE_NEXT(it,PP_FALSE);
    //cleaning from cache
    //flush_clean_invalidate(curr);
    //implicit backward
    return it;

}
PP_CACHE_ALIGNED PpPrime_t* PpFullResult_transfer(PpFullResult_t* curr,PpPrime_t* vicC){
    register PpBool_t backward=PP_FALSE;
    register PpPrime_t* it=vicC;
    register uint32_t i=0;
    //it is now in cache
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implicit backward
    }
    PpFullResult_prepare(curr);
    if(!PpPrime_get_prop(it,PPPRIME_IGNORE_ENTRY)){
        PpFullResult_victim_account(curr,it,i);//account for the first
        i++;
    }
    curr->start=it->startT;//startT
    do{
        //it=(backward)?it->prev:it->next;//it is already in cache
        it=PP_PROBE_NEXT(it,backward);
        //it is no longer in cache
        if(!PpPrime_get_prop(it,PPPRIME_IGNORE_ENTRY)){
            PpFullResult_victim_account(curr,it,i);
            //it is now in cache
            i++;
        }
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    //PP_PROBE_NEXT(it,PP_FALSE);
    curr->time_length=(it->endT-curr->start);//last measure is still on it

    //cleaning from cache
    //flush_clean_invalidate(curr);
    //implicit backward
    return it;

}


size_t PpFullResult_to_string(PpFullResult_t* fres,uint64_t id,int j,char* buffer,size_t size){
    size_t out_len=0;
    out_len+=snprintf(buffer,size,
        "[%i]0x%lx:[%li,%li]:%u>",j,
        id,
        fres->start,
        fres->start+fres->time_length,
        fres->count
    );
    for(uint32_t i=0;i<fres->count;i++){
        out_len+=snprintf(buffer+out_len,size-out_len,
        "%hu, ",fres->res[i]
        );
    } 
    out_len+=snprintf(buffer+out_len,size-out_len,
        "\n");
    return out_len;
 }
