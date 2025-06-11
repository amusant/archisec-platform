#include "../cache.h"
PpCacheDescr_t* PpCacheDescr_ARMinit(PpCacheLevel_t level,size_t size,uint32_t assoc,PpCacheDescr_t* pushed_on);
PpCacheDescr_t* PpCacheDescr_attack_ko_arm(void);
void PpCacheDescr_ko_clean_allway(PpCacheDescr_t* cache,uint16_t index);
void PpCacheDescr_ko_clean(PpCacheDescr_t* cache,uint16_t index,uint8_t way);