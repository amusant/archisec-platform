#include <iostream>
#include "attack/main.hh"
#include <vector>
#include <string.h>
#include "gem5/m5ops.h"
#include "argparse.hpp"
#define M5ENV_ATTACK_ARGS "attack_args"
void extract_m5_env(){
    char* buffer=NULL;size_t len=0;
    len=m5_env(buffer, len,M5ENV_ATTACK_ARGS);
    buffer=(char*)malloc(len);
    len=m5_env(buffer, len,M5ENV_ATTACK_ARGS);
    std::string m5args(buffer,len);
    free(buffer);
    std::cout<< m5args << std::endl;
}
#define streq(a,b) strcmp(a,b)==0


#define INCR_ARG(i,argc) i++; if(i>=argc) break;
void get_args(int argc, char *argv[])
{
    argparse::ArgumentParser program("attack", "1.0", argparse::default_arguments::help);
    if(argc<2){
        printf("argc=%i\n",argc);
    }
    program.add_argument("--no-signal")
    .help("remove signal interaction with vicitim")
    .flag();
    program.add_argument("--reverse")
    .help("PROBE in reverse direction")
    .flag();
    program.add_argument("--prime")
    .help("Always Prime/over-prime when prime+probing")
    .flag();
    program.add_argument("--pre-prime")
    .help("When over-priming, always PRIME the entry that is going to be PROBE")
    .flag();

    program.add_argument("--m5")
    .help("Activate M5 support")
    .flag();


    program.add_argument("--pp-shuffle")
    .help("Prime probe entry shuffle mode (default:none)")
    .default_value("none");


    program.add_argument("--no-victim")
    .help("Disable victims")
    .flag();
    
    program.add_argument("--assoc")
    .help("define associativity")
    .default_value((uint16_t)0u)
    .scan<'u',uint16_t>();
        program.add_argument("--l1-alias")
    .help("L1 alias count to empty L1 cache")
    .default_value((uint16_t)0u)
    .scan<'u',uint16_t>();

    program.add_argument("--res-size")
    .help("Result Size")
    .default_value(0ul)
    .scan<'u',uint64_t>();

    program.add_argument("--attack-slow-down")
    .help("Attack slow down")
    .default_value(0ul)
    .scan<'u',uint64_t>();
    
    program.add_argument("--res-uncached")
    .help("Try to make result vector not cached")
    .flag();

    program.add_argument("--vic-uncached")
    .help("Try to make victim vector not cached")
    .flag();

    program.add_argument("--victim-thread")
    .help("self test Victim thread")
    .default_value((uint16_t)5u)
    .scan<'u',uint16_t>();
    program.add_argument("--angry-flusher")
    .help("Angry flusher thread (disable=0xffff)")
    .default_value((uint16_t)0xffffu)
    .scan<'u',uint16_t>();

    program.add_argument("--thread")
    .help("attack thread")
    .default_value((int16_t)-1)
    .scan<'i',int16_t>();

    program.add_argument("--cache-unstucking")
    .help("Cache unstucking period for victim thread (default=0 -> disabled)")
    .default_value((int)0)
    .scan<'i',int>();

    program.add_argument("--victim-ps-name")
    .help("")
    .default_value("victim program name to detect the PID and send signals");
    
    program.add_argument("--attack-cache-unstucking")
    .help("Cache unstucking period for attack thread(default=0 -> disabled)")
    .default_value((int)0)
    .scan<'i',int>();
    

    program.add_argument("--czoom-kthread")
    .help("specified a czoom kthread configuration: target_cpu,running_cpu")
    .default_value("");


    program.add_argument("--real-time")
    .help("Try enabling real time priority")
    .flag();

    program.add_argument("--smcc-highjack")
    .help("Enable SMCC highjack for the kernel mode")
    .flag();

    program.add_argument("--no-result-vector-reset")
    .help("The result vector in the kernel module is only used once and not reset when it has been completly used. The attack shutdown in that case")
    .flag();
    

    program.add_argument("--exit-reset")
    .help("Exit RESET board using hardware reset register")
    .flag();
    

    program.add_argument("--victim-mode")
    .help("specified the victim function to use for auto mode")
    .default_value("autolock");

    program.add_argument("--attack-mod-en")
    .help("specified the string to send to the attack_module to enable special functionalities")
    .default_value("");
    program.add_argument("--auto-bit-count")
    .help("specified the number of bit for AUTO test mods")
    .default_value(0u)
    .scan<'u',uint32_t>()
    .metavar("BITCOUNT");
    


    //mode GROUP:
    auto &mode_group = program.add_mutually_exclusive_group();

    mode_group.add_argument("--auto")
    .help("Self test mode")
    .default_value(0x10u)
    .metavar("OFFSET")
    .scan<'u',uint32_t>();

    mode_group.add_argument("--auto-x")
    .default_value(0x10u)
    .metavar("OFFSET")
    .scan<'u',uint32_t>();
    mode_group.add_argument("--demo")
    .default_value(0x10u)
    .metavar("CACHE-INDEX")
    .scan<'u',uint32_t>();

    mode_group.add_argument("--caches").flag();
    ;
    mode_group.add_argument("--full").flag();
    ;
    mode_group.add_argument("--kernel").flag();
    ;

     mode_group.add_argument("--busy")
    .default_value(0x0ul)
    .metavar("MAX_ITT")
    .scan<'u',uint64_t>();


    program.add_argument("victims")
    .remaining();

    try {
        program.parse_args(argc, argv);
    }catch (const std::exception& err) {
      std::cerr << err.what() << std::endl;
      std::cerr << program;
      std::terminate();
    }

        //EXCLUSIVE MODE
        ATTACK_MODE=FULL;
        if(program.is_used("--auto")){
            ATTACK_MODE=AUTO;
            AUTO_OFFSET=program.get<uint32_t>("--auto");
        }

        if(program.is_used("--auto-x")){
            ATTACK_MODE=AUTO_X;
            AUTO_OFFSET=program.get<uint32_t>("--auto-x");
        }

        if(program.is_used("--caches")){
            ATTACK_MODE=CACHES;
        }
        if(program.is_used("--busy")){
            ATTACK_MODE=BUSY;
            MAX_ITT=program.get<uint64_t>("--busy");
        }
        if(program.is_used("--full")){
            ATTACK_MODE=FULL;
        }
        if(program.is_used("--kernel")){
            ATTACK_MODE=KERNEL_MODULE;
        }
        if(program.is_used("--demo")){
            ATTACK_MODE=DEMO;
            DEMO_INDEX=program.get<uint32_t>("--demo");
        }
        

        M5_MODE=program.get<bool>("--m5");
        ASSOC=program.get<uint16_t>("--assoc");
        L1_ALIAS=program.get<uint16_t>("--l1-alias");
        NO_VICTIM_MODE=program.get<bool>("--no-victim");
        //PROBE mode
        REVERSE=program.get<bool>("--reverse");
        ALWAYS_PRIME=program.get<bool>("--prime");
        PRE_PRIME=program.get<bool>("--pre-prime");

        RES_SIZE_FROM_ARGS=program.get<uint64_t>("--res-size");
        ATTACK_SLOW_DOWN=program.get<size_t>("--attack-slow-down");
        RES_UNCACHED=program.get<bool>("--res-uncached");
        VIC_UNCACHED=program.get<bool>("--vic-uncached");
        RT_PRIORITY_ENABLED=program.get<bool>("--real-time");
        EXIT_RESET=program.get<bool>("--exit-reset");

        //TLRU_SHUFFLE=program.get<bool>("--tlru-shuffle");
        //NORMAL_SHUFFLE=program.get<bool>("--rand-shuffle");
        PP_SHUFFLE_STR=program.get<std::string>("--pp-shuffle");
        PP_SHUFFLE_C_STR=PP_SHUFFLE_STR.c_str();

        VICTIM_PS_NAME=program.get<std::string>("--victim-ps-name");
        VICTIM_PS_NAME_C_STR=VICTIM_PS_NAME.c_str();

        ANGRY_FLUSHER=program.get<uint16_t>("--angry-flusher");
        AUTO_BIT_COUNT=program.get<uint32_t>("--auto-bit-count");
        VICTIM_CACHE_UNSTUCKING=program.get<int>("--cache-unstucking");
        ATTACK_CACHE_UNSTUCKING=program.get<int>("--attack-cache-unstucking");
        KERNEL_SMCC_HIGHJACK=program.get<bool>("--smcc-highjack");
        KERNEL_NO_RES_RESET=program.get<bool>("--no-result-vector-reset");
        CZOOM_KTHREAD=program.get<std::string>("--czoom-kthread");
        //Threads
        VICTIM_THREAD=program.get<uint16_t>("--victim-thread");
        ATTACK_THREAD=program.get<int16_t>("--thread");
        ATTACK_MOD_EN=program.get<std::string>("--attack-mod-en");
        //victim mode
        AUTO_VICTIM_MODE=program.get<std::string>("--victim-mode");
        if(program.get<bool>("--no-signal")){
            USR_READY=true;
            //USR_FINISH=true;
        }

        try {
            //VICTIMS

            auto victims = program.present<std::vector<std::string>>("victims");
            if(victims){
                for (auto& vic : *victims){
                    if(std::find(victim_code_list.begin(),victim_code_list.end(),vic)==victim_code_list.end()){
                        victim_code_list.push_back(vic);
                    }
                }
            }
        }catch (const std::exception& err) {
          std::cerr << err.what() << std::endl;
          std::cerr << program;
          std::terminate();
        }


    if(M5_MODE){
        //hide M5 instruction away
        if(victim_code_list.size()==0){
            //extract_m5_env();
        }
    }
}