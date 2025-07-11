#include "main.h"
#include <linux/kallsyms.h>
#include <linux/vmalloc.h>
#include <linux/log2.h>
#include <linux/irq.h>
#include <linux/kernel.h>
#include <linux/interrupt.h>
#include <linux/spinlock.h>
#include <linux/irqchip/arm-gic-v3.h>
#include <asm-generic/irq.h>
#include <linux/kstrtox.h>
#include <linux/errno.h>
//#include <stdlib.h>
struct opti_s{
    int enable;
    size_t CPUACTLR_EL1;
    spinlock_t lock;
    unsigned long flags;
    int victim;
    int blocked;
    int cpu;
};
struct attack_s{
    struct opti_s attack;
    struct opti_s victim;
};
uint32_t cpu(void);
void disable_IRQ(unsigned int irq, int debug){
    if(debug){
        printk(KERN_INFO "attack mod disable irq=%i\n",irq);
    }
    disable_irq(irq);
    disable_percpu_irq(irq);
}
void enable_IRQ(unsigned int irq, int debug){
    if(debug){
        printk(KERN_INFO "attack mod enable irq=%i\n",irq);
    }
    enable_irq(irq);
    enable_percpu_irq(irq,IRQ_TYPE_NONE);//use default
}
void opti_enable(struct opti_s* ptr,unsigned long v){
    ptr->cpu=cpu();
    if(ptr->victim)
        printk(KERN_INFO "update CPU=%i(v=%i)\n",ptr->cpu,ptr->victim);
    if(ptr->blocked){
        if(ptr->victim)
            printk(KERN_INFO "Block attack mod (v=%i)\n",ptr->victim);
        return;
    }
    ptr->enable=1;
    if(ptr->victim)
        printk(KERN_INFO "Enabling attack mod (v=%i)\n",ptr->victim);
    //preempt_disable();
    //spin_lock_irqsave (&ptr->lock,ptr->flags);
    local_irq_disable();
    disable_IRQ(23,ptr->victim);
    //Disabling IPI
    disable_IRQ(2,ptr->victim);
    disable_IRQ(3,ptr->victim);
    disable_IRQ(5,ptr->victim);
    disable_IRQ(0,ptr->victim);
    disable_IRQ(4,ptr->victim);
    disable_IRQ(6,ptr->victim);
    if(v>1)
        disable_IRQ(1,ptr->victim);
    else if(ptr->victim){
        disable_IRQ(1,ptr->victim);
    }
    asm (
    "MRS x0,SCTLR_EL1\n"
    "ORR x0,x0,#(1<<9)\n"
    "MSR SCTLR_EL1, x0\n");
    //irq_mask(23);
    //disable_irq();
    //asm("MRS %0,S3_1_c15_c2_0":"=r"(ptr->CPUACTLR_EL1));
    //asm("MSR S3_1_c15_c2_0,%0"::"r"(ptr->CPUACTLR_EL1
    //|(1ull<<(56))));
        
}
//disable attack optimisation
void opti_disable(struct opti_s* ptr){
    int i=0;
    if(!ptr->enable){
        return;
    }

    ptr->enable=0;
    local_irq_enable();
    printk(KERN_INFO "Disabling attack mod\n");
    enable_IRQ(23,ptr->victim);
    for(i=0;i<7;i++){
        enable_IRQ(i,ptr->victim);
    }
    //irq_unmask(23);
    //spin_unlock_irqrestore (&ptr->lock,ptr->flags);
    //preempt_enable();
    //enable_irq();
    //asm("MSR S3_1_c15_c2_0,%0"::"r"(ptr->CPUACTLR_EL1));
}

static ssize_t opti_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const char *buf,size_t len)
{ 
    struct opti_s* ptr=attr->param; int r=0;char* buf_null=NULL;
    unsigned long v=0;
    if(len<1){
        return len;
    }
    buf_null=kvmalloc(len+1,0);
    memcpy(buf_null,buf,len);
    buf_null[len]='\0';
    r=kstrtoul(buf_null,0,&v);
    //printk(KERN_INFO "attack mod:%i,r:%i,l:%li,%s\n",v,r,len,buf_null);
    if(v>0){
        //enabling Optimsation
         opti_enable(ptr,v);
       return len;
    }else if(strncmp("0",buf,1)==0){
        //disabling optimisation
        opti_disable(ptr);
        return len;
    }
    kfree(buf_null);
    return len;
} 
static ssize_t block_opti_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const char *buf,size_t len)
{ 
    struct opti_s* ptr=attr->param;
    if(len<1){
        return len;
    }
    
    if(strncmp("1",buf,1)==0){
        ptr->blocked=1;
    }else if(strncmp("0",buf,1)==0){
        //disabling optimisation
        ptr->blocked=0;
    }
    printk(KERN_INFO "block_opti(v=%i) block=%i\n",ptr->victim,ptr->blocked);
    return len;
} 
 extern void (*arch_send_call_function_single_ipi_p)(int cpu);
char buf_null[10];
static ssize_t unstuck_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const char *buf,size_t len)
{ 
    long cpu=0; int r=0;
    struct attack_s* ptr=attr->param;
    if(len<1){
        return len;
    }
    //printk(KERN_INFO "unstucking\n");
    memcpy(buf_null,buf,len);
    buf_null[len]='\0';
    r=kstrtol(buf_null,0,&cpu);
    arch_send_call_function_single_ipi_p(ptr->victim.cpu);
    //printk(KERN_INFO "block_opti(v=%i) block=%i\n",ptr->victim,ptr->blocked);
    asm volatile("IC IALLU\n");
    asm volatile("dsb SY\nISB\n");

    return len;
} 



static ssize_t opti_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    struct opti_s* ptr=attr->param;
    return sprintf(buf, "%i\n", ptr->enable);
} 
static ssize_t block_opti_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    struct opti_s* ptr=attr->param;
    return sprintf(buf, "%i\n", ptr->blocked);
} 
static ssize_t unstuck_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    return 0;
} 
sys_attribute_t opti;
sys_attribute_t vopti;
sys_attribute_t vopti_block;
sys_attribute_t unstuck;

typedef unsigned long (*kallsyms_lookup_name_t)(const char *name);
extern kallsyms_lookup_name_t kallsyms_lookup_name_restored;
void attack_km_init(void){
    struct attack_s* attack_ptr=vmalloc(sizeof(struct attack_s));
    attack_ptr->attack.enable=0;
    attack_ptr->attack.victim=0;
    attack_ptr->victim.enable=0;
    attack_ptr->victim.victim=1;
    attack_ptr->victim.blocked=0;
    attack_ptr->attack.blocked=0;
    init_sys_interface(&opti,"opti",opti_show,opti_store,(void*)&attack_ptr->attack);
    init_sys_interface(&vopti,"vopti",opti_show,opti_store,(void*)&attack_ptr->victim);
    init_sys_interface(&vopti_block,"block_vopti",block_opti_show,block_opti_store,(void*)&attack_ptr->victim);
    init_sys_interface(&unstuck,"unstuck",unstuck_show,unstuck_store,(void*)attack_ptr);
    printk(KERN_INFO "Unstuck fn:%lx, \n",unstuck_store);
}


void attack_km_exit(void){
    printk(KERN_INFO "Goodbye,AARCH64 World!\n");
}
