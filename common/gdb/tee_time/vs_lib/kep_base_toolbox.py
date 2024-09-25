import gdb

import os
import shutil
import re
from .kep import KEP,gen_label_list,get_GlobalStart
from binary_inv import BP_CONTINUE,BP_STOP
from elf_bp import ElfBp
from elf_info import ElfInfo
from random_bp import StepBp,StepBpHandler
from TA_bp import TABreakpoint,TAElfInfo
from linux_bp import LinuxBreakpoint,LinuxElfInfo

import traceback
import sys
class KEPElfBp(ElfBp):
    def __init__ (self,pos,elf:ElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPElfBp,self).__init__(pos,elf,True)
    def stop(self):
        try:
            self.changeBin()
            return self.KEPfun()
        except BaseException as e:
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
        except:
            traceback.print_exc(file=sys.stdout)
        return BP_STOP
class KEPTABp(TABreakpoint):
    def __init__ (self,pos,elf:TAElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPTABp,self).__init__(pos,elf,True)
    def stop(self):
        try:
            self.changeBin()
            return self.KEPfun()
        except BaseException as e:
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
        except:
            traceback.print_exc(file=sys.stdout)
        return BP_STOP
class KEPLinuxBp(LinuxBreakpoint):
    def __init__ (self,pos,elf:LinuxElfInfo,KEPbp,fun):
        self.KEPbp=KEPbp
        self.KEPfun=fun
        super(KEPLinuxBp,self).__init__(pos,elf,True)
    def stop(self):
        try:
            self.changeBin()
            return self.KEPfun()
        except BaseException as e:
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
        except:
            traceback.print_exc(file=sys.stdout)
        return BP_STOP
class KEPStepBpHandler(StepBpHandler):
    def __init__(self,_schedule_step_fun,_gdb_reason_fun,_tick_fun):
        self._schedule_step_fun=_schedule_step_fun
        self._gdb_reason_fun=_gdb_reason_fun
        self._tick_fun=_tick_fun
        super().__init__()
    def schedule_step(self,thread,inst_count,reason):
        return self._schedule_step_fun(thread,inst_count,reason)
    def getGdbReason(self):
        return self._gdb_reason_fun()
    def tick(self):
        return self._tick_fun()

class KEPStepBp(StepBp):
    _STEP_HANDLER_TYPE=KEPStepBpHandler
    #Passing function arround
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
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
        except:
            traceback.print_exc(file=sys.stdout)
        return BP_STOP
class KEPScopeExitBreakpoint (gdb.FinishBreakpoint):
        def __init__(self,frame,elfi:ElfInfo,kep_bp,fun):
            self.elfi=elfi
            self.elfi.activate()
            self.KEPbp=kep_bp
            self.KEPfun=fun
            self.label_frame=gdb.selected_frame()
            for i in range(1,frame):
                self.label_frame=self.label_frame.older()
            self.abnormal=False
            super(KEPScopeExitBreakpoint,self).__init__(self.label_frame)
        def stop (self):
            print("finish scope:",gdb.selected_frame().name(),
                   gdb.selected_frame().function().print_name,
                  gdb.find_pc_line(gdb.selected_frame().pc()).line)
            try:
                self.elfi.activate()
                return self.KEPfun()
            except BaseException as e:
                print(type(self),e)
                traceback.print_exc(file=sys.stdout)
            except:
                traceback.print_exc(file=sys.stdout)
            return BP_STOP
        def out_of_scope (self):
            self.abnormal=True
            return BP_STOP
        def __del__(self):
            pass
            #self.enabled=False
            #self.delete()
            
