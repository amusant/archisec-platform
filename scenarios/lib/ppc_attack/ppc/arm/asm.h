
#ifndef PP_ASM_H
#define PP_ASM_H
//#define  asm __asm


#define LDARB(reg,addr) {\
  asm volatile("ldxrb %w[r],[%[ad]]\n":[r]"=r"(reg):[ad]"r"(addr):);\
}
#define STXRB(reg,addr,failled) {\
  asm volatile("stxrb w1,%w[r],[%[ad]]\n MOV %w[f],w1":[f]"=r"(failled):[ad]"r"(addr),[r]"r"(reg):"w1");\
} 

#define STLRB(reg,addr) {\
  asm volatile("stlrb %w[r],[%[ad]]\n"::[ad]"r"(addr),[r]"r"(reg):);\
}

PP_INLINE int _test_and_set(volatile char* ptr){
	uint8_t tmp,failled;
	uint8_t one=0xffu;
	asm volatile("DSB SY\n ISB\n");
	LDARB(tmp,ptr);
	asm volatile("DSB SY\n ISB\n");
	STXRB(one,ptr,failled);
	asm volatile("dc cvac,%[addr]\n"::[addr]"r"(ptr));
	asm volatile("DSB SY\n ISB\n");
	return tmp!=0;
	//return __atomic_test_and_set(ptr __ATOMIC_ACQ_REL);
} 
//return TRUE if succeeded
PP_INLINE int char_atomic_set(volatile char* ptr,unsigned char value){
	uint8_t failled=0;
    asm volatile("DSB SY\n ISB\n");
	do{
		STLRB(value,ptr);
	}while(failled);
	asm volatile("dc cvac,%[addr]\n"::[addr]"r"(ptr));
	//*ptr=value;
	asm volatile("DSB SY\n ISB\n");
	return failled!=0;
	//return __atomic_test_and_set(ptr __ATOMIC_ACQ_REL);
} 


PP_INLINE void flush_clean(
    void* addr){
    asm volatile(
        "ISB\nDSB SY\n"
        "dc cvac, %[addr]\n"
        "ISB\nDSB SY\n"
        ::[addr]"r"(addr):);
}
PP_INLINE void flush_clean_invalidate(
    void* addr){
    asm volatile(
        "DSB SY\nISB\n"
        "dc civac, %[addr]\n"
        "DSB SY\nISB\n"
        ::[addr]"r"(addr):);
}

PP_INLINE void flush_invalidate(
    void* addr){
    asm volatile(
        "ISB\nDSB SY\n"
        "DC IVAC, %[addr]\n"
        "ISB\nDSB SY\n"
        ::[addr]"r"(addr):);
}

PP_INLINE uint64_t flush_index_way(uint16_t index,uint8_t way,uint8_t level,uint8_t assoc_bsize,uint8_t line_bsize){
  register uint64_t xt=((level&0x7)<<1)|((index)<<line_bsize)|((way)<<(32-assoc_bsize));
  return xt;
}

#endif //PP_ASM_H