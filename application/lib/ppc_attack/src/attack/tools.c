#define _GNU_SOURCE 
#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <stdbool.h>
#include <execinfo.h>
#include <signal.h>

#include <sched.h>
#include <sys/resource.h>
#include <sys/time.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <assert.h>
#include <pthread.h>
#include <stdint.h>
#include <time.h>
#include <string.h>
_Bool RT_PRIORITY_ENABLED=false;


void disable_state(int cpu,int n){
    char idle_name[80];
    sprintf(idle_name,"/sys/devices/system/cpu/cpu%i/cpuidle/state%i/disable",cpu,n);
    FILE* fp=fopen(idle_name,"r+");
    fwrite("1",1,1,fp);
    fclose(fp);
}
void attack_mod_set_prempt(char * v){
    FILE* fp=fopen("/sys/kernel/attack/preempt_enable","r+");
    fwrite(v,strlen(v),1,fp);
    fclose(fp);
}

void attack_mod_set_interrupt_dis(char * v){
    FILE* fp=fopen("/sys/kernel/attack/disable_interrupt","r+");
    fwrite(v,strlen(v),1,fp);
    fclose(fp);
}
void offline_cpus(int* cpus,int count){
    char cmd_name[80];
    for(int i=0;i<count;i++){
        int cpu=cpus[i];
        sprintf(cmd_name,"/sys/devices/system/cpu/cpu%i/online",cpu);
        FILE* fp=fopen(cmd_name,"r+");
        fwrite("0",1,1,fp);
        fclose(fp);
    }
}
void online_cpus(int* cpus,int count){
    char cmd_name[80];
    for(int i=0;i<count;i++){
        int cpu=cpus[i];
        sprintf(cmd_name,"/sys/devices/system/cpu/cpu%i/online",cpu);
        FILE* fp=fopen(cmd_name,"r+");
        fwrite("0",1,1,fp);
        fclose(fp);
    }
}
struct {
    int prio;
    int sched;
    int sched_prio;
} DEFAULT_SCHED={0,-1,0};

void increase_priority(void){
    struct sched_param param;
    if(DEFAULT_SCHED.sched==-1){
        DEFAULT_SCHED.prio=getpriority(PRIO_PROCESS,0);
        DEFAULT_SCHED.sched=sched_getscheduler(0);
        sched_getparam(0,&param);
        DEFAULT_SCHED.sched_prio=param.sched_priority;
    }
    //int cpu_id=sched_getcpu();
    setpriority(PRIO_PROCESS, 0, -20);
    if(RT_PRIORITY_ENABLED){
        param.sched_priority=99;
        sched_setscheduler(0,SCHED_FIFO,&param);
        //attack_mod_set_interrupt_dis("1");
        //attack_mod_set_prempt("0");
    }
    //sched_yield();
    //printf("INCREASING PRIO: %i\n",RT_PRIORITY_ENABLED);
}
void restore_priority(void){
    setpriority(PRIO_PROCESS, 0, DEFAULT_SCHED.prio);
    struct sched_param param;
    param.sched_priority=DEFAULT_SCHED.sched_prio;
    sched_setscheduler(0,DEFAULT_SCHED.sched,&param);
    if(RT_PRIORITY_ENABLED){
         //attack_mod_set_prempt("1");
         //attack_mod_set_interrupt_dis("0");
    }
    printf("RESTORING PRIO: %i\n",RT_PRIORITY_ENABLED);
}
size_t micros(void){
    struct timespec ts;
    timespec_get(&ts, TIME_UTC);
    return ts.tv_sec*1000000 +ts.tv_nsec/1000;
}
    
void flush_all_caches(void){
    FILE* fp=fopen("/sys/kernel/attack/dc_csw_all","r+");
    fwrite("1",1,1,fp);
    fclose(fp);
}