class KEP_BaseBp:
    """This class doesn't create any Breakpoint when inited 
    but provide basic tools to handle breakpoint based on KEPs
    """
    #GDB API COMMAND
    def GET_SIMULATOR_TICK_CALL(self):
        return ""
    
    ELFINFO_CLASS=ElfInfo
    BP_CLASS=KEPElfBp#pos,bin,KEP,fun
    STEP_BP_CLASS=KEPStepBp#step,thread,KEP,fun
    SCOPE_BP_CLASS=KEPScopeExitBreakpoint#frame,elfi,KEP,fun
    def __repr__(self):
        return f"{self.name()}:{self.kep.__repr__()}"
    def __init__ (self,kep:KEP,elfi:ElfInfo):
        self.kep=kep
        self.elfi=elfi
        self.ELFINFO_CLASS=type(self.elfi)
        self._additional_ctx=[]
        for i in self.kep.info:
            self.register_additional_ctx(i)
        if self.ELFINFO_CLASS==TAElfInfo:
          self.BP_CLASS=KEPTABp
        elif self.ELFINFO_CLASS==LinuxElfInfo:
          self.BP_CLASS=KEPLinuxBp
    def register_additional_ctx(self,var):
        self._additional_ctx.append(var)
    @classmethod
    def init_KEP_list(cls,kep_list,elfi,*args):
        l=[]
        for k in kep_list:
            b=cls(k,elfi,*args)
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
    def new_scope_exit_bp(self,stop_fun,frame=0):
        return self.SCOPE_BP_CLASS(frame,self.elfi,
                self,stop_fun)
    def getKEP(self)->KEP:
        return self.kep
    def name(self):
        return self.kep.getName()
    def getDelay(self):
        return self.kep.getDelay()
    def getTick(self):
        return self.GET_SIMULATOR_TICK_CALL()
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
    def currExecPos(self):
        sal=gdb.selected_frame().find_sal()
        if sal!=None and sal.symtab!=None:
            curr_pos=f"{sal.symtab.filename}:{sal.line}"
            return curr_pos
        else:
            return "UKN"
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
        if self.kep.isScopeExitGlobal():#obscur other global implementation
            self.bp=self.new_bp(self.kep.pos,self.global_scope_exit_bp_stop)
            return
        elif self.kep.isGlobalStart():
            self.bp=self.new_bp(self.kep.pos,self.global_start)
            return
        elif self.kep.isGlobalEnd():
            self.bp=self.new_bp(self.kep.pos,self.global_end)
            return
        if OnlyGlobal:
            return
        if self.kep.isClassic() or self.kep.isPseudoClassic():
            self.bp=self.new_bp(self.kep.pos,self.bp_stop)
        elif self.kep.isInfo():
            self.bp=self.new_bp(self.kep.pos,self.info_stop)
        elif self.kep.isSpecial() or self.kep.isMessage():
            self.bp=self.new_bp(self.kep.pos,self.message_stop)
        elif self.kep.isRandom():
            self.step_create(self.kep.genRandomStep())
        else:
            print("kep type:",self.kep.getTypeName()," not implemented")

        
    def remove(self):
        if hasattr(self,"bp"):
            self.bp.__del__()
            del self.bp
        if hasattr(self,"delay_bp"):
            self.delay_bp.__del__()
            del self.delay_bp
        if hasattr(self,"scope_bp"):
            self.scope_bp.__del__()
            del self.scope_bp
        if hasattr(self,"step_bp"):
            self.step_bp.__del__()
            del self.step_bp
    def delay_create(self):
        if (self.kep.isDelayed() or self.kep.isRestricted() or self.kep.isScoped()
        or self.kep.isScopedTracker()):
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
    def step_create(self,step_count):
        if(self.kep.isRandom()):
            if hasattr(self,"step_bp"):
                if self.step_bp.isEnabled():
                    self.step_bp.__del__()
                    self.step_bp=self.new_step_bp(step_count,self.step_stop)
                else:
                    self.step_bp.step=step_count
                    self.delay_bp.enabled=True
            else:
                self.step_count=self.new_step_bp(step_count,self.step_stop)
    def _scope_create(self,_fn,frame=0):
        if self.kep.isScoped() or self.kep.isScopedTracker():
            if hasattr(self,"scope_bp"):
                if self.scope_bp.is_valid():
                    self.scope_bp.delete()
            self.scope_bp=self.new_scope_exit_bp(_fn,frame)
    def scope_create(self):
        self._scope_create(self.scope_stop,0)
    def global_scope_exit_bp_stop(self): 
        if self.kep.isGlobalStart():
            self._scope_create(self.global_start)   
            return BP_CONTINUE               
        elif self.kep.isGlobalEnd():
            self._scope_create(self.global_end)
            return BP_CONTINUE
        else:
            print("unknow global BP function:",self.kep.name())
            return BP_STOP   
    #user function
    def info_print(self):
        info=self.kep.info
        if len(info)>0:
            value=str(gdb.parse_and_eval(info))
            print(f"?:{info}:{value}")
    def info_stop(self):
        self.changeBin()
        value=str(gdb.parse_and_eval(self.name()))
        print(f"?:{self.name()}:{value}")
        return BP_CONTINUE
    def message_stop(self):
        print(self.kep.trigger_msg(self.getTick()))
        return BP_CONTINUE
    def bp_stop(self):
        self.changeBin()
        print("BP STOP", self.kep)
        pass
    def delay_stop(self):
        self.changeBin()
        print("DELAY STOP", self.kep)
        return BP_CONTINUE
        pass
    def scope_stop(self):
        self.changeBin()
        print("SCOPE EXIT STOP", self.kep)
        return BP_CONTINUE
        pass
    def step_stop(self):
        self.changeBin()
        print("STEP STOP", self.kep)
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
    def random_stop(self):
        self.changeBin()
        print("GLOBAL END", self.kep)
        pass
    
    
    
def PRINT(message):
    stars=['*']*os.get_terminal_size().columns
    s=(len(stars)-len(message))//2
    e=s+len(message)
    print(''.join(stars))
    print(''.join(stars[0:s])+message.upper()+''.join(stars[e:]))
    print(''.join(stars))