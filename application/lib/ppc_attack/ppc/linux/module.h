#ifdef MODULE
#ifndef PP_LINUX_MODULE
#define PP_LINUX_MODULE
#include <linux/stddef.h>
#include <linux/printk.h>
#include <linux/slab.h>
#include <linux/log2.h>
#include <linux/types.h>
#include <linux/prandom.h>

typedef uint64_t __u64;
typedef uint32_t __u32;
PP_INLINE void* malloc(size_t size){
    return kmalloc(size,0);
}
PP_INLINE void free(void* ptr){
    kfree(ptr);
}


#define printf printk
#endif //PP_LINUX_MODULE
#endif