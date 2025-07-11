#include <linux/kprobes.h>
typedef unsigned long (*kallsyms_lookup_name_t)(const char *name);

#define KPROBE_PRE_HANDLER(fname) static int __kprobes fname(struct kprobe *p, struct pt_regs *regs)

long unsigned int kln_addr = 0;
unsigned long (*kln_pointer)(const char *name) = NULL;

static struct kprobe kp0, kp1;

KPROBE_PRE_HANDLER(handler_pre0)
{
  kln_addr = (regs->pc);//ARM64
  
  return 0;
}

KPROBE_PRE_HANDLER(handler_pre1)
{
  return 0;
}

static int do_register_kprobe(struct kprobe *kp, char *symbol_name, void *handler)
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



kallsyms_lookup_name_t kallsyms_lookup_name_restored;
void kallsym_probe_init(void){
    int ret;
  
  pr_info("module loaded\n");
  
  ret = do_register_kprobe(&kp0, "kallsyms_lookup_name", handler_pre0);
  if (ret < 0)
    return;
 
  ret = do_register_kprobe(&kp1, "kallsyms_lookup_name", handler_pre1);
  if (ret < 0) {
    unregister_kprobe(&kp0);
    return;
  }
  
  unregister_kprobe(&kp0);
  unregister_kprobe(&kp1);
  
  pr_info("kallsyms_lookup_name address = 0x%lx\n", kln_addr);
  
  kallsyms_lookup_name_restored= (unsigned long (*)(const char *name)) kln_addr;
  
  pr_info("kallsyms_lookup_name address = 0x%lx\n", kallsyms_lookup_name_restored("kallsyms_lookup_name"));
}