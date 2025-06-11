#include "pp_module.h"
#include "../ppc/pp.h"
#include <linux/kthread.h>
#include <linux/completion.h>
#include <linux/delay.h> 
#include <linux/kprobes.h>
#include <asm/tlbflush.h>
#include <asm/types.h>
#include <linux/mutex.h>
#include <asm-generic/logic_io.h>
#define KPROBE_PRE_HANDLER(fname) static int __kprobes fname(struct kprobe *p, struct pt_regs *regs)

#define NO_CONT_MAPPINGS	0x2 //BIT(1)

static void* __init_begin_p;
static void* __start_rodata_p;
static void (*update_mapping_prot_p)(phys_addr_t phys, unsigned long virt, phys_addr_t size, pgprot_t prot);
static void (*create_mapping_noalloc_p)(phys_addr_t phys, unsigned long virt, phys_addr_t size, pgprot_t prot);
static void (*__create_pgd_mapping_p)(pgd_t *pgdir, phys_addr_t phys,
  unsigned long virt, phys_addr_t size,
  pgprot_t prot,
  phys_addr_t (*pgtable_alloc)(int),
  int flags);
typedef unsigned long (*kallsyms_lookup_name_t)(const char *name);
extern kallsyms_lookup_name_t kallsyms_lookup_name_restored;
static phys_addr_t (*pgd_pgtable_alloc_p)(int);

//typedef struct{u64 pgd;} pgd_t ;
pgd_t * init_mm_p;
struct mutex* fixmap_lock_p;

long unsigned int probe_addr = 0;

PpBool_t is_rodata_hj_setup(void){
    return __init_begin_p!=NULL;
}

KPROBE_PRE_HANDLER(hj_handler_pre0)
{
  probe_addr = (regs->pc);//ARM64
  
  return 0;
}

KPROBE_PRE_HANDLER(hj_handler_pre1)
{
  return 0;
}
static int hj_do_register_kprobe(struct kprobe *kp, char *symbol_name, void *handler)
{
  int ret;
  memset(kp,0,sizeof(*kp));
  kp->symbol_name = symbol_name;
  kp->pre_handler = handler;
  
  ret = register_kprobe(kp);
  if (ret < 0) {
    pr_err("register_probe() for symbol %s failed, returned %d\n", symbol_name, ret);
    return ret;
  }
  
  pr_info("Planted kprobe for symbol %s at %p\n", symbol_name, kp->addr);
  
  return ret;
}



void* kprobe_lookup(char* symbol_name){
    static struct kprobe kp0, kp1; int ret=0;
    ret = hj_do_register_kprobe(&kp0, symbol_name, hj_handler_pre0);
    if (ret < 0)
      return NULL;
   
    ret = hj_do_register_kprobe(&kp1,symbol_name, hj_handler_pre1);
    if (ret < 0) {
      unregister_kprobe(&kp0);
      return NULL;
    }
    unregister_kprobe(&kp0);
    unregister_kprobe(&kp1);
    pr_info("%ln = 0x%lx\n", probe_addr);
    return probe_addr;

}
static void update_mapping_prot_restored(phys_addr_t phys, unsigned long virt,
    phys_addr_t size, pgprot_t prot)
{
    if (virt < PAGE_OFFSET) {
        pr_warn("BUG: not updating mapping for %pa at 0x%016lx - outside kernel range\n",
        &phys, virt);
        return;
    }
    mutex_lock(fixmap_lock_p);
    __create_pgd_mapping_p(init_mm_p->pgd, phys, virt, size, prot, pgd_pgtable_alloc_p,
      NO_CONT_MAPPINGS);
    mutex_unlock(fixmap_lock_p);
    
    /* flush the TLBs after updating live kernel mappings */
    flush_tlb_kernel_range(virt,virt+size);
}


void setup_rodata_hj(void);

void memcpy_rodata(void* addr,size_t size,void* value_ptr){
  if(!is_rodata_hj_setup()){
    setup_rodata_hj();
  }
  ////ro data not writable
  //size_t size_rodata=(unsigned long)__init_begin_p - (unsigned long)__start_rodata_p;
  //char* rodata_base= ioremap(__pa_symbol(__start_rodata_p), size_rodata);
  //size_t rodata_off=(char*)addr-(char*)__start_rodata_p;
  //memcpy(rodata_base+rodata_off,value_ptr,size);
  //iounmap(rodata_base);

  //rodata writable
  memcpy(addr,value_ptr,size);
}

void make_rodata_writable(void){
    if(!is_rodata_hj_setup()){
        setup_rodata_hj();
    }
    //ioremap(__pa_symbol(__start_rodata_p), (unsigned long)__start_rodata_p, (unsigned long)__init_begin_p - (unsigned long)__start_rodata_p);
    //update_mapping_prot_restored(__pa_symbol(__start_rodata_p), (unsigned long)__start_rodata_p, (unsigned long)__init_begin_p - (unsigned long)__start_rodata_p, PAGE_KERNEL);
    
  }

void make_rodata_readonly(void){
    if(!is_rodata_hj_setup()){
        setup_rodata_hj();
    }
    //update_mapping_prot_restored(__pa_symbol(__start_rodata_p), (unsigned long)__start_rodata_p, (unsigned long)__init_begin_p - (unsigned long)__start_rodata_p, PAGE_KERNEL_RO);
}
void* kallsyms_lookup_auto(char* sym_name){
    void* addr=(void*) kallsyms_lookup_name_restored(sym_name);
    printk(KERN_INFO "PP_KERN_MODULE: kernel highjack %s=%lx\n",sym_name,(size_t)addr);
    return addr;
}

void setup_rodata_hj(void){
    //search all pointers needed
   __init_begin_p = (void*) kallsyms_lookup_name_restored("__init_begin");
   __start_rodata_p = (void*) kallsyms_lookup_name_restored("__start_rodata");
   printk(KERN_INFO "PP_KERN_MODULE: rodata highjack __init_begin=%lx __start_rodata=%lx -> pa=%lx\n",__init_begin_p,__start_rodata_p,__pa_symbol(__start_rodata_p));
   update_mapping_prot_p = kallsyms_lookup_auto("update_mapping_prot");
   create_mapping_noalloc_p = kallsyms_lookup_auto("create_mapping_noalloc");
   init_mm_p = kallsyms_lookup_auto("init_mm");
   __create_pgd_mapping_p = kallsyms_lookup_auto("__create_pgd_mapping_locked");
   fixmap_lock_p = kallsyms_lookup_auto("fixmap_lock");
   pgd_pgtable_alloc_p=kallsyms_lookup_auto("pgd_pgtable_alloc");
   //locking fixmap_lock ? no need nothing will happen

   make_rodata_writable();
   make_rodata_readonly();   
}

//
void __iomem * (*generic_ioremap_prot_p)(phys_addr_t phys_addr, size_t size,
  pgprot_t prot);
void __iomem *generic_ioremap_prot_restored(phys_addr_t phys_addr, size_t size,
  pgprot_t prot){
    if(generic_ioremap_prot_p==NULL){
      generic_ioremap_prot_p=kallsyms_lookup_auto("generic_ioremap_prot");
    }
    return generic_ioremap_prot_p(phys_addr,size,prot);
  }