
import os
class VictimAddr:
    def __init__(self,addr):
        self.addr=addr

def attack_body_gen(vic:VictimAddr,i:int):
    return f"""
            case {(i-1)}:
                PpTask_probe_victim(ta,vic{i});
                PpTask_victim_result_quiet_dbg(ta,vic{i},&a());
                PpVictim_invert_dir(vic{i});
                break;
    """

def generate(victims: list,special_header=None,null_addr=0x0):
    init_body=""
    prime_body=""
    declare_line="PpVictim_t "
    attack_body=""
    vic_count=len(victims)
    i=1
    for v in victims:
        declare_line+=f"*vic{i}"+(','if i<vic_count else ';')
        init_body+=f"    vic{i}=PpVictim_init((manual_vic!=NULL)?manual_vic[{i-1}]:{v.addr},PP_VICTIM_PHYS);\n"
        prime_body+=f"    PpTask_prime_victim(ta,vic{i},PP_TRUE);\n"
        attack_body+=attack_body_gen(v,i)
        i+=1
    declare_line+=f"\n#define VICTIM_COUNT {vic_count}"
    output=f"""
#include "pp.h"
#include "main.hh"
/*
{special_header}
*/
//victim pointer
"""+declare_line+"""


//victim initialization

void victim_init(PpTask_t* ta,size_t* manual_vic){
"""+init_body+"""

   PpTask_dbg(ta);

"""+prime_body+"""
}

//attack core
register size_t i asm ("x27");
size_t attack_core_loop(PpTask_t* ta){
    i=0;
    while(i<array.size()){
            auto& a=array[i];
            asm volatile("core_attack_loop_switch:");
            switch (i%VICTIM_COUNT)
            {
                """+attack_body+"""
            default:
                break;
            }
        ++i;
        if(USR_FINISH) break;
       }
    return i;
}
"""
    return output

def gen_file(filename:str,victims:list,header=None):
    if os.path.exists(filename):
        os.rename(filename,filename+".old")
    with open(filename,"w") as f:
        f.write(generate(victims,header))
def nullified_gen_file(filename:str,count,null_addr=0x0):
    v=[VictimAddr(null_addr)]*count
    with open(filename,"w") as f:
        f.write(generate(v,"nullified attack"))
        