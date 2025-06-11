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
#include "pp_module/pp_module.h"


typedef unsigned long (*kallsyms_lookup_name_t)(const char *name);
extern kallsyms_lookup_name_t kallsyms_lookup_name_restored;
sys_attribute_t pp_init_victim;//victim1,victim2,...
sys_attribute_t pp_configure;//ASSOC,L1_ALIAS,VIC_UNCACHED,SHUFFLE_MODE,smcc_highjack
sys_attribute_t pp_launch;//write 1 to launch,return 1 when in process (return other value if error)
sys_attribute_t pp_init_result_vec;//write to acquire to configure the right number of entries
//read pp_init_result_vec to get the number of entries

//accessing these function stop the attack
sys_attribute_t pp_get_result_vec;//acquire one entry in buffer (return "" when everything is pulled)

sys_attribute_t pp_get_result_vec_all;//acquire multiple entry in buffer (return "" when everything is pulled)
//you first need to set the buffer size

sys_attribute_t pp_czoom_launch;

struct pp_module_s* pp_module=NULL;
void pp_km_init(void){
    pp_module=kmalloc(sizeof(struct pp_module_s),0);
    memset(pp_module,0,sizeof(struct pp_module_s));
    pp_module->cache=NULL;
    pp_module->prime_sets=NULL;
    pp_module->task=NULL;
    pp_module->attack_status=PP_ATTACK_STOPPED;
    pp_module->get_result_vec_all_buff_size=0;

    init_sys_interface(&pp_init_victim,"pp_init_victim",pp_init_victim_show,pp_init_victim_store,pp_module);
    init_sys_interface(&pp_configure,"pp_configure",pp_configure_show,pp_configure_store,pp_module);
    init_sys_interface(&pp_launch,"pp_launch",pp_launch_show,pp_launch_store,pp_module);
    init_sys_interface(&pp_init_result_vec,"pp_init_result_vec",pp_init_result_vec_show,pp_init_result_vec_store,pp_module);
    init_sys_interface(&pp_get_result_vec,"pp_get_result_vec",pp_get_result_vec_show,pp_get_result_vec_store,pp_module);
    init_sys_interface(&pp_get_result_vec_all,"pp_get_result_vec_all",pp_get_result_vec_all_show,pp_get_result_vec_all_store,pp_module);
    init_sys_interface(&pp_czoom_launch,"pp_czoom_launch",pp_czoom_launch_show,pp_czoom_launch_store,pp_module);
    printk(KERN_INFO "PP_KERN_MODULE: initialized\n");
}


void pp_km_exit(void){
    if(pp_module)
        kfree(pp_module);
    printk(KERN_INFO "Goodbye,PP module World!\n");
}
