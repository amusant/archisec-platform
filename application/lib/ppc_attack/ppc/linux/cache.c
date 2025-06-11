#include "cache.h"
#ifndef MODULE 
const char * cmd_fmt="for l in /sys/devices/system/cpu/cpu%d/cache/index*;do echo $(cat $l/level $l/type $l/size $l/ways_of_associativity $l/coherency_line_size);done;\n";
PpCacheDescr_t* PpCacheDescr_linux_fs(int cpu_n){

    PpCacheDescr_t* first_desc=NULL,*last_desc=NULL;
    char cmd[255];
    snprintf(cmd,255,cmd_fmt,cpu_n);
    char output[1035];
    FILE* fp = popen(cmd,"r");
    if (fp == NULL) {
        printf("Failed to run command : %s\n", cmd);
        exit(1);
    }
    fgets(output, sizeof(output), fp);
    pclose(fp);
    //each line is a new cache
    char* cache_fmt=strtok(output,"\n");
    while (cache_fmt!=NULL)
    {
        uint32_t level,size_k,assoc,line;
        char type[20];
        sscanf(cache_fmt,"%u %s %uK %u %u",&level,type,&size_k,&assoc,&line);
        if(level==1){
            if(strcmp(type,"Data")==0){
                level=0;
            }
        }
        last_desc=PpCacheDescr_init(level,size_k*PP_1KB,assoc,line,first_desc);
        if(!first_desc)
            first_desc=last_desc;
        //next token
        cache_fmt=strtok(NULL,"\n");
    }
    return first_desc;
}

#endif