
#include "define.h"
#include "victim.h"
#include "task.h"
//class to store all the result silently (uses the task to ensure it is cache quiet)
typedef struct PpResult_S PpResult_t;
struct PpResult_S{
    size_t victim_addr;//8
    PpTime_t start;//8
    PpTime_t end;//8
    PpTime_t max;//8
    PpTime_t average;//8
    PpResult_t* next;//8
    ;//8
    ;//8
};

 PpResult_t*  PpResult_init(size_t count,uint32_t index,PpTask_t* task);//allocate a result table

 PpResult_t* PpResult_extract(PpResult_t* curr,PpVictimC_t* vicC,PpTime_t abnormal);//return next

