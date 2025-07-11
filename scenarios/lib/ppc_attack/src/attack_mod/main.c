//#include <asm/cachetype.h>
#include "main.h"
#include <linux/log2.h>
#include <linux/kallsyms.h>


MODULE_LICENSE("GPL");
MODULE_AUTHOR("Abc defg");
MODULE_DESCRIPTION("Many things for ARCHISEC");
MODULE_VERSION("0.01");


int init_sys_interface(sys_attribute_t*attr,char* name,show_func_t show,
    store_func_t store,void* param){
    int error=0;
    attr->attr.name=name;
    if(!store){
        attr->attr.mode=0444;
    }else{
        attr->attr.mode=0666;
    }
    
    attr->show=show;
    attr->store=store;
    attr->param=param;
    error=sysfs_create_file(mymodule,(void*) attr);
    if (error) { 
        pr_info("failed to create %s "
                "in /sys/kernel/attack\n",name); 
    }
    return error;
}


extern void aarch64_km_init(void);
extern void aarch64_km_exit(void);
extern int  uncached_ram_init(void);
extern void uncached_ram_exit(void);
extern void prempt_km_init(void);
void attack_km_init(void);
void attack_km_exit(void);
void kallsym_probe_init(void);

void pp_km_init(void);
void pp_km_exit(void);

struct kobject *mymodule; 
extern char dc_csw_show[];
//extern void module_init(void);
static int __init lkm_example_init(void) {
    printk("compile: gcc "__VERSION__":"__DATE__":" __TIME__ "\n");
    
    mymodule = kobject_create_and_add("attack", kernel_kobj); 
    if (!mymodule) 
        return -ENOMEM; 
    size_t __module_base =dc_csw_show;
    pr_info("attack_mod: initialised @%llx\n",__module_base-0x4000);
    pr_info("init_module @%llx\n",init_module);
    pr_debug("debug enabled\n");
    aarch64_km_init();
    kallsym_probe_init();
    prempt_km_init();
    attack_km_init();
    uncached_ram_init();
    pp_km_init();
    return 0;
 
}

static void __exit lkm_example_exit(void) {
    printk(KERN_INFO "Goodbye, World!\n");
    uncached_ram_exit();
    aarch64_km_exit();
    attack_km_init();
    kobject_put(mymodule);
}

module_init(lkm_example_init);
module_exit(lkm_example_exit);
