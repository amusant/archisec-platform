#include <array>
#include <vector>
#include <stddef.h>
#include <cstdbool>
#include <cstdint>
#include <string>

template<typename T,size_t set_size=1024,size_t offset=0>
struct QuietCacheAccess{
    char set_alloc[set_size];
    T& operator() (){
        return *reinterpret_cast<T*>(&set_alloc[offset]);
    }
};
#define stringify(s) stringify_expansion(s)
#define stringify_expansion(s) #s

//static const int ARRAY_SIZE=800000;//800000;
//extern std::array<QuietCacheAccess<PpSynResult_t>,ARRAY_SIZE> array;//700000

#include "static.hh"
