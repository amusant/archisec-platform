
#include "virt_to_phys.h"
#ifdef MODULE
#include <asm/io.h>
int virt_to_phys_kern(uintptr_t *paddr, uintptr_t vaddr){
    *paddr=virt_to_phys(vaddr);
    return 0;//SUCCESS
}
pp_translate_func_t _ppVirt_to_Phys_func=virt_to_phys_kern;
#else
pp_translate_func_t _ppVirt_to_Phys_func=virt_to_phys_user;
#endif

void ppRegister_translate_func(pp_translate_func_t func){
    _ppVirt_to_Phys_func=func;
}

size_t ppVirt_to_Phys(void* addr){
    uintptr_t phy=-1;
    if(_ppVirt_to_Phys_func(&phy,(uintptr_t)addr)!=0)
        printf("address translation failure : %lx\n",(size_t)addr);
    return phy;
}