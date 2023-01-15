import gdb
from tools import *


class StepBpHandler:
    def __init__(self):
        self.queue={}
        self.register_handler()
    def getReason(self):
        monitor("getGdbReason",to_string=True)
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
        if not id in self.queue:
            return True #continue
        bp=self.queue[id]
        del self.queue[id]
        if not bp.isEnabled():
            return True #continue
        r=bp.stop()
        if bp.isEnabled():
            self.schedule(bp)
        return r
    
    def updateTick(self):
        t=tick()
        if self.curr_tick!=t:
            self.curr_tick=t
            self.bp_on_curr_tick=0
    def genNewBpName(self):
        self.updateTick()
        self.bp_on_curr_tick+=1
        return f"{self.curr_tick}:{self.bp_on_curr_tick}"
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
        self.step_message(bp.__thread,id.__step,id)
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
                        if self.hup_handler():
                            gdb.post_event(Executor("c"))
                else:
                    print(type(event),event)
            except Exception as e:
                print(e)
        gdb.events.stop.connect(stop_handler)

class StepBp:
    MASTER_HANDLER=StepBpHandler()
    def __init__(self,step,thread,enabled):
        self.__step = step
        self.__thread = thread
        if enabled:
            self.__enable()
    def __enable(self):
        StepBp.MASTER_HANDLER.schedule(self)
        self.__enabled=True
    def __disable(self):
        StepBp.MASTER_HANDLER.deschedule(self)
        self.__enabled=False
    def isEnabled(self):
        return self.__enabled
    def sched_id(self):
        if hasattr(self,"__id"):
            return self.__id
        else:
            return None
    def setattr(self,name,value):
        if name == "enabled":
            if value:
                self.__enable()
            else:
                self.__disable()
        elif name =="thread":
                self.__thread=value
                if self.isEnabled():
                    self.__disable()
                    self.__enable()
        elif name =="step":
                self.__step=value
                if self.isEnabled():
                    self.__disable()
                    self.__enable()
        else: 
            setattr(self,name,value)
    def getattr(self,name):
        if name == "enabled":
              return self.__enabled
        elif name =="thread":
            return self.__thread
        elif name =="step":
            return self.__step
        else:
            return getattr(self,name)
    def stop(self):
        return False #stop
    def __del__(self):
        if self.isEnabled():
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
        return True#Continue