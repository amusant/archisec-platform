#include "pp_module.h"
#include <linux/mm.h>
//configuring PP module
//ASSOC,L1_ALIAS,VIC_UNCACHED,SHUFFLE_MODE,smcc_highjack


PP_CACHE_ALIGNED PpBool_t pp_config_reverse(struct pp_module_s* ptr){
    return ptr->pp_config.probe_mode&PP_PROBE_MODE_REVERSE;
}
PP_CACHE_ALIGNED PpBool_t pp_config_overprime(struct pp_module_s* ptr){
    return ptr->pp_config.probe_mode&PP_PROBE_MODE_OVERPRIME;
}
PP_CACHE_ALIGNED PpBool_t pp_config_preprime(struct pp_module_s* ptr){
    return ptr->pp_config.probe_mode&PP_PROBE_MODE_PREPRIME;
}


char get_config_string_local_buf[200];
char* get_config_string(struct pp_module_s* ptr){
    //non-reentrant /!\ 
    get_config_string_local_buf[0]='\0';
    size_t local_len=snprintf(get_config_string_local_buf,
     200,
    "%u,%u,%lu,%s,%lu,%lu,%i,%i,%i,%i,%lu",
        ptr->pp_config.assoc,
        ptr->pp_config.l1_alias,
        ptr->pp_config.vic_uncached,
        ptr->pp_config.shuffle_mode,
        ptr->pp_config.smcc_highjack,
        ptr->pp_config.probe_mode,
        ptr->pp_config.attack_cpu,
        ptr->pp_config.victim_cpu,
        ptr->pp_config.attack_cache_unstucker,
        ptr->pp_config.victim_cache_unstucker,
        ptr->pp_config.attack_slow_down
    );
    return get_config_string_local_buf;
}

ssize_t snprintf_config_string(char* buf, size_t len,char* format, struct pp_module_s* ptr){
    char local_buf[200];
    size_t local_len=snprintf(local_buf, 200,
    "%u,%u,%lu,%s,%lu,%lu,%i,%i,%i,%i,%lu",
        ptr->pp_config.assoc,
        ptr->pp_config.l1_alias,
        ptr->pp_config.vic_uncached,
        ptr->pp_config.shuffle_mode,
        ptr->pp_config.smcc_highjack,
        ptr->pp_config.probe_mode,
        ptr->pp_config.attack_cpu,
        ptr->pp_config.victim_cpu,
        ptr->pp_config.attack_cache_unstucker,
        ptr->pp_config.victim_cache_unstucker,
        ptr->pp_config.attack_slow_down
    );
    //transfering
    return snprintf(buf,len,format,local_buf);
}

ssize_t pp_configure_show(struct kobject *kobj, 
                               sys_attribute_t *attr, char *buf)
{ 
    //printing current configuration
    struct pp_module_s* ptr=attr->param;

    return snprintf_config_string(buf,PAGE_SIZE,"%s",ptr);
} 

ssize_t pp_configure_store(struct kobject *kobj, 
                               sys_attribute_t *attr,const char *buf,size_t len)
{ 
    struct pp_module_s* ptr=attr->param;
    int r=0;char* buf_null=NULL;
    char* str_ptr,*new_str_ptr;
    int arg_cnt=0;size_t str_len=0;
    if(len<1){
        return len;
    }
    buf_null=kvmalloc(len+1,0);
    memcpy(buf_null,buf,len);
    buf_null[len]='\0';
    str_ptr=buf_null;
    new_str_ptr=buf_null;
    while(str_ptr!=NULL){
        strsep(&new_str_ptr,",");
        switch (arg_cnt)
        {
        case 0://first argument: ASSOC
            r=kstrtou16(str_ptr,0,&ptr->pp_config.assoc);
            break;
        case 1://second argument: L1_ALIAS
            r=kstrtou16(str_ptr,0,&ptr->pp_config.l1_alias);
            break;
        case 2://third argument: vic_uncached
            r=kstrtol(str_ptr,0,(long*)&ptr->pp_config.vic_uncached);
            break;
        case 3://fourth argument: shuffle_mode
            str_len=strlen(str_ptr);
            if(ptr->pp_config.shuffle_mode)
                kfree(ptr->pp_config.shuffle_mode);
            ptr->pp_config.shuffle_mode=kmalloc(str_len,0);
            memcpy(ptr->pp_config.shuffle_mode,str_ptr,str_len);
            break;
        case 4://fiveth argument: smcc_highjack
            r=kstrtol(str_ptr,0,(long*)&ptr->pp_config.smcc_highjack);
            break;  
        case 5://sixth argument: probe_mode
            r=kstrtoul(str_ptr,0,(unsigned long*)&ptr->pp_config.probe_mode);
            break;
        case 6://seventh argument: attack_cpu
            r=kstrtoint(str_ptr,0,&ptr->pp_config.attack_cpu);
            break;
        case 7://eighth argument: victim_cpu
            r=kstrtoint(str_ptr,0,&ptr->pp_config.victim_cpu);
            break;
        case 8: //nineth argument: attack_cache_unstucker
            r=kstrtoint(str_ptr,0,&ptr->pp_config.attack_cache_unstucker);
            break;
        case 9://tenth argument victim_cache_unstucker
             r=kstrtoint(str_ptr,0,&ptr->pp_config.victim_cache_unstucker);
            break;
        case 10://tenth argument attack slow down
             r=kstrtoul(str_ptr,0,&ptr->pp_config.attack_slow_down);
            break;
        default:
            break;
        }
        arg_cnt++;
        str_ptr=new_str_ptr;
    }
    printk(KERN_INFO "PP_KERN_MODULE: configured with, %s\n",
        get_config_string(ptr)
    );
    kvfree(buf_null);
    return len;
} 
