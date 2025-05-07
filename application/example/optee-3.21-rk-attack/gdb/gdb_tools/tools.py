import gdb

class Executor:
    def __init__(self, cmd):
        self.__cmd = cmd

    def __call__(self):
        gdb.execute(self.__cmd)
    def post(self):
        gdb.post_event(self)
        
def tick():
    return int(gdb.execute("monitor tick",to_string=True))
BP_CONTINUE=False
BP_STOP=True
def m5out():
    return gdb.execute("monitor m5out",to_string=True)

def m5setenv(key,value):
    gdb.execute(f"monitor setenv:{key},{value}")

def monitor(fun,to_string=False):
    return gdb.execute("monitor "+fun,to_string=to_string)
def cache_flush():
    monitor("flush")

def goSlow():
    monitor("slow")
    
def goFast():
    monitor("fast")
    pass
global FS_SE
FS_SE=None
def is_fullsystem():
    global FS_SE
    if FS_SE==None:
        FS_SE=monitor("fs_se",True)
    if(FS_SE=="fs"):
        return True
    else:
        return False
def is_systemcall():
    global FS_SE
    if FS_SE==None:
        FS_SE=monitor("fs_se",True)
    if(FS_SE=="se"):
        return True
    else:
        return False
class LeaveGem5WhenExit():
    def __init__(self):
        print("Exiting will close gem5....")
        def auto(event):
            self.main()
        gdb.events.inferior_deleted.connect(auto)
        pass
    def main(self):
        monitor("exit:0")
    def __del__(self):
        monitor("exit:0")

