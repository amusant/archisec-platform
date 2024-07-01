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
from victim_scan.vs_lib import *
from elf_handler import RawElfInfo
import os
import shutil
import re
import ast

import time


REPORT_TXT="report.txt"

gdb.execute("set pagination off")
class MyAttackHandler(AttackHandler):
    class IRQ_BP(gdb.Breakpoint):
        def __init__(self,handler,pos,thread):
            self.handler=handler
            super().__init__(pos)
            self.thread=thread
        def stop(self):
            if(self.handler._label_output!=None):
                pmc=self.handler.getCNT()
                id_str=f"#{pmc}:IRQ{self.thread}"
                print(id_str)
                self.handler.write_to_outfile(id_str)
            return self.handler.IRQ_DEBUG()
    def __init__(self,elfi:ElfInfo,start_pos,end_pos,extracter_pos,victimSetupBp,output_gdb):
        self.victimSetupBp=victimSetupBp
        self.INI=victimSetupBp.ini
        self.top_victims=victimSetupBp.top_victims
        self.detectable_st=victimSetupBp.detectable_st
        self.extract_file="extract.res"
        self._label_output=output_gdb
        self.finished=False
        self._counter_stop=[]
        f=open(self.extract_file,"w")
        self._on_fly_i="fres_it"
        self._on_fly_fres="i"
        self.IRQ_POS="*0xfffffbfffdbf9c84"
        f.close()
        super(MyAttackHandler,self).__init__(elfi,start_pos,end_pos)
        if extracter_pos:
            self.extracter=extracter_pos
        self.create_handler_bps()
        self.res_it=None
    #COUNTER STOP FUNCTIONS
    #stop execution when counter (CNT) reach specific values
    def register_counter_stop(self,args):
        try:
            cnt=ast.literal_eval(args)
            if cnt>0:
                self._counter_stop.append(cnt)
        except:
            pass
    def check_counter_stop(self):
        pmc=self.getCNT()
        for cnt_stp in self._counter_stop:
            if pmc>=cnt_stp:
                print(f"USER COUNTER STOP TRIGGERED:{cnt_stp}")
                self._counter_stop.remove(cnt_stp)
                return BP_STOP
        #nothing found
        return BP_CONTINUE
    def IRQ_DEBUG(self):
        #BP_CONTINUE=False
        return self.INI["attack"]("IRQ_DEBUG").flag(False)
    def start_stop(self):
        self.elfi.activate()
        self.attack_thread=gdb.selected_thread().num-1
        frame= gdb.selected_frame()
        print("attack thread:",self.attack_thread)
        
        self.start_bp.enabled=False
        self.iqr_bp=MyAttackHandler.IRQ_BP(self,self.IRQ_POS,self.attack_thread+1)
        self.create_extracter()
        #self.dynextract=DynamicExtractBP("timings.log",self.elfi)
        goSlow()

        return BP_CONTINUE
    def disable_all_victim_bp(self):
        for p in self.victimSetupBp.firstBP.kep_bp_list:
            p.remove()
    def end_stop(self):
        PRINT("ATTACK FINISHED")
        self.disable_all_victim_bp()
        self.iqr_bp.enabled=False
        self.end_bp.enabled=False
        self.finished=True
        goFast()
        return BP_CONTINUE
    def getCNT(self):
        if self.attack_thread!=None:
            pmc=monitor("PMCCNTR:1,"+str(self.attack_thread-4),to_string=True)
            return int(pmc)
    def goToFinish(self):
        self.elfi.activate()
        gdb.execute(f"t {self.attack_thread+1}")
        decoded=gdb.decode_line("attack_core_end")
        gdb.execute(f"set $pc={decoded[1][0].pc}")
    def generate_out_str(self,res_it,i,id):
        out=""
        if i>=0:
            v=res_it.dereference()
            v.fetch_lazy()
            if v["start"]==0:
                print("error")
            start=int(v["start"])
            time_length=int(v["time_length"])
            end=start+time_length
            count=int(v["count"])
            t=[]
            out=f'[{i}]{id}:[{start},{end}]:{count}>'
            for i in range(count):
               r=int(v["res"][i])
               out+=f"{r}, " 
            
        return out
    def res_id(self,i):
        return self.detectable_st[i%len(self.detectable_st)]
    def extract_on_fly(self):
        if self.res_it!=None:
            res_id=self.res_id(self.i)
            out=self.generate_out_str(self.res_it, self.i,res_id)
            #print(out,end='\n')
            print("extract:",self.i,end='\r')
            with open(self.extract_file,"a") as f:
                f.write(out+"\n")
        gdb.selected_frame().older().select()
        self.res_it=gdb.parse_and_eval(self._on_fly_fres)
        self.i=gdb.parse_and_eval(self._on_fly_i)
        gdb.selected_frame().newer().select()
        return BP_CONTINUE
        #gdb.selected_frame().newer().select()
    def extracter_from_output_message(self):
        #Output_to_file function
        gdb.selected_frame().older().select()
        return self.extract_all_and_stop()
    def extract_all_cmd(self,args):
        _args=args.split(",")
        res_table=gdb.parse_and_eval(_args[0])
        last_i=gdb.parse_and_eval(_args[1])
        self.extract_all(res_table,last_i)
    def extract_all(self,res_table,last_i):
        clear_line="\033[K"
        print(f"extract:{0}/{last_i}",end='\n')
        all_out=""
        for i in range(last_i):
            res_it=res_table+i
            res_id=self.res_id(i)
            out=self.generate_out_str(res_it, i,res_id)+"\n"
            all_out+=out
            print(f"{clear_line}extract:{i}/{last_i}",end=f'\r')
            if(i%1000==0):
                print("",end="\n")
        with open(self.extract_file,"a") as f:
            f.write(all_out)
    def write_to_outfile(self,l):
        if(self._label_output==None):
            return
        #Writing to file: a line l (automatic line skip)
        with open(self._label_output,'a') as f:
            f.write(l+"\n")
    def extract_all_and_stop(self):
        res_table=gdb.parse_and_eval("res_array")
        last_i=gdb.parse_and_eval("last_i")
        self.extract_all(res_table,last_i)
        self.extracter_bp.enabled=False
        
        if self.INI["general"]("M5_EXIT").flag(False):
                monitor("exit:0")
        return BP_STOP
    def deploy_extract_on_fly(self,args):
        pass
    def extracter_stop(self):
        self.elfi.activate()
        if self.finished:
            return self.extracter_from_output_message()
        else:
            return self.extract_on_fly()
        
        return BP_CONTINUE


