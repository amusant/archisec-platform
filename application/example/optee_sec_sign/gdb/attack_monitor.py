#This file have to be imported inside gdb 
import gdb
import my_commands
from tools import*
import gdb_mem 
from random_bp import StepBp
from binary_inv import *
import sys
import random
import datetime
from auto_elf import *
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
from ini_param import IniFile
import os
import shutil
import re
from vscan import DynamicVScan
from kep import KEP,gen_label_list
from victim_scan_lib import *
import time




REPORT_TXT="report.txt"

gdb.execute("set pagination off")

class MyAttackHandler(AttackHandler):
    def __init__(self,elfi:ElfInfo,start_pos,end_pos,victimSetupBp):
        self.victimSetupBp=victimSetupBp
        super(MyAttackHandler,self).__init__(elfi,start_pos,end_pos)
        self.create_bps()
    def start_stop(self):
        self.elfi.activate()
        self.attack_thread=gdb.selected_thread().num-1
        frame= gdb.selected_frame()
        print("attack thread:",self.attack_thread)
        self.start_bp.enabled=False
        return BP_CONTINUE
    def end_stop(self):
        PRINT("ATTACK FINISHED")
        self.firstBP.disable_all()
        self.end_bp.enabled=False
        goFast()
        return BP_CONTINUE
    
class KEP_VictimScanBp(KEP_BaseBp):
    def __init__ (self,kep:KEP,elfi,handler:MyAttackHandler,output_file:str):
        self.handler=handler
        self.setupBp=handler.victimSetupBp
        self._output_file=output_file
        super(KEP_VictimScanBp,self).__init__(kep,elfi)

    def id_str(self):
        pmc=self.handler.getCNT()
        id_str=""
        if self.kep.isSpecial():
            id_str+="#"
        elif self.kep.isZone():
            id_str+="§"
        else:
            id_str+=">"
        id_str+=f"{self.name()}@{pmc}"
        return id_str
    def trigger_kep(self):
        id_str=self.id_str()
        print(id_str)
        if self.name()!="None":
            with open(self._output_file,'a') as f:
                f.write(id_str+"\n")
                for v in self._additional_ctx:
                    try:
                        value=gdb.parse_and_eval(v)
                        f.write(f"\t-{v}={str(value)}\n")
                    except:
                        pass
    
    def delay_stop(self):
        pass
    

    def bp_stop(self):
        self.changeBin()
        tic=self.getTick()
        if self.getLength()>0:
            if hasattr(self,'last_tick'):
                if (tic-self.last_tick) <self.getLength():
                    return BP_CONTINUE
        self.trigger_kep()
        #if self._label.isZone():
        #    self._label.triggerZone()
        self.last_tick=tic
        return BP_CONTINUE
    
    #************************************
    #Start
    #*************************************
    def global_start(self):
        self.setupBp.clock_start()
        self.changeBin()
        self.victim_th=gdb.selected_thread().num-1
        PRINT("STARTING")
        goSlow()
        with open(self._output_file, "w+") as f:
            f.write(f"{str(datetime.datetime.now())}\n")
        print("auto attack process")
        #creating all other BP
        for p in self.kep_bp_list:
            print(p.kep)
            p.create()
        return BP_CONTINUE
    #************************************
    #end
    #*************************************
    def global_end(self):
        self.setupBp.clock_end()
        self.changeBin()
        for p in self.kep_bp_list:
            p.remove()
        decoded=gdb.decode_line("attack_core_end")
        gdb.execute(f"set $pc={decoded[1][0].pc}")
        return BP_CONTINUE
   


