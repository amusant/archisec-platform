#include "main.h"
sys_attribute_t preempt_enable_sysfs;
int preempt_enable_sysfs_state=1;
static ssize_t preempt_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const  char *buf,size_t len){

    if(strncmp("1",buf,1)==0){
        //pr_info("PMU activated for EL0 for cpu=%x\n",cpu());
        preempt_enable();
        preempt_enable_sysfs_state=1;
        return len;
    }else if(strncmp("0",buf,1)==0){
        //pr_info("PMU disabled for EL0 for cpu=%x\n",cpu());
        preempt_disable();
        preempt_enable_sysfs_state=0;
        return len;
    }
    return len;
}
static ssize_t preempt_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    return sprintf(buf, "%x\n", preempt_enable_sysfs_state); 
} 


void prempt_km_init(void){
    init_sys_interface(&preempt_enable_sysfs,"preempt_enable",preempt_show,preempt_store,(void*)NULL);
}