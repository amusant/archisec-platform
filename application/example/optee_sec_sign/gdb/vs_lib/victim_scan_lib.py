import gdb

import os
import shutil
import re
from vscan import DynamicVScan
from kep import KEP,gen_label_list,get_GlobalStart
from binary_inv import BinIndpBP,BP_CONTINUE,BP_STOP
from elf_bp import ElfBp
from elf_info import ElfInfo
from random_bp import StepBp
from TA_bp import TABreakpoint,TAElfInfo
from linux_bp import LinuxBreakpoint,LinuxElfInfo
from tools import tick
import traceback
import sys
class KEPElfBp(ElfBp):
    def __init__ (self,pos,elf:ElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPElfBp,self).__init__(pos,elf,True)
    def stop(self):
        try:
            return self.KEPfun()
        except BaseException as e:
            print(e)
            traceback.print_exc(file=sys.stdout)
            return BP_STOP
class KEPTABp(TABreakpoint):
    def __init__ (self,pos,elf:TAElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPTABp,self).__init__(pos,elf,True)
    def stop(self):
        try:
            return self.KEPfun()
        except BaseException as e:
            print(e)
            traceback.print_exc(file=sys.stdout)
            return BP_STOP
class KEPLinuxBp(LinuxBreakpoint):
    def __init__ (self,pos,elf:LinuxElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPLinuxBp,self).__init__(pos,elf,True)
    def stop(self):
        try:
            return self.KEPfun()
        except BaseException as e:
            print(e)
            traceback.print_exc(file=sys.stdout)
            return BP_STOP
class KEPStepBp(StepBp):
    def __init__(self, step, thread,KEPbp,fun):
        #default: thread=-1, step=-1
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPStepBp,self).__init__(step, thread, True)
    def stop(self):
        self.enabled=False
        try:
            return self.KEPfun()
        except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
                return BP_STOP
class KEPScopeExitBreakpoint (gdb.FinishBreakpoint):
        def __init__(self,frame,elfi:ElfInfo,kep_bp,fun):
            self.elfi=elfi
            self.elfi.activate()
            self.KEPbp=kep_bp
            self.KEPfun=fun
            self.label_frame=gdb.selected_frame()
            for i in range(1,len(frame)):
                self.label_frame=self.label_frame.older()
            self.abnormal=False
            super(KEPScopeExitBreakpoint,self).__init__(self.label_frame)
        def stop (self):
            try:
                return self.KEPfun()
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
        def out_of_scope (self):
            self.abnormal=True
            return self.KEPfun()
class KEP_BaseBp:
    """This class doesn't create any Breakpoint when inited 
    but provide basic tools to handle breakpoint based on KEPs
    """
    ELFINFO_CLASS=ElfInfo
    BP_CLASS=KEPElfBp#pos,bin,KEP,fun
    STEP_BP_CLASS=KEPStepBp#step,thread,KEP,fun
    SCOPE_BP_CLASS=KEPScopeExitBreakpoint#frame,elfi,KEP,fun
    def __init__ (self,kep:KEP,elfi:ElfInfo):
        self.kep=kep
        self.elfi=elfi
        self.ELFINFO_CLASS=type(self.elfi)
        if self.ELFINFO_CLASS==TAElfInfo:
          self.BP_CLASS=KEPTABp
        elif self.ELFINFO_CLASS==LinuxElfInfo:
          self.BP_CLASS=KEPLinuxBp
    @classmethod
    def init_KEP_list(cls,kep_list,elfi):
        l=[]
        for k in kep_list:
            b=cls(k,elfi)
            l.append(b)
        return l
    @classmethod
    def isolateStartBp(cls,bp_list):
        for b in bp_list:
            if b.isStart():
                return b
    @classmethod
    def isolateEndBp(cls,bp_list):
        for b in bp_list:
            if b.isEnd():
                return b
    def new_bp(self,pos,stop_fun):
        return self.BP_CLASS(pos,self.elfi,
                self,stop_fun)
    def new_step_bp(self,step,stop_fun):
        return self.STEP_BP_CLASS(
                step,-1,
                self,stop_fun)
    def init_scope_exit_bp(self,stop_fun,frame=0):
        return self.SCOPE_BP_CLASS(frame,self.elfi,
                self,stop_fun)
    def name(self):
        return self.kep.getName()
    def getDelay(self):
        return self.kep.getDelay()
    def getTick(self):
        return tick()
    def getLength(self):
        return self.kep.getLength()
    def getCurrentThread(self):
        return gdb.selected_thread()-1
    def changeBin(self):
        self.elfi.activate()
    def isStart(self):
        return self.kep.isGlobalStart()
    def isEnd(self):
        return self.kep.isGlobalEnd()
    #Create function
    def create(self,OnlyGlobal=False):
        """Create Breakpoint associted with the KEP
            The breakpoint is created enabled
        Args:
            OnlyGlobal (bool, optional): Only create start and end breakpoint. Defaults to False.
        """
        if hasattr(self,"bp"):
            print("already has bp")
            return
        if self.kep.isGlobalStart():
            self.bp=self.new_bp(self.kep.pos,self.global_start)
            return
        elif self.kep.isGlobalEnd():
            self.bp=self.new_bp(self.kep.pos,self.global_end)
            return
        if OnlyGlobal:
            return
        if self.kep.isClassic():
            self.bp=self.new_bp(self.kep.pos,self.bp_stop)
        elif self.kep.isInfo():
            self.bp=self.new_bp(self.kep.pos,self.info_stop)
        elif self.kep.isRandom():
            print("not implemented")
        else:
            print("type not implemented")
    def delay_create(self):
        if self.kep.isDelayed() or self.kep.isRestricted():
            delay=self.getDelay()
            if hasattr(self,"delay_bp"):
                if self.delay_bp.isEnabled():
                    self.delay_bp.__del__()
                    self.delay_bp=self.new_step_bp(delay,self.delay_stop)
                else:
                    self.delay_bp.step=delay
                    self.delay_bp.enabled=True
            else:
                self.delay_bp=self.new_step_bp(delay,self.delay_stop)
    #user function
    def info_stop(self):
        self.changeBin()
        value=str(gdb.parse_and_eval(self.name()))
        print(f"?:{self.name()}:{value}")
    def bp_stop(self):
        self.changeBin()
        print("BP STOP", self.kep)
        pass
    def delay_stop(self):
        self.changeBin()
        print("DELAY STOP", self.kep)
        return BP_CONTINUE
        pass
    def global_start(self):
        self.changeBin()
        print("GLOBAL START", self.kep)
        pass
    def global_end(self):
        self.changeBin()
        print("GLOBAL END", self.kep)
        pass
