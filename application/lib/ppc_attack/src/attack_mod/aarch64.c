#include "main.h"
#include <linux/log2.h>
//alow acces with PMUSERENR_EL0 -> set bit 0
void set_pmuserenr(uint64_t value){
  
  asm volatile("MSR PMUSERENR_EL0, %0" : : "r" (value));
}
uint64_t get_pmuserenr(void){
  uint64_t value;
  asm volatile("MRS %0, PMUSERENR_EL0" : "=r" (value));
  return value;
}
 ssize_t pmuserenr_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    return sprintf(buf, "%llx\n", get_pmuserenr());
} 

uint32_t read_clidr(void){
    uint32_t out=0;
    asm("MRS %0,CLIDR_EL1":"=r"(out));
    return out;
}
uint32_t read_ccsidr(void){
    uint32_t out=0;
    
    return out;
}
uint32_t get_ccsidr(uint32_t csselr){
    uint32_t out=0;
    asm(
    "MSR CSSELR_EL1,%1\n"
    "MRS %0,CCSIDR_EL1\n"
    :"=r"(out):"r"(csselr):);
    return out;
}
void set_csselr(uint64_t val){
    
}

uint32_t cpu(void){
    return smp_processor_id();//get_cpu();
}

 ssize_t clidr_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    return sprintf(buf, "%x\n", read_clidr()); 
} 
 ssize_t ccsidr_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    uint32_t csselr=(uint64_t)attr->param;;
    return sprintf(buf, "%x\n", get_ccsidr(csselr)); 
} 

struct dis_int_state_s{
    int disabled;
    unsigned int flags;
    unsigned int spin_flags;
};
struct dis_int_state_s * dis_int_state;
int dis_int_state_count=0;

struct dis_int_state_s * get_dis_int_state(int cpu_i){
    if((cpu_i+1)>dis_int_state_count){
        size_t s=(cpu_i+1)*sizeof(*dis_int_state);
        if(dis_int_state_count==0){
            dis_int_state=kmalloc(s,GFP_KERNEL | __GFP_COMP);
            dis_int_state_count=cpu_i+1;
        }else{
            dis_int_state=krealloc(dis_int_state,s,GFP_KERNEL | __GFP_COMP);
            dis_int_state_count=cpu_i+1;
        }
    }
    return &dis_int_state[cpu_i];
}
void disable_interrupt(int disable){
    int cpu_i=cpu();

    struct dis_int_state_s *d_i_s=get_dis_int_state(cpu_i);
    if (disable){
        local_irq_save(d_i_s->flags);
        //spin_lock_irqsave(d_i_s->spin_flags);
        d_i_s->disabled=1;
    }else{
        if(d_i_s->disabled){
            local_irq_restore(d_i_s->flags);
            //spin_lock(d_i_s->spin_flags);
        }
    }
}



 ssize_t pmuserenr_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const  char *buf,size_t len)
{ 
    if(len<1){
        return len;
    }
    if(strncmp("1",buf,1)==0){
        //pr_info("PMU activated for EL0 for cpu=%x\n",cpu());
        set_pmuserenr(1);
        return len;
    }else if(strncmp("0",buf,1)==0){
        //pr_info("PMU disabled for EL0 for cpu=%x\n",cpu());
        set_pmuserenr(0);
        return len;
    }
    return len;
} 

 ssize_t disable_interrupt_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const  char *buf,size_t len)
{ 
    if(len<1){
        return len;
    }
    if(strncmp("1",buf,1)==0){
        pr_info("interrupt disabled for EL0 for cpu=%x\n",cpu());
        disable_interrupt(1);
        return len;
    }else if(strncmp("0",buf,1)==0){
        pr_info("interrupt enabled for EL0 for cpu=%x\n",cpu());
        disable_interrupt(0);
        return len;
    }
    return len;
} 
ssize_t disable_interrupt_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    struct dis_int_state_s *d_i_s=get_dis_int_state(cpu());
    return sprintf(buf, "%x\n", d_i_s->disabled);
}

ssize_t dc_csw_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    return 0;
}

