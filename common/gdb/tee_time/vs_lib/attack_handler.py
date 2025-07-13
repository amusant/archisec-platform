import gdb

import os
import shutil
import re
from .kep import KEP,gen_label_list,get_GlobalStart
from common.binary_inv import BinIndpBP,BP_CONTINUE,BP_STOP
from common.elf_bp import ElfBp
from common.elf_info import ElfInfo
from common.random_bp import StepBp
from common.TA_bp import TABreakpoint,TAElfInfo
from common.linux_bp import LinuxBreakpoint,LinuxElfInfo
from gdb_tools.tools  import tick,monitor
import traceback
import sys
class AttackHandler:
    class _AttackHandlerBP():
        def __init__(self,handler,pos,func,*args, **kwargs):
            self.handler=handler
            self.func=func
            self.args=args
            self.kwargs=kwargs
            super(AttackHandler._AttackHandlerBP,self).__init__(
                pos,
                self.handler.attack_elfi(),
                True,
            )
        def stop(self):
            try:
                return self.func(*self.args,**self.kwargs)
            except BaseException as e:
                print(type(self),e)
                traceback.print_exc(file=sys.stdout)
            except:
                traceback.print_exc(file=sys.stdout)
            return BP_STOP


    #class AttackBreakpoint(_AttackHandlerBP):
    #    def __init__(self,handler,pos,func,*args, **kwargs):
    #        super(AttackHandler.AttackBreakpoint,self).__init__(
    #            pos,
    #            handler,
    #            func,*args, **kwargs
    #        )

    
    #LINUX
    class AttackLinuxBp(_AttackHandlerBP,LinuxBreakpoint):
        def __init__(self,handler,pos,func,*args, **kwargs):
            super(AttackHandler.AttackLinuxBp,self).__init__(handler,pos,func,*args, **kwargs)
    #Trusted Application
   
    class AttackTABp(_AttackHandlerBP,TABreakpoint):
        def __init__(self,handler,pos,func,*args, **kwargs):
            super(AttackHandler.AttackTABp,self).__init__(handler,pos,func,*args, **kwargs)
    #ELFI
    class AttackElfBp(_AttackHandlerBP,ElfBp):
        def __init__(self,handler,pos,func,*args, **kwargs):
            super(AttackHandler.AttackElfBp,self).__init__(handler,pos,func,*args, **kwargs)
       
    def __init__(self,elfi:ElfInfo,start_pos,end_pos):
        self.elfi=elfi
        self.start=start_pos
        self.end=end_pos
        self.attack_thread=None
        self.extracter=None
        self.on_the_fly=None
    def attack_elfi(self):
        return self.elfi
    def getCNT(self)->int:
        return 0
        
    def create_handler_bps(self):
        """Create start and stop Bp
        """
        self.start_bp=self.create_bp(self.start,self.start_stop)
        self.end_bp=self.create_bp(self.end,self.end_stop)
        if self.on_the_fly:
            self.on_the_fly_bp=self.create_bp(self.on_the_fly,self.on_the_fly_stop)
    def remove_handler_bps(self):
        if(hasattr(self,"start_bp")):
            self.start_bp.__del__()
        if(hasattr(self,"end_bp")):
            self.end_bp.__del__()
        if(hasattr(self,"extracter_bp")):
            self.extracter_bp.__del__()
        if(hasattr(self,"on_the_fly_bp")):
            self.on_the_fly_bp.__del__()
             
    def create_bp(self,pos,func,*args, **kwargs):
        elfi=self.attack_elfi()
        if type(elfi)==TAElfInfo:
            return AttackHandler.AttackTABp(self,pos,func,*args, **kwargs)
        elif type(elfi)==LinuxElfInfo:
            return AttackHandler.AttackLinuxBp(self,pos,func,*args, **kwargs)
        else:
            return AttackHandler.AttackElfBp(self,pos,func,*args, **kwargs)
    def create_extracter(self):
        if self.extracter:
            self.extracter_bp=self.create_bp(self.extracter,self.extracter_stop)
    def start_stop(self):
        print("default start stop")
        return BP_CONTINUE
    def end_stop(self):
        print("default end stop")
        return BP_CONTINUE
    def extracter_stop(self):
        print("default extracter stop")
        return BP_CONTINUE
    def on_the_fly_stop(self):
        print("default on the fly stop")
        return BP_CONTINUE