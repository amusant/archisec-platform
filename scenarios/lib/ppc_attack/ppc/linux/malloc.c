#include "../define.h"

size_t PpSize_to_power2(size_t size){
    size_t p2=0x1;
    while(p2<size){
        p2<<=1;
    }
    return p2;
}

#ifdef MODULE
    void* PpMalloc_align_prob_cont(size_t s){
        return kmalloc(s,0);
    }
#else
    void* PpMalloc_align_prob_cont(size_t s){
        void* local_unaligned_ptr=(void*)NULL;
        posix_memalign((void*)&local_unaligned_ptr,PpSize_to_power2(s),s);
        return local_unaligned_ptr;
    }
#endif
