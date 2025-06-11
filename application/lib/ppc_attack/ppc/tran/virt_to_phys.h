#include "../define.h"



#ifndef PP_VIRT_TO_PHYS
#define PP_VIRT_TO_PHYS
typedef int (*pp_translate_func_t)(uintptr_t *paddr, uintptr_t vaddr);
int virt_to_phys_user(uintptr_t *paddr, uintptr_t vaddr);
//int virt_to_phys_kern(uintptr_t *paddr, uintptr_t vaddr);

extern pp_translate_func_t _ppVirt_to_Phys_func;
size_t ppVirt_to_Phys(void* addr);
#endif //PP_VIRT_TO_PHYS