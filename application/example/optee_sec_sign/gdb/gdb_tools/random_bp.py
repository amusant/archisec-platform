
import gdb
from tools import *
import sys,traceback

class StepBpHandler:
    def __init__(self):
        self.queue={}
        self.register_handler()
    def getReason(self):
        return monitor("getGdbReason",to_string=True)
    def thread_count(self):
        return len(gdb.selected_inferior().threads())
    def step_message(self,thread,inst_count,reason):
        monitor(f"step:{thread},{inst_count},{reason}",to_string=True)
    def BP_check(self,bp):#return True if correct
        if bp.__step<=0:
            return False
        if bp.__thread>=self.thread_count() or bp.__thread<0:
            return False
        return True
    def hup_handler(self):
        id=self.getReason()
        if not id in self.queue.keys():
            print ("unkown StepBp id:",id)
            return False #continue
        bp=self.queue[id]
        bp.__scheduled=False
        del self.queue[id]
        if not bp.__enabled:
            return False#continue
        r=bp.stop()
        if bp.__enabled and not bp.__scheduled:
            self.schedule(bp)
        return r
    
    def updateTick(self):
        t=tick()
        if not hasattr(self,"curr_tick") or self.curr_tick!=t:
            self.curr_tick=t
            self.bp_on_curr_tick=0
    def genNewBpName(self):
        self.updateTick()
        self.bp_on_curr_tick+=1
        return f"step:{self.curr_tick}_{self.bp_on_curr_tick}"
    def schedule(self,bp):
        if(not self.BP_check(bp)):
            print("BP check failed",bp.__thread,bp.__step)
            return
        id=self.genNewBpName()
        bp.__id=id
        self.queue[id]=bp
        self.schedule_next(id)
    def schedule_next(self,id):
        bp=self.queue[id]
        bp.__scheduled=True
        self.step_message(bp.__thread,bp.__step,id)
    def deschedule(self,bp):
        if hasattr(bp,"__id"):
            id=bp.__id
            if id in self.queue:
                del self.queue[id]
            bp._enabled=False
    def register_handler(self):
        def stop_handler(event):
            try:
                if hasattr(event,"stop_signal"):
                    print(type(event),event,event.stop_signal)
                    if event.stop_signal == "SIGHUP": #HUP
                        if not self.hup_handler():
                            gdb.post_event(Executor("c"))
                        else:
                            print("SIGHUP:stopped")
                else:
                    print(type(event),event)
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
        print("registering StepBpHandler")
        gdb.events.stop.connect(stop_handler)

class StepBp:
    step=0
    thread=0
    enabled=False
    def _init_master_handler(self):
        if not hasattr(StepBp,"MASTER_HANDLER"):
            StepBp.MASTER_HANDLER=StepBpHandler()
    def __init__(self,step=-1,thread=-1,enabled=False):
        if thread<0:
            thread=gdb.selected_thread().num-1
        self.__step = step
        self.__thread = thread
        self.__enabled=False
        self.__scheduled=False
        if enabled:
            self._enable()
    def _enable(self):
        self.__enabled=True
        self._init_master_handler()
        StepBp.MASTER_HANDLER.schedule(self)
    def _disable(self):
        self.__enabled=False
        self._init_master_handler()
        StepBp.MASTER_HANDLER.deschedule(self)
        
    def isEnabled(self):
        return self.__enabled
    def sched_id(self):
        if hasattr(self,"__id"):
            return self.__id
        else:
            return None
    def __setattr__(self,name,value):
        if name == "enabled":
            if value:
                self._enable()
            else:
                self._disable()
        elif name =="thread":
                self.__thread=value
                if self.__enabled:
                    self._disable()
                    self._enable()
        elif name =="step":
                self.__step=value
                if self.__enabled:
                    self._disable()
                    self._enable()
        else: 
            super(StepBp, self).__setattr__(name,value)
    def __getattr__(self,name):
        if name == "_StepBp__enabled"or name=="_StepBpHandler__enabled":
              return self.__enabled
        elif name =="_StepBp__thread" or name=="_StepBpHandler__thread":
            return self.__thread
        elif name =="_StepBp__step" or name=="_StepBpHandler__step":
            return self.__step
        else:
            raise AttributeError("StepBp don't have " + name + " attribute")
    def stop(self):
        return False #continue
    def __del__(self):
        if self.__enabled:
            self.__disable()


class ExampleBp(StepBp):
    def __init__(self,step,thread):
        super(ExampleBp,self).__init__(step,thread)
        self.step = step
        self.thread = thread
        self.enabled=True
    def stop(self):
        print("Example BP")
        self.enabled=False#disabling
        return False#Continue
    