void* angry_flusher(void* param_ptr)
{
    while(1){
        flush_all_caches();
    }
}
pthread_t angry_flusher_pthread;
bool angry_flusher_launched=false;
void launch_angry_flusher_th(uint16_t cpu_n){
        pthread_attr_t th_attr;
        pthread_attr_init(&th_attr);
        cpu_set_t cpuset;
        CPU_ZERO(&cpuset);
        CPU_SET(cpu_n,&cpuset);
        pthread_attr_setaffinity_np(&th_attr,sizeof(cpu_set_t),&cpuset);
        pthread_create(&angry_flusher_pthread,&th_attr,angry_flusher,NULL);
        angry_flusher_launched=true;
}
void kill_angry_flusher_th(void){
    if(angry_flusher_launched){
        pthread_kill(angry_flusher_pthread,0);
    }
}

void attack_opti_mod(char* en){
    FILE* fp=fopen("/sys/kernel/attack/opti","r+");
    fwrite(en,1,1,fp);
    fclose(fp);
    //if(strcmp("en","1")==0){
    //    asm volatile ("MSR DAIFSET, #15");
    //}else{
    //     asm volatile ("MSR DAIFCLR, #15");
    //}
}

FILE* attack_unstuck_fp=NULL;
int attack_unstuck_fd=0;
extern uint16_t VICTIM_THREAD;
char attack_unstuck_buff[10];
int attack_unstuck_s=0;
void attack_unstuck(void){
    if(attack_unstuck_s==0){
        attack_unstuck_s=sprintf(attack_unstuck_buff,"%i",VICTIM_THREAD);
    }
    if(!attack_unstuck_fp){
        attack_unstuck_fp=fopen("/sys/kernel/attack/unstuck","r+");
        attack_unstuck_fd=fileno(attack_unstuck_fp);
    }
    write(attack_unstuck_fd,attack_unstuck_buff,attack_unstuck_s);
    //fflush(attack_unstuck_fp);
    //fsync(attack_unstuck_fd);
    //if(strcmp("en","1")==0){
    //    asm volatile ("MSR DAIFSET, #15");
    //}else{
    //     asm volatile ("MSR DAIFCLR, #15");
    //}
    //fclose(attack_unstuck_fp);attack_unstuck_fp=NULL;
}
unsigned int get_pid_of_program(char* name){
    char buf[512];
    snprintf(buf,512,"pidof -s %s",name);
    FILE *cmd_pipe = popen(buf, "r");

    fgets(buf, 512, cmd_pipe);
    unsigned int pid = strtoul(buf, NULL, 10);

    pclose( cmd_pipe );  
    return pid;
}
int VICTIM_PID=0;
extern char* VICTIM_PS_NAME_C_STR;
void victim_unstuck(){
    if(VICTIM_PID==0){
        VICTIM_PID=get_pid_of_program(VICTIM_PS_NAME_C_STR);
    }
    kill(VICTIM_PID,SIGUSR1);
}
void prefetch(void* addr){
    asm volatile("PRFM PLDL2KEEP,[%0]"::"r"(addr));
}
void last_opti(void){
    //asm volatile ("MSR DAIFSET, #15");
}

#define PAGE_SIZE (sysconf(_SC_PAGESIZE))
#define PAGE_MASK (~(PAGE_SIZE - 1))

void *get_uncached_mem( size_t size)
{	
    const char* dev="/dev/uncached_ram";
	assert(PAGE_SIZE != -1);
	
	int fd = open(dev, O_RDWR, 0);
	if (fd == -1){
        printf("couldn't open device\n");
        return NULL;
    }
	
	printf("mmap()'ing %s\n", dev);

	if (size & ~PAGE_MASK)
		size = (size & PAGE_MASK) + PAGE_SIZE;

	void *map = mmap(0, size, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
	if (map == MAP_FAILED){
        printf("mmap failed\n");
        return NULL;
    }

	return map;
}
size_t ATTACK_START;
size_t ATTACK_END;
void start_attack_signal(){
    ATTACK_START=micros();
}

void end_attack_signal(){
    ATTACK_END=micros();
    printf("attack time start=%lx,end=%lx,length=%li\n",
    ATTACK_START,ATTACK_END,ATTACK_END-ATTACK_START
    );
}