


#include <array>
template<typename T,size_t set_size=1024,size_t offset=0>
struct QuietCacheAccess{
    char set_alloc_before[offset];
    T set_var;
    char set_alloc_after[set_size-offset-sizeof(T)];
    T& operator() (){
        return *(&set_var);
    }
} __attribute__((packed));

static const int ARRAY_SIZE=800000;
extern std::array<QuietCacheAccess<PpSynResult_t>,ARRAY_SIZE> array;//700000

//notifies the victim has entered the critical part
extern volatile bool USR_READY;

//notifies that the victim has finished
extern volatile bool USR_FINISH;