class KEP_VictimScanBp(KEP_BaseBp):
    def __init__ (self,kep:KEP,elfi,handler:MyAttackHandler,output_file:str):
        self.handler=handler
        self.setupBp=handler.victimSetupBp
        self._output_file=output_file
        super(KEP_VictimScanBp,self).__init__(kep,elfi)

    def id_str(self):
        pmc=self.handler.getCNT()
        id_str=self.kep.trigger_msg(pmc)
        return id_str
    def write_to_file(self,l):
        #Writing to file: a line l (automatic line skip)
        self.handler.write_to_outfile(l)
    def trigger_kep(self):
        id_str=self.id_str()
        clear_line="\033[K"
        print(clear_line+id_str,end="\n")
        self.write_to_file(id_str)
        for v in self._additional_ctx:
            try:
                value=gdb.parse_and_eval(v)
                self.write_to_file(f"\t-{v}={str(value)}")
            except:
                pass
    def info_stop(self):
        self.changeBin()
        value=str(gdb.parse_and_eval(self.name()))
        l=f"?:{self.name()}:{value}"
        print(l)
        self.write_to_file(l)
        return BP_CONTINUE
    def message_stop(self):
        self.changeBin()
        id_str=self.id_str()
        clear_line="\033[K"
        print(clear_line+id_str,end="\n")
        self.write_to_file(id_str)
        return  self.handler.check_counter_stop()  
    def delay_stop(self):
        pass
    def bp_stop(self):
        self.changeBin()
        tic=self.getTick()
        if hasattr(self,'last_tick'):
            diff=(tic-self.last_tick)
            if diff<5e6:
                print("irrelgular KEP length")
                return BP_STOP
            if self.getLength()>0:
                if diff <self.getLength():
                    return BP_CONTINUE
        self.trigger_kep()
        #if self._label.isZone():
        #    self._label.triggerZone()
        self.last_tick=tic
        return self.handler.check_counter_stop()
        
    
    #************************************
    #Start
    #*************************************
    def global_start(self):
        self.setupBp.clock_start()
        self.changeBin()
        self.victim_th=gdb.selected_thread().num-1
        self.victim_th
        #gdb.execute(f"b *0x30002104 thread {self.victim_th+1}")
        self.handler.irq_bp2=MyAttackHandler.IRQ_BP(self.handler,"*0x30002104",self.victim_th+1)
        PRINT("STARTING")
        goSlow()
        gdb.execute("anotateMMU 1:0:on")
        gdb.execute("anotateMMU 1:1:on")
        with open(self._output_file, "w+") as f:
            f.write(f"{str(datetime.datetime.now())}\n")
        self.trigger_kep()
        print("auto attack process")
        #creating all other BP
        for p in self.kep_bp_list:
            print(p.kep)
            p.create()
        #gdb.execute("selectElfI 2")
        #gdb.execute("elfBp smp_send_reschedule")
        return BP_CONTINUE
    #************************************
    #end
    #*************************************
    def global_end(self):
        self.setupBp.clock_end()
        self.handler.irq_bp2.enabled=False
        self.changeBin()
        self.trigger_kep()
        for p in self.kep_bp_list:
            p.remove()
        #self.setupBp.attack_handler.goToFinish()
        return BP_CONTINUE
   







