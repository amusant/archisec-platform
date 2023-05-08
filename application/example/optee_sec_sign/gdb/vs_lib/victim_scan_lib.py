import gdb

import os
import shutil
import re
from vscan import DynamicVScan
from kep import KEP,gen_label_list,get_GlobalStart
from binary_inv import BinIndpBP
from elf_bp import ElfBp
from elf_info import ElfInfo
from random_bp import StepBp
from TA_bp import TABreakpoint,TAElfInfo
from linux_bp import LinuxBreakpoint,LinuxElfInfo
from monitor import tick()
class KEPElfBp(ElfBp):
    def __init__ (self,pos,elf:ElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPElfBp,self).__init__(pos,elf,True)
    def stop(self):
        self.KEPfun(self.KEPbp)
        
class KEPTABp(TABreakpoint):
    def __init__ (self,pos,elf:TAElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPElfBp,self).__init__(pos,elf,True)
    def stop(self):
        return self.KEPfun(self.KEPbp)
class KEPStepBp(StepBp):
    def __init__(self, step, thread,KEPbp,fun):
        #default: thread=-1, step=-1
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super().__init__(step, thread, True)
    def stop(self):
        self.enabled=False
        return self.KEPfun(self.KEPbp)
class KEP_BaseBp:
    ELFINFO_CLASS=ElfInfo
    BP_CLASS=KEPElfBp#pos,bin,KEP,fun
    STEP_BP_CLASS=KEPStepBp#step,bin,KEP,fun
    def __init__ (self,kep:KEP,elfi:ElfInfo):
        self.kep=kep
        self.elfi=elfi
    def new_bp(self,pos,stop_fun):
        return self.BP_CLASS(pos,self.elfi,
                self,stop_fun)
    def new_step_bp(self,step,stop_fun):
        return self.STEP_BP_CLASS(
                step,
                self,stop_fun)
    def getTick(self):
        return tick()
class KEP_Vicitim