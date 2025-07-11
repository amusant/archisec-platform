


#include <array>
#include <vector>
#include <stddef.h>
template<typename T,size_t set_size=1024,size_t offset=0>
struct QuietCacheAccess{
    char set_alloc[set_size];
    T& operator() (){
        return *reinterpret_cast<T*>(&set_alloc[offset]);
    }
};

static const int RES_SIZE=800000;//800000;//800000;
//extern std::array<QuietCacheAccess<PpSynResult_t>,ARRAY_SIZE> array;//700000

#define ABNORMAL 30000

//notifies the victim has entered the critical part
extern volatile bool USR_READY;

//notifies that the victim has finished
extern volatile bool USR_FINISH;

extern std::vector<size_t>  victim_list;