#include "../define.h"
#ifndef PP_TIMING_H
#define PP_TIMING_H

PP_INLINE void _access(
    void* addr){
    asm volatile(
        "LDR x0,[%[addr]]\n"
        ::[addr]"r"(addr): "x0");
}
PP_INLINE void time_access(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "MRS x15, PMCCNTR_EL0\n"
        "ISB\n DSB SY\n"
        "LDR x16,[%[addr]]\n"
        "ISB\n DSB SY\n"
        "MRS x16, PMCCNTR_EL0\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
PP_INLINE void time_load(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "DSB SY\nISB\n"
        "MRS x15, PMCCNTR_EL0\n"
        "ISB\n"
        "LDR x16,[%[addr]]\n"
        "DSB SY\nISB\n"
        "MRS x16, PMCCNTR_EL0\n"
        "ISB\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
PP_INLINE void time_load_turbo(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "DSB SY\n"
        "ISB\n"
        "MRS x15, PMCCNTR_EL0\n"
        "ISB\n"
        "LDR x16,[%[addr]]\n"
        "DSB SY\nISB\n"
        "MRS x16, PMCCNTR_EL0\n"
        "ISB\n"
        "STP x15,X16,[%[start]]\n"//assume start is next to end
        ::[addr]"r"(addr),[start]"r"(start): "x15","x16");
}
PP_INLINE void time_load_CIVAC(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "DSB SY\n"
        "ISB\n"
        "MRS x15, PMCCNTR_EL0\n"
        "ISB\n"
        "LDR x16,[%[addr]]\n"
        "DSB SY\n"
        "ISB\n"
        "MRS x16, PMCCNTR_EL0\n"
        "ISB\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        "DC CIVAC ,%[addr]\n"
        "DSB SY\n"
        "ISB\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
PP_INLINE void time_load_CVAU(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "DSB SY\n"
        "ISB\n"
        "MRS x15, PMCCNTR_EL0\n"
        "DSB SY\n"
        "ISB\n"
        "LDR x16,[%[addr]]\n"
        "DSB SY\n"
        "ISB\n"
        "MRS x16, PMCCNTR_EL0\n"
        "DSB SY\n"
        "ISB\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        "DSB SY\n"
        "ISB\n"
        "DC CVAU ,%[addr]\n"
        "DSB SY\nISB\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
PP_INLINE void time_store(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "MRS x15, PMCCNTR_EL0\n"
        "ISB\n DSB SY\n"
        "STR x15,[%[start]]\n"
        "ISB\n DSB SY\n"
        "MRS x16, PMCCNTR_EL0\n"
        "STR x16,[%[end]]\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
PP_INLINE void time_flush_clean(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "DSB SY\nISB\n"
        "MRS x15, PMCCNTR_EL0\n"
        "DSB SY\nISB\n"
        "DC CVAC,%[addr]\n"
        "DSB SY\nISB\n"
        "MRS x16, PMCCNTR_EL0\n"
        "DSB SY\nISB\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
PP_INLINE void time_flush_invalidate(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "DSB SY\nISB\n"
        "MRS x15, PMCCNTR_EL0\n"
        "DSB SY\nISB\n"
        "DC CIVAC,%[addr]\n"
        "DSB SY\nISB\n"
        "MRS x16, PMCCNTR_EL0\n"
        "DSB SY\nISB\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
PP_INLINE void time_flush_union(
    void* addr,
    uint64_t* start, 
    uint64_t* end){
    asm volatile(
        "DSB SY\nISB\n"
        "MRS x15, PMCCNTR_EL0\n"
        "ISB\n"
        "DC CVAU,%[addr]\n"
        "DSB SY\nISB\n"
        "MRS x16, PMCCNTR_EL0\n"
        "ISB\n"
        "STR x15,[%[start]]\n"
        "STR x16,[%[end]]\n"
        ::[addr]"r"(addr),[start]"r"(start),[end]"r"(end): "x15","x16");
}
#endif