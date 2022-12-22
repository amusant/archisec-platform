
#define  asm __asm
inline void reset_timer(){
      uint32_t value = 0;
  /* Enable Performance Counter */
  asm volatile("MRS %0, PMCR_EL0" : "=r" (value));
  value |= ARMV8_PMCR_E; /* Enable */
  value |= ARMV8_PMCR_C; /* Cycle counter reset */
  value |= ARMV8_PMCR_P; /* Reset all counters */
  asm volatile("MSR PMCR_EL0, %0" : : "r" (value));

  /* Enable cycle counter register */
  asm volatile("MRS %0, PMCNTENSET_EL0" : "=r" (value));
  value |= ARMV8_PMCNTENSET_EL0_EN;
  asm volatile("MSR PMCNTENSET_EL0, %0" : : "r" (value));
}

inline void time_access(
    register void* addr,
    register size_t* start, 
    register size_t* end){
    asm volatile(
        "MRS x15, PMCCNTR_EL0\n"
        "ISB\n DSB SY\n"
        "LDR x16,[%[addr]]\n"
        "ISB\n DSB SY\n"
        "MRS x16, PMCCNTR_EL0\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x16","x16");
}