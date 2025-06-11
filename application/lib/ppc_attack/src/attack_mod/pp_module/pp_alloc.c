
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
#include <linux/mm.h>
#include <asm-generic/io.h>
#include <linux/hugetlb.h>

void __iomem *generic_ioremap_prot_restored(phys_addr_t phys_addr, size_t size,
    pgprot_t prot);

struct page_s {
    struct page* kernel_p;
    size_t size;};
struct single_alloc {
    void* vma;
    struct page_s *pages;
    int page_count;
};
struct alloc_table_S{
    struct single_alloc* table;
    size_t s;
}alloc_table;

#define PP_PAGE_SIZE PAGE_SIZE
#define PP_HUGEPAGE_SIZE (512*PAGE_SIZE)
struct single_alloc* pp_alloc_new(void){
    if(alloc_table.table==NULL){
        alloc_table.table=kmalloc(sizeof(struct single_alloc),__GFP_ZERO);
        alloc_table.s=1;
        return &alloc_table.table[0];
    }

    for(size_t i=0;i<alloc_table.s;i++){
        if(alloc_table.table[i].page_count==0){
            return &alloc_table.table[i];
        }
    }
    alloc_table.s+=1;
    size_t alloc_size=alloc_table.s*sizeof(struct single_alloc);
    alloc_table.table=krealloc(alloc_table.table,alloc_size,__GFP_ZERO);
    return &alloc_table.table[alloc_table.s-1];
}
void* pp_alloc_pages(struct single_alloc* alloc, size_t page_count){
    int i=0,page_allocated=0;
    alloc->page_count = page_count;
    struct page* p;
	alloc->pages = vmalloc(page_count * sizeof(struct page_s));
    memset(alloc->pages,0,page_count * sizeof(struct page_s));
    while(page_allocated < page_count) {
        size_t page_size,page_size_in_page;struct page* p;
        if(0 &&(page_count-page_allocated)>HPAGE_PMD_NR){
            //p = pte_alloc_huge();
            char * addr=page_address(p);
            page_size=HPAGE_PMD_SIZE;
            page_size_in_page=HPAGE_PMD_NR;
            if (addr == NULL){
                printk(KERN_INFO "HUGE_PMD page allocation error");
                break;
            }
        }else{
            p = alloc_pages(GFP_KERNEL,0);
            char * addr=page_address(p);
            page_size=PP_PAGE_SIZE;
            page_size_in_page=1;
            if (addr == NULL){
                printk(KERN_INFO "4K page allocation error");
                break;
            }
        }
		alloc->pages[i].size=page_size;
        alloc->pages[i].kernel_p=p;
        
        //non cachaeable operation
        //SetPageReserved(virt_to_page(addr));
        //if (ioremap_np((unsigned long)addr,page_size))
        //    break;
        page_allocated+=page_size_in_page;
		i+=1;
    }
    alloc->page_count=i;
    struct page** kp_list=vmalloc(alloc->page_count * sizeof(struct page* ));
    for(i=0;i<alloc->page_count;i++){
        kp_list[i]=alloc->pages[i].kernel_p;
    }
    unsigned long flags=VM_READ|VM_WRITE;
    pgprot_t prot= __pgprot(PROT_NORMAL_NC);
    alloc->vma=vmap(kp_list,alloc->page_count,flags,prot);
    vfree(kp_list);
    return alloc->vma;
}

void pp_free_pages(struct single_alloc* alloc){
    int i;
    vunmap(alloc->vma);
	printk(KERN_INFO "Freeing pages\n");
	for (i = 0; i < alloc->page_count; i++){
		if (alloc->pages[i].kernel_p) {
			//ClearPageReserved(virt_to_page(addr));
            if(alloc->pages[i].size==PP_PAGE_SIZE){
                __free_pages(alloc->pages[i].kernel_p,0);
            }else if(alloc->pages[i].size==HPAGE_PMD_SIZE){
                __free_pages(alloc->pages[i].kernel_p,HPAGE_PMD_ORDER);
            }
		}
    }
	vfree(alloc->pages);
	alloc->pages = NULL;
	alloc->page_count = 0;
    alloc->vma=NULL;
}



void pp_alloc_free(void* ptr){
    for(int i=0;i<alloc_table.s;i++){
        if(alloc_table.table[i].vma==ptr){
            pp_free_pages(&alloc_table.table[i]);
        }
    }
}
void* pp_alloc_uncache(size_t size){
    struct single_alloc* alo=pp_alloc_new();
    size_t page_count=(size/PP_PAGE_SIZE)+1;
    
    char* addr= pp_alloc_pages(alo,page_count);
    printk(KERN_INFO "PP_KERN_MODULE: pp_alloc@%lx s=%lx, pcount=%li\n",
        addr,size,page_count);

    return addr;
}