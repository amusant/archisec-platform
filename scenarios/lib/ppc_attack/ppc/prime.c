#include "prime.h"
#include "text_help.h"

void PpPrime_set_prop_all(PpPrime_t* head,PpPrime_prop_e_t prop){
    PPPRIME_FORWARD(head,head,it,last){
        PpPrime_set_prop(it,prop);
    }
}

PP_CACHE_ALIGNED PpPrime_t* PpPrime_prime(PpPrime_t* vicC){
    register PpBool_t reverse=PP_FALSE;
    PpPrime_t* last=NULL;
    PpPrime_t* it=vicC;
    do{
        PpPrime_reset_prop(it,PPPRIME_TIME_FILLED);
        it->startT=0;
        it->endT=0;
        last=it;
        it=PP_PROBE_NEXT(it,reverse);
    }while(it!=it->head);//it is in cache
    //PP_PROBE_NEXT(it,reverse);
    if(reverse){
        return last;
    }else{
        return it;//it is head if we exited the loop
    }
}
//PROBE FUNCTIONS
PP_CACHE_ALIGNED  PpPrime_t* PpPrime_prime_i(PpPrime_t* vicC,int16_t up_to_i){
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    up_to_i-=1;
    if(!PpPrime_is_head(it)){//it is now in cache
        backward=PP_TRUE;//implcit Backward
    }
    PpPrime_reset_prop(it,PPPRIME_TIME_FILLED);
    do{
        if(up_to_i==0)break;
        it=PP_PROBE_NEXT(it,backward);
        //it is now longer in cache
        PpPrime_reset_prop(it,PPPRIME_TIME_FILLED);//it is now in cache
        up_to_i-=1;
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    //PP_PROBE_NEXT(it,PP_FALSE);
    //implicit backward (don't take return value to only forward)
    return it;
}
//PROBE FUNCTIONS
PP_CACHE_ALIGNED  PpPrime_t* PpPrime_prime_signal(PpPrime_t* vicC,int16_t up_to_i){
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    up_to_i-=1;
    if(up_to_i<=0) return it;
    if(!PpPrime_is_head(it)){//it is now in cache
        backward=PP_TRUE;//implcit Backward
    }
    do{
        if(up_to_i==0)break;
        it=PP_PROBE_NEXT(it,backward);

        //it is now longer in cache
        up_to_i-=1;
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    //PP_PROBE_NEXT(it,PP_FALSE);
    //implicit backward (don't take return value to only forward)
    return it;
}

//PROBE FUNCTIONS
PP_CACHE_ALIGNED  PpPrime_t* PpPrime_prime_fast(PpPrime_t* vicC){
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    if(!PpPrime_is_head(it)){//it is now in cache
        backward=PP_TRUE;//implcit Backward
    }
    do{
        it=PP_PROBE_NEXT(it,backward);//it is already in cache
        //it is now longer in cache
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    //implicit backward (don't take return value to only forward)
    //PP_PROBE_NEXT(it,PP_FALSE);
    return it;
}

PP_CACHE_ALIGNED  PpPrime_t* PpPrime_prime_fast_worried(PpPrime_t* vicC){
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    //ensure that prime entries are all in cache and did not self-evict
    //sensibly longer
    size_t curr_extent=0,i=0;
    if(!PpPrime_is_head(it)){//it is now in cache
        backward=PP_TRUE;//implcit Backward
    }
    do{
        curr_extent+=1;
        it=vicC;i=0;
        while(i<curr_extent){//going further and further until we reach the end of the prime set
            it=PP_PROBE_NEXT(it,backward);//it is already in cache
            i++;
        }
        //it is now longer in cache
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    it=vicC;
    do{
        it=PP_PROBE_NEXT(it,backward);//it is already in cache
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    //implicit backward (don't take return value to only forward)
    //PP_PROBE_NEXT(it,PP_FALSE);
    return it;
}


PP_CACHE_ALIGNED void PpPrime_init_one(PpPrime_t* vicC,PpPrime_t* prev,PpPrime_t* head,uint64_t id){
    vicC->head=head;
    vicC->prop=0;
    vicC->startT=0;
    vicC->endT=0;
    PpPrime_reset_prop(vicC,PPPRIME_TIME_FILLED);
    PpPrime_set_prop(vicC,PPPRIME_VALID);
    vicC->phy_addr=ppVirt_to_Phys(vicC);
    vicC->id=id;
    vicC->next=NULL;
    if(prev!=NULL){
        vicC->prev=prev;
        prev->next=vicC;
    }
    printf("prime@0x%lx;va=0x%lx\n",vicC->phy_addr,(size_t)vicC);
}

PP_CACHE_ALIGNED void PpPrime_init_chain(PpPrime_t* vicC){
    PPPRIME_FORWARD(vicC,vicC,it,last){
        it->head=vicC;
        it->prop=0;
        it->startT=0;
        it->endT=0;
        PpPrime_reset_prop(it,PPPRIME_TIME_FILLED);
        PpPrime_set_prop(it,PPPRIME_VALID);
        it->phy_addr=ppVirt_to_Phys(it);
        printf("prime@0x%lx;va=0x%lx\n",it->phy_addr,(size_t)it);
    }
}

PP_CACHE_ALIGNED void PpPrime_invalid(PpPrime_t* vicC){
    PpPrime_reset_prop(vicC,PPPRIME_VALID);
}


PP_CACHE_ALIGNED void PpPrime_swap(PpPrime_t* v1, PpPrime_t* v2){
        //swaping v1 and v2
        if(v1==v1->head || v2==v2->head || v2->head != v1->head || v1==v2){
            printf("PRIME SWAP ERROR\n");
            printf("v1@%lx:head=%lx\n",(size_t)v1,(size_t)v1->head);
            printf("v2@%lx:head=%lx\n",(size_t)v2,(size_t)v2->head);
            return;
        }
        PpPrime_t* prev_tmp,*next_tmp;
        
        if(v1->next==v2){
            v1->next=v2->next;
            v2->next=v1;
            v2->prev=v1->prev;
            v1->prev=v2;
        }else if(v2->next==v1){
            v2->next=v1->next;
            v1->next=v2;
            v1->prev=v2->prev;
            v2->prev=v1;
        }else{
            next_tmp=v1->next;
            v1->next=v2->next;
            v2->next=next_tmp;

            prev_tmp=v1->prev;
            v1->prev=v2->prev;
            v2->prev=prev_tmp;
        }
           

        //changing the element around
        v1->next->prev=v1;v1->prev->next=v1;
        v2->next->prev=v2;v2->prev->next=v2;

}
unsigned char reverse(unsigned char b,uint8_t max_b_p2) {
    uint8_t out=0;
    for(max_b_p2>>=1; max_b_p2>0; max_b_p2>>=1){
        out|=(b&0x1)? max_b_p2 : 0x0;
        b>>=1;
    }
    return out;
}
PP_CACHE_ALIGNED uint32_t PpPrime_get_length(PpPrime_t* vicC,PpBool_t include_ignore){
    uint32_t len=0;
    PPPRIME_FORWARD(vicC,vicC,it,last){
        if(!PpPrime_get_prop(it,PPPRIME_IGNORE_ENTRY)||include_ignore){
            len++;
        }
    }
    return len;
}

PP_CACHE_ALIGNED PpPrime_t** PpPrime_get_table(PpPrime_t* vicC,PpBool_t include_ignore){
    uint32_t len=PpPrime_get_length(vicC,include_ignore);
    PpPrime_t** table=malloc(sizeof(PpPrime_t*)*len);
    uint32_t i=0;
    PPPRIME_FORWARD(vicC,vicC,it,last){
        if(!PpPrime_get_prop(it,PPPRIME_IGNORE_ENTRY)||include_ignore){
            table[i]=it;
            i++;
        }
    }
    return table;
}
PP_CACHE_ALIGNED void PpPrime_tlru_shuffle(PpPrime_t* vicC){
    uint32_t len=PpPrime_get_length(vicC,PP_FALSE);
    PpPrime_t** table=PpPrime_get_table(vicC,PP_FALSE);
    uint32_t i=0;
    //we modify the backward order to alternate between the 2 side of a TLRU tree
    uint32_t v=len-1;
    uint32_t last_v=0;
    PpPrime_t* it=NULL;
    for(i=1;i<=len;i++){
       v=reverse(len-i,len);
       PpPrime_t* next=table[v];
       if(it!=NULL){
            it->prev=next;
            printf("SHUFFLE_TLRU[%hhu].prev->%hhu (%hhu)\n",last_v,v,len-i);
       }
       it=next;
       last_v=v;
    }
    free(table);
}


PP_CACHE_ALIGNED void PpPrime_shuffle(PpPrime_t* vicC,int count,unsigned int (*rand)(void)){
    uint32_t len=PpPrime_get_length(vicC,PP_FALSE);
    //ignoringL1 entries
    PpPrime_t** table=PpPrime_get_table(vicC,PP_FALSE);

    for(int i=0;i<count;){
        unsigned int r1=(rand()%(len-1))+1;
        //enfore r2!=r1 and r2!=0 
        unsigned int  r2=(((rand()-r1)%(len-2))+r1)%(len-1)+1;
        PpPrime_t* v1,*v2;
        v1=table[r1];
        v2=table[r2];
        PpPrime_swap(v1,v2);

        printf("v%u[%lx] and v%u[%lx] swaped\n",r1,(size_t)(v1),r2,(size_t)v2);
        i++;
    }
    free(table);
}

//join (suppose first and sec have no entry in common)
PpPrime_t* PpPrime_join(PpPrime_t* first,PpPrime_t* sec){
    PpPrime_t* new_head=first;
    PpPrime_t* last=sec->prev;
    PpPrime_t * curr=first;
    //going through first
    do{
        PpPrime_t* next=curr->next;
        PpPrime_prop_t p=curr->prop;
        PpPrime_init_one(curr,last,new_head,first->id);
        curr->prop=p;
        last=curr;
        //printf("PpPrime_join:%lx next:%lx\n",curr,next);
        curr=next;
    }while(curr!=first && curr!=NULL);
    //going through sec
    curr=sec;
    do{
        PpPrime_t* next=curr->next;
        PpPrime_prop_t p=curr->prop;
        PpPrime_init_one(curr,last,new_head,first->id);
        //printf("PpPrime_join:%lx next:%lx\n",curr,next);
        curr->prop=p;
        last=curr;
        curr=next;
        
    }while(curr!=first && curr!=NULL);//we replaced last entry by first
    //sec is already reacorded to the head
    return new_head;
}


//PROBE FUNCTIONS
PP_CACHE_ALIGNED  PpPrime_t* PpPrime_probe(PpPrime_t* vicC,int16_t up_to_i){
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    //accesing head to allow getting prop
    PP_PROBE_FUNCTION(&it->startT,&it->startT,&it->endT);
    up_to_i-=1;
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implcit Backward
    }
    do{
        if(up_to_i==0)break;
        //it=(backward)?it->prev:it->next;//it is already in cache
        it=PP_PROBE_NEXT(it,backward);
        //it is no longer in cache
        PP_PROBE_FUNCTION(&it->startT,&it->startT,&it->endT);
        up_to_i-=1;
    }while((backward && it!=it->head)||(!backward && it->next!=it->head));//it is in cache
    //PP_PROBE_NEXT(it,PP_FALSE);
    //implicit backward (don't take return value to only forward)
    return it;
}

PP_CACHE_ALIGNED  PpPrime_t* PpPrime_flushC(PpPrime_t* vicC){
    PpBool_t reverse __attribute__ ((unused)) =PP_FALSE;
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implcit Backward
    }
    if(backward){
        do{//backward
            it=it->prev;//it is already in cache
            //removing previous it from cache
            flush_clean(it->next);
            //it and previous it are not in cache
        }while(it!=it->head);//it is in cache
    }else{
        do{//forward
            it=it->next;//it is in in cache
            //removing previous it from cache
            flush_clean(it->prev);
            //it and previous it are not in cache
        }while(it->next!=it->head);//it is in cache
    }
    //flushing last it
    flush_clean(it);
    //implicit backward (don't take return value to only forward)
    return it;
}

PP_CACHE_ALIGNED  PpPrime_t* PpPrime_flushI(PpPrime_t* vicC){
    PpBool_t reverse __attribute__ ((unused)) =PP_FALSE;
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implcit Backward
    }
    if(backward){
        do{//backward
            it=it->prev;//it is already in cache
            //removing previous it from cache
            flush_invalidate(it->next);
            //it and previous it are not in cache
        }while(it!=it->head);//it is in cache
    }else{
        do{//forward
            it=it->next;//it is in in cache
            //removing previous it from cache
            flush_invalidate(it->prev);
            //it and previous it are not in cache
        }while(it->next!=it->head);//it is in cache
    }
    //flushing last it
    flush_invalidate(it);
    //implicit backward (don't take return value to only forward)
    return it;
}
PP_CACHE_ALIGNED  PpPrime_t* PpPrime_probe_flushC(PpPrime_t* vicC){
    PpBool_t reverse __attribute__ ((unused)) =PP_FALSE;
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    //accesing head to allow getting prop
    time_flush_clean(&it->startT,&it->startT,&it->endT);
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implcit Backward
    }
    if(backward){
        do{//backward
            it=it->prev;//it is already in cache
            //it is no longer in cache
            time_flush_clean(&it->startT,&it->startT,&it->endT);
        }while(it!=it->head);//it is in cache
    }else{
        do{//forward
            it=it->next;//it is in in cache
            //it is no longer in cache
            time_flush_clean(&it->startT,&it->startT,&it->endT);
        }while(it->next!=it->head);//it is in cache
    }
    //implicit backward (don't take return value to only forward)
    return it;
}
PP_CACHE_ALIGNED PpPrime_t* PpPrime_probe_flushI(PpPrime_t* vicC){
    PpBool_t reverse __attribute__ ((unused)) =PP_FALSE;
    PpBool_t backward=PP_FALSE;
    PpPrime_t* it=vicC;
    //accesing head to allow getting prop
    time_flush_invalidate(&it->startT,&it->startT,&it->endT);
    if(!PpPrime_is_head(it)){
        backward=PP_TRUE;//implcit Backward
    }
    if(backward){
        do{//backward
            it=it->prev;//it is already in cache
            //it is no longer in cache
            time_flush_invalidate(&it->startT,&it->startT,&it->endT);
        }while(it!=it->head);//it is in cache

    }else{
        do{//forward
            it=it->next;//it is in in cache
            //it is no longer in cache
            time_flush_invalidate(&it->startT,&it->startT,&it->endT);
        }while(it->next!=it->head);//it is in cache
    }
    //implicit backward (don't take return value to only forward)
    return it;
}
PpTime_t PpPrime_res_color_low=130;
PpTime_t PpPrime_res_color_high=225;
const char* PpPrime_res_color(PpTime_t d){
    if(d<PpPrime_res_color_low){
        return PP_HTXT_GREEN;
    }else if(d<PpPrime_res_color_high){
        return PP_HTXT_RED;
    }else{
        return PP_TXT_MAGENTA;
    }
}

PP_CACHE_ALIGNED void PpPrime_res(PpPrime_t* vicC,PpBool_t hide_ignore){
    const int N=8;
    printf("Result from VicC@%lx:\n",(size_t)vicC);
    printf("\t-startT=0x%lx, ",vicC->startT);
    printf("endT=0x%lx\n",vicC->prev->endT);
    int i=0;PpTime_t sum=0;PpTime_t max=0;
    int c=0;
    PPPRIME_FORWARD(vicC,vicC,it,last){
        PpBool_t ignore=PpPrime_get_prop(it,PPPRIME_IGNORE_ENTRY);
        if(!ignore || !hide_ignore)
        {
                if(i%N==0)
                    printf("\t-");
                PpTime_t d=(it->endT-it->startT);
                printf("%s[%i]:%lu%s, " PP_COLOR_RESET,
                PpPrime_res_color(d),i,d,(ignore)?"(i)":"");i++;
            if(!ignore){
                sum+=d;c++;
                max=(d>max)?d:max;
                if(i%N==0)
                    printf("\n");
            }
        }
    }   
    if (i%N!=0)
        printf("\n");
    PpTime_t avg=sum/c;
    printf("\t-sum:%lu, av:%lu, ",sum,avg);
    printf("max:%lu\n",max);
}

PP_CACHE_ALIGNED void PpPrime_dbg(PpPrime_t* vicC,PpCacheDescr_t* cache){
    PPPRIME_FORWARD(vicC,vicC,it,last){
        printf("victimC@%lx:\n",(size_t)it);
        printf("\t-head=0x%lx\n",(size_t)it->head);
        printf("\t-next=0x%lx\n",(size_t)it->next);
        printf("\t-prev=0x%lx\n",(size_t)it->prev);
        printf("\t-startT=0x%lx\n",it->startT);
        printf("\t-endT=0x%lx\n",it->endT);
        printf("\t-phy_addr=0x%lx\n",it->phy_addr);
        printf("\t-prop=0x%lx\n",(size_t)it->prop);
        if(cache!=NULL){
            printf("\t-index=0x%lx\n",PpCacheDescr_index(cache,it->phy_addr));
        }
    }
}