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

//notifies the victim has entered the critical part
extern volatile bool USR_READY;

//notifies that the victim has finished
extern volatile bool USR_FINISH;

enum ATTACK_MODE_E{
    NORMAL=0,
    CACHES=1,
    AUTO=2,
    AUTO_X=3,
    FULL=4,
    BUSY=5,
    DEMO=6,
    KERNEL_MODULE=7,
};
extern size_t PROGRAM_START;
extern size_t PROGRAM_END;

extern ATTACK_MODE_E ATTACK_MODE;
extern uint32_t AUTO_OFFSET;
extern uint32_t DEMO_INDEX;
extern uint16_t ASSOC;
extern uint16_t L1_ALIAS;
extern uint16_t VICTIM_THREAD;
extern uint16_t ANGRY_FLUSHER;
extern int16_t ATTACK_THREAD;
extern uint64_t MAX_ITT;
extern uint64_t RES_SIZE_FROM_ARGS;
extern std::string AUTO_VICTIM_MODE;
extern std::string ATTACK_MOD_EN;
extern std::string CZOOM_KTHREAD;
extern bool M5_MODE;
extern bool NO_VICTIM_MODE;
extern bool REVERSE;
extern bool ALWAYS_PRIME;
extern bool RES_UNCACHED;
extern bool VIC_UNCACHED;
extern bool EXIT_RESET;
extern bool TLRU_SHUFFLE;
extern bool NORMAL_SHUFFLE;
extern bool KERNEL_NO_RES_RESET;
extern bool KERNEL_SMCC_HIGHJACK;
extern uint32_t AUTO_BIT_COUNT;
extern int CACHE_UNSTUCKING;

extern "C"{
    extern _Bool RT_PRIORITY_ENABLED;
}

extern std::vector<size_t>  victim_list;


#define VICTIM_COUNT 16