#define LINELEN 5
inline void dc_csw(uint32_t set,uint32_t way,uint32_t  assoc,uint32_t level){
    
        uint64_t xt=0;
        //level
        xt|=((level&0x7)<<1);
        //way
        xt|=(way&(assoc-1))<<(32-ilog2(assoc));
        //set
        xt|=(set)<<(LINELEN);
        //printk(KERN_INFO "DC CSW %lx\n", xt);
        asm volatile(
        "DC CISW, %[Xt]\n"
        ::[Xt]"r"(xt):);
}
static void flush_level(uint32_t level,char iord){
    //level=level-1 (l1-> 0, l2 -> 1)
    uint32_t set,way;
    uint32_t clidr,ccsidr,max_set,assoc;
    
    clidr=read_clidr();
    if(((clidr>>(level*3))&0x7)==0x4){
        //unified
        ccsidr=get_ccsidr((level<<0x1ul));
    }else{
        //split cache
        ccsidr=get_ccsidr((level<<0x1ul)|(iord&0x1));
        //0 => Data or unified 
        //0x1 => instruction
    }
    
    //max set
    max_set=((ccsidr>>13)&0x7fff)+1;
    // assoc
    assoc=((ccsidr>>3)&0x2ff)+1;
    //printk(KERN_INFO "flush level %i,(%x) set:%u,a:%u\n", level,ccsidr,max_set,assoc);
    for(set=0;set<max_set;set++){
        for(way=0;way<assoc;way++){
            dc_csw(set,way,assoc,level);
        }
    }
    
}
static void flush_all(void){
    uint32_t max_level=0,level;
    uint32_t clidr;
    clidr=read_clidr();
    //max_level
    //printk(KERN_INFO "flush all caches\n");
    while(((clidr>>(max_level*3))&0x7)>0){
        max_level++;
    }

    asm("IC IALLUIS");
    for(level=0;level<max_level;level++){
        flush_level(level,0);   
    }
}

static ssize_t dc_csw_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const char *buf,size_t len)
{ 
    if(len<1){
        return len;
    }
    //whatever is written we'll just flush all caches

    flush_all();

    return len;
} 

sys_attribute_t clidr_attr;
sys_attribute_t cssidr_l1d;
sys_attribute_t cssidr_l1i;
sys_attribute_t cssidr_l2;
sys_attribute_t pmuserenr;
sys_attribute_t disable_inter;
sys_attribute_t dc_csw_all;

void aarch64_km_init(void){
    // Must run in kernel mode
    // Assumptions: L1 (instructions + data), L2 (check your CPU manual)
    printk(KERN_INFO "clidr  = %08x\n", read_clidr());
    set_csselr(0);
    printk(KERN_INFO "ccsidr L1 data cache = %08x\n", get_ccsidr(0));
    set_csselr(1);
    printk(KERN_INFO "ccsidr L1 instruction cache = %08x\n", get_ccsidr(1));
    set_csselr(2);
    printk(KERN_INFO "ccsidr L2 unified = %08x\n", get_ccsidr(2));



    
    init_sys_interface(&clidr_attr,"clidr",clidr_show,NULL,(void*)-1);
    init_sys_interface(&cssidr_l1i,"ccsidr_l1i",ccsidr_show,NULL,(void*)1);
    init_sys_interface(&cssidr_l1i,"ccsidr_l1d",ccsidr_show,NULL,(void*)0);
    init_sys_interface(&cssidr_l2,"ccsidr_l2",ccsidr_show,NULL,(void*)2);
    init_sys_interface(&pmuserenr,"pmuserenr",pmuserenr_show,pmuserenr_store,(void*)NULL);
    init_sys_interface(&dc_csw_all,"dc_csw_all",dc_csw_show,dc_csw_store,(void*)NULL);
    init_sys_interface(&disable_inter,"disable_interrupt",disable_interrupt_show,disable_interrupt_store,(void*)NULL);
}

void aarch64_km_exit(void){
    printk(KERN_INFO "Goodbye,AARCH64 World!\n");
}

