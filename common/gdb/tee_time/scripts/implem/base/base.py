import gdb
import  common.gdb_mem as gdb_mem
from  common.random_bp import StepBp
from common.binary_inv import *
import sys
from common.raw_elf import RawElfInfo
import os
from tee_time.vs_lib import *
import time
def PRINT(message):
    stars=['*']*os.get_terminal_size().columns
    s=(len(stars)-len(message))//2
    e=s+len(message)
    print(''.join(stars))
    print(''.join(stars[0:s])+message.upper()+''.join(stars[e:]))
    print(''.join(stars))
class SimpleCommand(gdb.Command):
    def __init__ (self,command:str,func):
        self._command = command
        self._func = func
        super (SimpleCommand, self).__init__ (command,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        self._func(arg)
class ScriptHandlerBase:
    def M5_SET_ENV(self,k,var):
        return
    def IS_SYSTEMCALL(self):
        return not self.IS_FULLSYSTEM()
    def IS_FULLSYSTEM(self):
        return not self.IS_SYSTEMCALL()
    def RUN_OUT_DIR(self):
        return ""
    def GET_CONNECT_TIME(self):
       return 0
    def SCHEDULE_STEP_CALL(self,thread,inst_count,reason):
        return ""
    def GET_GDB_REASON_CALL(self):
        return ""
    def GET_SIMULATOR_TICK_CALL(self):
        return ""
    #Simulator fast mode
    def GO_FAST_ENABLED(self):
        return True
    def GO_FAST(self):
        return True
    def GO_SLOW(self):
        return True
    def GEM5_EXIT(self):
        return 
    def GEM5_EXIT_ENABLED(self):
        return False
    #KEP/KDS communication
    def LABEL_CSV_FILE(self):#contains KEPS
        return "label.csv"
    def VS_REPORT_FILE(self):#VictimScan result
        return "report.txt"
    
    def _GET_VICTIM_ELFI(self):
        _elf_file="example.elf"
        _elf_file_system_name=""
        _elf_type="ta"
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)
    def _GET_ATTACK_ELFI(self):
        _elf_file="example.elf"
        _elf_file_system_name=""
        _elf_type="ta"
        return self._get_elfi(_elf_file,_elf_type,_elf_file_system_name)

    def GET_VICTIM_ELFI(self):
        if not hasattr(self,"_victim_elfi"):
            self._victim_elfi=self._GET_VICTIM_ELFI()
        return self._victim_elfi
    def GET_ATTACK_ELFI(self):
        if not hasattr(self,"_attack_elfi"):
            self._attack_elfi=self._GET_ATTACK_ELFI()
        return self._attack_elfi
    def DEL_ELFIS(self):
        if hasattr(self,"_attack_elfi"):
            del self._attack_elfi
        if hasattr(self,"_victim_elfi"):
            del self._victim_elfi
    def _get_elfi(self,_elf_file,_elf_type="elf",_elf_system_name=None,
        _load_offset=0,_threads=None):
        if self.IS_FULLSYSTEM():
            if _elf_type=="elf":
                return RawElfInfo(_elf_file,load_offset=_load_offset,thread=_threads)
            elif _elf_type=="ta":
                return TAElfInfo(_elf_file)
            elif _elf_type=="linux":
                return LinuxElfInfo(_elf_file,_elf_system_name)
                                    
            else:
                print("error")
                return None
        else:
            print("System Call mode")#no load offset
            return RawElfInfo(_elf_file,thread=_threads)
    def getTick(self):
        return self.GET_SIMULATOR_TICK_CALL()
    def clock_start(self):
        self.start_time=time.time()
    def clock_end(self):
        self.end_time=time.time()
    def attack_thread(self):
        return 0
    def setup(self,):
        self.clock_start()
        #only stop if exception is raised
        return
    def has_global_started(self):
        return self._global_started
    def global_start(self,kep,bp):
        self._global_started=True
        return BP_CONTINUE
    def global_end(self,kep,bp):
        self.clock_end()
        print("m5out:",self.RUN_OUT_DIR())
        if self.GEM5_EXIT_ENABLED():
            self.GEM5_EXIT()
        return BP_STOP
    def clean(self):
        self.DEL_ELFIS()
        if self.setupBp is not None:
            self.setupBp.__del__()
    def SCENARIO_END(self):
        """Define the last point where a scenarion will no longer progress
        generally it correponds to GDB final stop.
        if gem5 is exited before it doesn't need to be called
        """
        return
        
    def __init__(self):
        self.setupBp=None
        self._scenario_end_called=False
        KEPStepBp._init_master_handler(
            self.SCHEDULE_STEP_CALL, self.GET_GDB_REASON_CALL,self.GET_SIMULATOR_TICK_CALL)
        self._global_started=False
        pass
    def __del__(self):
        pass