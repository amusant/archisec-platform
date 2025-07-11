#include <linux/kallsyms.h>
#include <linux/vmalloc.h>
#include <linux/log2.h>
#include <linux/irq.h>
#include <linux/kernel.h>
#include "../main.h"
#include <linux/interrupt.h>
#include <linux/spinlock.h>
#include <linux/irqchip/arm-gic-v3.h>
#include <asm-generic/irq.h>
#include <linux/kstrtox.h>
#include <linux/errno.h>
#include "../ppc/pp.h"


//attack status
#define PP_ATTACK_WORKING 1
#define PP_ATTACK_STOPPED 0
#define PP_ATTACK_TLB_REFRESH_LOOP 2
#define PP_ATTACK_HIGHJACK_PENDING 3
#define PP_ATTACK_HIGHJACKED 4
#define PP_ATTACK_HIGHJACKED_IRQ_SENT 5
#define PP_ATTACK_TABLE_FULL 6
#define PP_ATTACK_HIGHJACKED_TABLE_FULL 7
#define PP_ATTACK_ERROR -1


//PP_config
#define PP_PROBE_MODE_NONE 0
#define PP_PROBE_MODE_REVERSE 1
#define PP_PROBE_MODE_OVERPRIME 2
#define PP_PROBE_MODE_PREPRIME 4 //PRIME before probing (if false prime after probing)
typedef struct pp_module_s  pp_module_t ;
typedef int (hj_func_t(pp_module_t* ));
struct pp_module_s{
    //attack thread
    volatile int attack_status;
    struct task_struct* attack_thread;

    PpCacheDescr_t *cache;
    PpTask_t* task;
    PpPrime_t** prime_sets;
    size_t prime_count;

    //victims
    char** victims_codes;
    size_t victims_count;

    PpFullResult_t* result_vector;
    size_t result_vector_cache_ind;
    size_t result_count;
    size_t pending_result_entry;
    size_t final_result_entry;

    size_t get_result_vec_all_buff_size;

    //CacheZoom
    volatile int czoom_status;
    struct pp_config_s{
        uint16_t assoc;
        uint16_t l1_alias;
        PpBool_t vic_uncached;
        char* shuffle_mode;
        PpBool_t smcc_highjack;//when enable sending ipi will scan all the victims
        //the highjack is only setup when launching_thread 
        uint64_t probe_mode;
        int attack_cpu;
        int victim_cpu;
        int attack_cache_unstucker;
        int victim_cache_unstucker;//
        size_t attack_slow_down;
    }pp_config;
    hj_func_t* hj_pre_entry_func;
    hj_func_t* hj_post_entry_func;
    size_t last_smcc_entry;
    struct pp_czoom_config_s
    {
        int target_cpu;
        int running_cpu;
        size_t delay;
        int smcc_hj_period;
    }czoom_config;
    
};
//PP config
PpBool_t pp_config_reverse(struct pp_module_s* ptr);
PpBool_t pp_config_overprime(struct pp_module_s* ptr);
PpBool_t pp_config_preprime(struct pp_module_s* ptr);

//initialized an addr list
//victim1,victim2,...
//0xfff,0xddd
ssize_t pp_init_victim_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf);
ssize_t pp_init_victim_store(struct kobject *kobj, 
                               sys_attribute_t *attr, const char *buf,size_t len);

//initalized the configuration
//ASSOC,L1_ALIAS,VIC_UNCACHED,SHUFFLE_MODE,smcc_highjack,reverse,attack_cpu
ssize_t pp_configure_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf);
ssize_t pp_configure_store(struct kobject *kobj, 
                               sys_attribute_t *attr, const char *buf,size_t len);
//write 1 to launch,return 1 when in process (return other value if error)
ssize_t pp_launch_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf);
ssize_t pp_launch_store(struct kobject *kobj, 
                               sys_attribute_t *attr, const char *buf,size_t len) ;

//write to acquire to configure the right number of entries
//read pp_init_result_vec to get the number of entries
ssize_t pp_init_result_vec_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf);                              
ssize_t pp_init_result_vec_store(struct kobject *kobj, 
                               sys_attribute_t *attr, const char *buf,size_t len);

//acquire one entry in buffer (return "" when everything is pulled)
//accessing this function stop the attack
ssize_t pp_get_result_vec_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf);                              
ssize_t pp_get_result_vec_store(struct kobject *kobj, 
                               sys_attribute_t *attr, const char *buf,size_t len);   

//acquire one entry in buffer (return "" when everything is pulled)
//accessing this function stop the attack
ssize_t pp_get_result_vec_all_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf);                              
ssize_t pp_get_result_vec_all_store(struct kobject *kobj, 
                               sys_attribute_t *attr, const char *buf,size_t len);   

//launch a "cache zoom"-inspired thread that sends IPI to indicated CPU
//write "target_cpu,running_cpu" to start the thread
//write "" to stop the thread
//read give the current status of the czoom thread
ssize_t pp_czoom_launch_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf);                              
ssize_t pp_czoom_launch_store(struct kobject *kobj, 
                               sys_attribute_t *attr, const char *buf,size_t len);   