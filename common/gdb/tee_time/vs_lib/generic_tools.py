from common.random_bp import StepBp,StepBpHandler
from .kep_base_toolbox import KEPStepBpHandler
import traceback
import sys
from common.elf_bp import BP_CONTINUE,BP_STOP

class ThreadFuncStep(StepBp):
    #we use the KEP step handler for simplicity
    _STEP_HANDLER_TYPE=KEPStepBpHandler
    #Passing function arround
    def __init__(self, thread,fun):
        #default: thread=-1, step=-1
        self.thread_fun=fun
        super(ThreadFuncStep,self).__init__(1, thread, True,True)
    def stop(self):
        self.enabled=False
        try:
            self.thread_fun()
            return BP_CONTINUE
        except BaseException as e:
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
        except:
            traceback.print_exc(file=sys.stdout)
        return BP_STOP
    
def run_function_on_thread(thread,func):
    ThreadFuncStep(thread,func)