class DynamicExtractBP(BinIndpBP):
    def __init__(self,file,elf):
        self.file=file
        self._pos="_Z19PpTask_probe_victimP8PpTask_SP10PpVictim_S"
        super(DynamicExtractBP,self).__init__(
            self._pos,elf,pc_offset=4)
    def generate_out_str(self):
        gdb.selected_frame().older().select()
        ty=gdb.lookup_type ("PpSynResult_S").pointer()
        array=gdb.parse_and_eval("array._M_elems");
        i=int(gdb.parse_and_eval("$x27")-30)
        out=""
        if i>=0:
            v=array[i]["set_alloc"].address.reinterpret_cast(ty).dereference()
            v.fetch_lazy()
            if v["victim_addr"]==0:
                print("error")
            out=f'[{i}]{int(v["victim_addr"]):x}:[{str(v["start"])},{str(v["end"])}]>m={str(v["max"])},av={str(v["average"])},sec={str(v["sec_max"])};'
        gdb.selected_frame().newer().select()
        return out;
    def stop(self):
        self.changeBin()
        out=self.generate_out_str()
        print(out,end='\n')
        with open(self.file,"a") as f:
            f.write(out+"\n")
        return BP_CONTINUE
    



class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.ini=IniFile("gdb.ini")
        self.label_csv=self.ini["general"]["label"]
        self._m5env=self.ini["m5env"]
        super(SetupBreakpoint,self).__init__(spec,"")
        if is_systemcall():
            self.stop()
    def stop(self):
        self.main()
        return BP_CONTINUE
    def clock_start(self):
        self.start_time=time.time()
    def clock_end(self):
        self.end_time=time.time()
    def apply_env(self):
        for k in self._m5env.keys():
          m5setenv(k,str(self._m5env[k]))
    def main(self):
        self.changeBin()
        
        self.enabled=False
        if is_fullsystem():
            vtype=self.ini["general"]["VICTIM_TYPE"]
            if vtype=="elf":
                self.victim_elfi=ElfInfo(self.ini["general"]["VICTIM_ELF"])
            elif vtype=="ta":
                self.victim_elfi=TAElfInfo(self.ini["general"]["VICTIM_ELF"])
            elif vtype=="linux":
                self.victim_elfi=LinuxElfInfo(self.ini["general"]["VICTIM_ELF"],self.ini["m5env"]["victim_fs_name"])
            else:
                print("error")
        else:
            print("System Call mode")
            self.victim_elfi=ElfInfo(self.ini["general"]["VICTIM_ELF"])
        if is_fullsystem():
            self.attack_elfi=LinuxElfInfo(ATTACK_ELF,"/mnt/attack")
        else:
            self.attack_elfi=ElfInfo(ATTACK_ELF)
            
        self.attack_handler=MyAttackHandler(self.attack_elfi,"attack_loop","output_function",self)
        self.point_list=gen_label_list(self.label_csv)
        self.kep_bp_list=KEP_VictimScanBp.init_KEP_list(self.point_list,self.victim_elfi,self.attack_handler,"output.res")
        self.firstBP=KEP_VictimScanBp.isolateStartBp(self.kep_bp_list)
        self.endBP=KEP_VictimScanBp.isolateEndBp(self.kep_bp_list)
        self.firstBP.kep_bp_list=self.kep_bp_list
        self.endBP.kep_bp_list=self.kep_bp_list
        self.firstBP.create()
        self.endBP.create()
       
        self.apply_env()
        monitor("flush")
        goFast()



"""
t=""
try:
    while( not os.path.exists("../"+t+"/report.txt")):
        t=input("import victim_scan result:")
    vscan_path="../"+t+"/"
    shutil.copy(vscan_path+"report.txt","report.txt")
    shutil.copy(vscan_path+"label.csv","label.csv")
    shutil.copy(vscan_path+"gdb.ini","gdb.ini")
except:
    print("using report.txt and label.csv from",os.getcwd())

if os.path.exists("label.csv"):
    LABEL_CSV="label.csv"
"""
INIT_GDB_GEM5()
CHANGE_CURRENT_ELF(OS_ELF)
my_commands.TelnetHandler.open("system.terminal")
setupBp=SetupBreakpoint("*0xffff800010001c04")
#first.main()
#disabling attack