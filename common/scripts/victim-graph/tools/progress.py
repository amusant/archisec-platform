import time
import math
import sys

class ProgressMeasurement:
    
    def __init__(self):
        self.start_time=time.time_ns()
        self.total_step=None
        self.curr_step=0
        self.last_print_time=0
        
    def start(self):
        self.start_time=time.time_ns()
        
    def report_step(self,step,total=None):
        if total!=None:
            self.total_step=total
        self.curr_step=step
        self.curr_time=time.time_ns()
        return self.curr_progress()
    def report_1_step(self,total=None):
        return self.report_step(self.curr_step+1,total)
    def curr_progress(self):
        t=None
        if self.curr_step>0:
            t=self.remaing_time()
        return self._time_string(t)
    def step_over_total(self):
        max_char_step=math.ceil(math.log10(self.total_step))
        return ("{0:"+str(max_char_step)+"}/{1:"+str(max_char_step)+"}").format(self.curr_step,self.total_step)
    def time_per_step(self):
        return (self.curr_time-self.start_time)/self.curr_step
    def remaing_time(self):
        return (self.total_step-self.curr_step)*self.time_per_step()
    def _time_string(self,t):
        if t==None:
            return "---:--:--.--"
        t=t/10**9
        m=(t//60)%60
        h=(t//60)//60
        s=t%60
        return f"{int(h):3}:{int(m):02}:{s:04.04}"
    def print_basic_msg(self):
        if (time.time_ns()-self.last_print_time)>10**9: 
            self.print_progress_msg(f"step:{self.step_over_total()} remaining:{self.curr_progress()}")
    def print_progress_msg(self,*args):
        if (time.time_ns()-self.last_print_time)>10**9: 
            msg=""
            for a in args:
                if type(a)==str:
                    msg+=a
                elif hasattr(a,"__repr__"):
                    msg+=a.__repr__()
                elif hasattr(a,"__str__"):
                    msg+=str(a)
                else:
                    msg+=str(a)
            sys.stdout.flush()
            sys.stdout.write("\r\033[2K\r")
            sys.stdout.flush()
            sys.stdout.write(msg)
            sys.stdout.flush()
            self.last_print_time=time.time_ns()