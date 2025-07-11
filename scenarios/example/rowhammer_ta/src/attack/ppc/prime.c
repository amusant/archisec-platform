#include "prime.h"


PP_CACHE_ALIGNED PpPrime_t* PpPrime_prime(PpPrime_t* vicC){
    register PpBool_t reverse=PP_FALSE;
    PpPrime_t* last=NULL;
    PPPRIME_FORWARD(vicC,vicC,it,in_last){
        PpPrime_reset_prop(it,PPPRIME_TIME_FILLED);
        it->startT=0;
        it->endT=0;
        it->phy_addr=ppVirt_to_Phys(it);
        if(PpPrime_is_head(it))
            reverse=PpPrime_get_prop(it,PPPRIME_REVERSE_DIR);
        last=it;
    }
    if(reverse){
        return last;
    }else{
        return vicC->head;
    }
}

PP_CACHE_ALIGNED void PpPrime_init_one(PpPrime_t* vicC,PpPrime_t* prev,PpPrime_t* head,PpAddr_t victim_addr){
    vicC->head=head;
    vicC->prop=0;
    vicC->startT=0;
    vicC->endT=0;
    PpPrime_reset_prop(vicC,PPPRIME_TIME_FILLED);
    PpPrime_set_prop(vicC,PPPRIME_VALID);
    vicC->phy_addr=ppVirt_to_Phys(vicC);
    vicC->victim_addr=victim_addr;
    vicC->next=NULL;
    if(prev!=NULL){
        vicC->prev=prev;
        prev->next=vicC;
    }
    printf("prime@%lx;va=%lx\n",vicC->phy_addr,(size_t)vicC);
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
        printf("prime@%lx;va=%lx\n",it->phy_addr,(size_t)it);
    }
}

PP_CACHE_ALIGNED void PpPrime_invalid(PpPrime_t* vicC){
    PpPrime_reset_prop(vicC,PPPRIME_VALID);
}

PP_CACHE_ALIGNED void PpPrime_dbg(PpPrime_t* vicC,PpCacheDescr_t* cache){
    PPPRIME_FORWARD(vicC,vicC,it,last){
        printf("victimC@%lx:\n",(size_t)it);
        printf("\t-head=%lx\n",(size_t)it->head);
        printf("\t-next=%lx\n",(size_t)it->next);
        printf("\t-prev=%lx\n",(size_t)it->prev);
        printf("\t-startT=%lx\n",it->startT);
        printf("\t-endT=%lx\n",it->endT);
        printf("\t-phy_addr=%lx\n",it->phy_addr);
        printf("\t-prop=%lx\n",(size_t)it->prop);
        if(cache!=NULL){
            printf("\t-index=%lx\n",PpCacheDescr_index(cache,it->phy_addr));
        }
    }
}