class SetupBreakpoint (BinIndpBP):  
    def __init__(self,spec):
        self.ini=IniFile("gdb.ini")
        self.label_csv=self.ini["general"]["label"]
        self._m5env=self.ini["m5env"]
        label_found=False
        self.AUTO_LABELS=self.ini["attack"]("AUTO_LABELS").flag()
        self.AUTO_VICTIMS=self.ini["attack"]("AUTO_VICTIMS").flag()
        self.ATTACK_ELF_OFFSET=self.ini["attack"]("ATTACK_ELF_OFFSET").hex()
        label_file=None
        with open("report.txt","r") as f:
            for l in f.readlines():
                m=re.search("top_victims=(.+)",l)
                if m:
                    self.top_victims=re.sub("\'|\[|\]| ","",str(m.group(1))).split(',')
                    self.attack_victims=" ".join(self.top_victims)
                m=re.search("detectable_states=(.+)",l)
                if m:
                    self.process_dectable_states(str(m.group(1)))
                    #a=re.sub("\'|\[|\]| ","",str(m.group(1)))
                    #self.detectable_st=re.findall("\(([^\)]+)\)",a)
                if self.AUTO_LABELS:
                    if label_found:
                        label_file.write(l)
                    m=re.match(r"^\*+LABEL CSV\*+",l)
                    if m:
                        label_file=open(str(self.label_csv),"w+")
                        label_file.write("#AUTO RESTORED FILE\n")
                        label_found=True
        if label_file!=None:
            label_file.close()
        super(SetupBreakpoint,self).__init__(spec,"")
        
        if is_systemcall():
            self.stop()
    def stop(self):
        try:
            self.main()
            return BP_CONTINUE
        except BaseException as e:
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
            return BP_STOP
    def clock_start(self):
        self.start_time=time.time()
    def clock_end(self):
        self.end_time=time.time()
    def apply_env(self):
        for k in self._m5env.keys():
          m5setenv(k,str(self._m5env[k]))
    def process_dectable_states(self,st):
        #removing [ and ]
        st=st[1:-1]
        #split while account for parentesis (not removed)
        s=re.split(r',\s*(?=[^)]*(?:\(|$))', st) 
        self.detectable_st=s
        
    def main(self):
        self.changeBin()
        
        self.enabled=False
        if is_fullsystem():
            vtype=self.ini["general"]["VICTIM_TYPE"]
            if vtype=="elf":
                self.victim_elfi=RawElfInfo(self.ini["general"]["VICTIM_ELF"])
            elif vtype=="ta":
                self.victim_elfi=TAElfInfo(self.ini["general"]["VICTIM_ELF"])
            elif vtype=="linux":
                self.victim_elfi=LinuxElfInfo(self.ini["general"]["VICTIM_ELF"],self.ini["m5env"]["victim_fs_name"])
            else:
                print("error")
        else:
            print("System Call mode")
            self.victim_elfi=RawElfInfo(self.ini["general"]["VICTIM_ELF"])
        attack_th=int(self.ini["attack"]["thread"])
        if is_fullsystem():
            #self.attack_elfi=LinuxElfInfo(ATTACK_ELF,"/mnt/attack")
            self.attack_elfi=RawElfInfo(ATTACK_ELF,thread=attack_th+1,load_offset=self.ATTACK_ELF_OFFSET)
        else:
            self.attack_elfi=RawElfInfo(ATTACK_ELF)
        
        if self.AUTO_VICTIMS:
            #Loading victims
            self._m5env["attack_victims"]=self.attack_victims
        else:
            #Loading Victims names
            self.detectable_st=self.ini["attack"]["DETECTABLE_STATES"].split(" ")
            
        attack_start=self.ini["attack"]["start"]
        attack_end=self.ini["attack"]["end"]
        extracter_pos=self.ini["attack"]["extract"]
        self.attack_handler=MyAttackHandler(self.attack_elfi,attack_start,attack_end,extracter_pos,self,"output.gdb")
        self.point_list=gen_label_list(self.label_csv)
        self.kep_bp_list=KEP_VictimScanBp.init_KEP_list(self.point_list,self.victim_elfi,self.attack_handler,"output.gdb")
        self.firstBP=KEP_VictimScanBp.isolateStartBp(self.kep_bp_list)
        self.endBP=KEP_VictimScanBp.isolateEndBp(self.kep_bp_list)
        self.firstBP.kep_bp_list=self.kep_bp_list
        self.endBP.kep_bp_list=self.kep_bp_list
        self.firstBP.create()
        self.endBP.create()
        self._m5env["disable_attack"]="false"

        #self._m5env["attack_args"]=self.attack_args
        self.apply_env()

        monitor("flush")
        if (self.ini["general"]("FAST").flag(True)):
            goFast()



INIT_GDB_GEM5()
#RawElfInfo("../../bin/attack_mod.ko",0xffff800000cc0000)
CHANGE_CURRENT_ELF(OS_ELF)
setupBp=SetupBreakpoint("schedule")


my_commands.SimpleCommand("extractAllNow",lambda arg: setupBp.attack_handler.extract_all_cmd(arg)) 
my_commands.SimpleCommand("deployExtractOnFly",lambda arg: setupBp.attack_handler.deploy_extract_on_fly(arg)) 
my_commands.SimpleCommand("AttackCounterStop",lambda arg: setupBp.attack_handler.register_counter_stop(arg)) 
#first.main()
#disabling attack