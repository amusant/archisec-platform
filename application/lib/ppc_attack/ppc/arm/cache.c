#include "cache.h"
#include "asm.h"
PpCacheDescr_t* PpCacheDescr_ARMinit(PpCacheLevel_t level,size_t size,uint32_t assoc,PpCacheDescr_t* pushed_on){
    return PpCacheDescr_init(level,size,assoc,64,pushed_on);
}


PpCacheDescr_t* PpCacheDescr_init_ccsidr(uint32_t ccsidr,PpCacheLevel_t level,PpCacheDescr_t* first_desc){
    uint32_t set_count,assoc,line,size;
    line=64;//fixed
    assoc=((ccsidr>>3)&0x2ff)+1;
    set_count=((ccsidr>>13)&0x7fff)+1;
    size=(set_count*assoc)*line;//
    return PpCacheDescr_init(level,size,assoc,line,first_desc);
}
int clidr_max_lvl(size_t clidr){
    int i=0;
    for(i=0;i<7;i++){
        if(((0x7)&(clidr>>(i*3)))==0){
            break;
        }
    }
    return i;
}
int clidr_ctype(size_t clidr,int i){
    return (clidr>>(i*3))&0x7;
}

//level==0 -> l1
//level==1 -> l2
PpCacheDescr_t* PpCacheDescr_init_clidr(uint32_t clidr,int lvl,PpCacheDescr_t* first_desc){
    int ctype=clidr_ctype(clidr,lvl);
    int csselr=0;int DorI=0;int clvl=0;uint32_t ccsidr;
    PpCacheDescr_t* last_desc __attribute__ ((unused)) = NULL;
    if(ctype==0x0)//no cache
        return NULL;
    if(ctype==0x01){//only instruction
        DorI=1;//setting 1 for instruction (0=> unified or data)
    }
    while(2>DorI){
      csselr=(lvl<<1)|DorI;
      asm("MSR CSSELR_EL1,%1\n"
        "MRS %0,CCSIDR_EL1\n"
        :"=r"(ccsidr):"r"(csselr):);
        clvl=lvl+1-DorI;//L1I==0, L1D->1, L2->2 ...
        last_desc=PpCacheDescr_init_ccsidr(ccsidr,clvl,first_desc);
        if(!first_desc)
            first_desc=last_desc;
        if(ctype!=0x11)//separete cache level
            break;
        if(lvl>0){
            //seperate cache are not supported for level>0
            break;
        }
        DorI+=1;//passing to instruction
    }
    return first_desc;
}

PpCacheDescr_t* PpCacheDescr_sysreg_arm(void){
    PpCacheDescr_t* first_desc=NULL;
    PpCacheDescr_t* last_desc __attribute__ ((unused)) = NULL;
     int i=0; int level;
    uint32_t clidr __attribute__ ((unused));
    asm("MRS %0,CLIDR_EL1":"=r"(clidr));
    level=clidr_max_lvl(clidr);
    while(i<level){
        last_desc=PpCacheDescr_init_clidr(clidr,i,first_desc);
        if(!first_desc)
            first_desc=last_desc;
        i+=1;
    }
    return first_desc;
}
#ifndef MODULE 
uint32_t attack_ko_sys(const char* sys_path){
    uint32_t out;
    FILE* fp = fopen(sys_path,"r");
    char buff[32];
    size_t len=fread(buff,1,32,fp);
    buff[len]=0;
    fclose(fp);
    sscanf(buff,"%x",&out);
    return out;
}

PpCacheDescr_t* PpCacheDescr_attack_ko_arm(void){
    PpCacheDescr_t* first_desc=NULL;
    PpCacheDescr_t* last_desc __attribute__ ((unused)) = NULL;
    //
    uint32_t clidr __attribute__ ((unused));
    clidr=attack_ko_sys("/sys/kernel/attack/clidr");
    uint32_t ccsidr_l1i=attack_ko_sys("/sys/kernel/attack/ccsidr_l1i");
    uint32_t ccsidr_l1d=attack_ko_sys("/sys/kernel/attack/ccsidr_l1d");
    uint32_t ccsidr_l2=attack_ko_sys("/sys/kernel/attack/ccsidr_l2");

    first_desc=PpCacheDescr_init_ccsidr(ccsidr_l1i,PP_L1I,first_desc);
    last_desc=PpCacheDescr_init_ccsidr(ccsidr_l1d,PP_L1D,first_desc);
    last_desc=PpCacheDescr_init_ccsidr(ccsidr_l2,PP_L2,first_desc);
    return first_desc;
}

void PpCacheDescr_ko_clean(PpCacheDescr_t* cache,uint16_t index,uint8_t way){
    uint64_t xt=flush_index_way(index,way,cache->level-1,cache->assoc_bits,cache->line_bits);
    const char* sys_path="/sys/kernel/attack/dc_csw";
    FILE* f=fopen(sys_path,"w+");
    char buff[20];
    size_t len=sprintf(buff,"%lx",xt);
    fwrite(buff,1,len,f);
    fclose(f);
}
void PpCacheDescr_ko_clean_allway(PpCacheDescr_t* cache,uint16_t index){
    for(uint8_t way=0;way<cache->assoc;way++)
        PpCacheDescr_ko_clean(cache,index,way);
}

#endif