

#ifndef EASY_STATIC_HH
#define EASY_STATIC_HH

#ifndef STATIC_INCLUDE_DEF
#define STATIC_INCLUDE_DEF(definition,default_value)\
    extern definition
#else
#define  STATIC_INCLUDE_DEF(definition,default_value)\
    definition=default_value
#endif
#ifndef STATIC_INCLUDE_C_DEF
#define STATIC_INCLUDE_C_DEF(definition,default_value)\
extern "C" { extern definition;}
#else
#define  STATIC_INCLUDE_C_DEF(definition,default_value)\
extern "C" { definition=default_value;}
#endif


#endif