
import gdb
import sys,traceback

class Executor:
    def __init__(self, cmd):
        self.__cmd = cmd

    def __call__(self):
        gdb.execute(self.__cmd)
    def post(self):
        gdb.post_event(self)
class StepBpHandler:
    #command description
    def _SCHEDULE_STEP_CMD(self,thread,inst_count,reason):
        return f"monitor step:{thread},{inst_count},{reason}"
    def _GET_GDB_REASON_CMD(self):
        return "monitor getGdbReason"
    def _GET_TICK_CMD(self):
        return "monitor tick"
    #excecute command
    def schedule_step(self,thread,inst_count,reason):
        gdb.execute(self._SCHEDULE_STEP_CMD(thread,inst_count,reason),to_string=True)
    def getGdbReason(self):
        return gdb.execute(self._GET_GDB_REASON_CMD(),to_string=True)
    def tick(self):
        return int(gdb.execute(self._GET_TICK_CMD()))
    def __init__(self):
        self.queue={}
        self.register_handler()

    def thread_count(self):
        return len(gdb.selected_inferior().threads())

    def BP_check(self,bp):#return True if correct
        if bp.__step<=0:
            return False
        if bp.__thread>=self.thread_count() or bp.__thread<0:
            return False
        return True
    def hup_handler(self):
        id=self.getGdbReason()
        if not id in self.queue.keys():
            print ("unkown StepBp id:",id)
            return True #stop
        bp=self.queue[id]
        bp.__scheduled=False
        del self.queue[id]
        if not bp.__enabled:
            return False#continue
        #calling the user defined-stop function
        r=bp.stop()
        #rescheduling bp if still enabled
        if bp.__enabled and not bp.__scheduled:
            self.schedule(bp)
        if not bp.__enabled and bp.__temp:
            bp.__del__()
            del bp
        return r
    
    def updateTick(self):
        t=self.tick()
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
        self.schedule_step(bp.__thread,bp.__step,id)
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
                    if event.stop_signal == "SIGHUP": #HUP
                        if not self.hup_handler():
                            gdb.post_event(Executor("c"))
                        else:
                            print("SIGHUP:stopped")
            except BaseException as e:
                print(type(event),event,event.stop_signal)
                print(type(self),e)
                traceback.print_exc(file=sys.stdout)
        print("registering stepBpHandler:",type(self))
        gdb.events.stop.connect(stop_handler)

class StepBp:
    _STEP_HANDLER_TYPE=StepBpHandler
    step=0
    thread=0
    enabled=False
    @classmethod
    def _init_master_handler(self,*args, **kwargs):
        if not hasattr(StepBp,"MASTER_HANDLER"):
            #Only one master handler is allowed
            StepBp.MASTER_HANDLER=self._STEP_HANDLER_TYPE(*args, **kwargs)
    def __init__(self,step=-1,thread=-1,enabled=False,temp=False):
        if thread<0:
            thread=gdb.selected_thread().num-1
        self.__step = step
        self.__thread = thread
        self.__enabled=False
        self.__scheduled=False
        self.__temp=temp
        if enabled:
            self._enable()
    def _enable(self):
        self.__enabled=True
        StepBp._init_master_handler()
        StepBp.MASTER_HANDLER.schedule(self)
    def _disable(self):
        self.__enabled=False
        StepBp._init_master_handler()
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
        elif name =="_StepBp__temp" or name=="_StepBpHandler__temp":
            return self.__temp
        else:
            raise AttributeError("StepBp don't have " + name + " attribute")
    def stop(self):
        return False #continue
    def __del__(self):
        if self.__enabled:
            self._disable()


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
    
