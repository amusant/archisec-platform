#include <linux/fs.h> 
#include <linux/init.h> 
#include <linux/kobject.h> 
#include <linux/module.h> 
#include <linux/string.h> 
#include <linux/sysfs.h> 
#include <linux/smp.h>
#ifndef ATTACK_MOD_MAIN_H
#define ATTACK_MOD_MAIN_H

typedef struct sys_attribute_S sys_attribute_t;



typedef ssize_t (*show_func_t)(struct kobject *, sys_attribute_t *, char *);
typedef ssize_t (*store_func_t)(struct kobject*, sys_attribute_t *, const char *, size_t); 
extern struct kobject *mymodule;

struct sys_attribute_S{
    struct attribute attr;
    show_func_t  show;
    store_func_t store;
    void * param;
};

extern int init_sys_interface(sys_attribute_t*attr,char* name,show_func_t show,
    store_func_t store,void* param);

#endif