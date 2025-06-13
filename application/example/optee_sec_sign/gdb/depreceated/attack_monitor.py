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
        #self.dynextract=DynamicExtractBP("timings.log",self.elfi)
        goSlow()
        return BP_CONTINUE
    def disable_all_victim_bp(self):
        for p in self.victimSetupBp.firstBP.kep_bp_list:
            p.remove()
    def end_stop(self):
        PRINT("ATTACK FINISHED")
        self.disable_all_victim_bp()
        self.end_bp.enabled=False
        goFast()
        return BP_CONTINUE
    def goToFinish(self):
        self.elfi.activate()
        gdb.execute(f"t {self.attack_thread+1}")
        decoded=gdb.decode_line("attack_core_end")
        #gdb.execute(f"set $pc={decoded[1][0].pc}")
    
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
        self.setupBp.attack_handler.goToFinish()
        return BP_CONTINUE
   


class DynamicExtractBP(LinuxBreakpoint):
    def __init__(self,file,elfi):
        self.file=file
        self.res_it=None
        self._pos="PpResult_probe_and_extract"
        super(DynamicExtractBP,self).__init__(self._pos,elfi,True)
        
    def generate_out_str(self,res_it,i):
        out=""
        if i>=0:
            v=res_it.dereference()
            v.fetch_lazy()
            if v["victim_addr"]==0:
                print("error")
            addr=int(v["victim_addr"])
            s=int(v["sum"])
            start=int(v["start"])
            end=int(v["end"])
            max=int(v["max"])
            count=int(v["count"])
            av=str(s//count)
            #[4]6066c40:[2222445,2224775]>m=93,av=87;
            out=f'[{i}]{addr:x}:[{start},{end}]>m={max},av={av};'
        return out;
    def process(self):
        if self.res_it!=None:
            out=self.generate_out_str(self.res_it, self.i)
            #print(out,end='\n')
            with open(self.file,"a") as f:
                f.write(out+"\n")
        gdb.selected_frame().older().select()
        self.res_it=gdb.parse_and_eval("res_it")
        self.i=gdb.parse_and_eval("i")
        gdb.selected_frame().newer().select()
    def stop(self):
        self.changeBin()
        
        self.process()
        
        return BP_CONTINUE
    



class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.ini=IniFile("gdb.ini")
        self.label_csv=self.ini["general"]["label"]
        self._m5env=self.ini["m5env"]
        with open("report.txt","r") as f:
            for l in f.readlines():
                m=re.search("top_victims=(.+)",l)
                if m:
                    self.attack_args=" ".join(re.sub("\'|\[|\]| ","",str(m.group(1))).split(','))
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
        if is_fullsystem() and self.ini["general"]["ATTACK_MODE"]!="raw":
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
        self._m5env["disable_attack"]="false"
        self._m5env["attack_args"]=self.attack_args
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