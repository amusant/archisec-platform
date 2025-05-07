import os
import signal

global parent_gem5_process,spawn_new_child
spawn_new_child=False
parent_gem5_process=None
def sigusr1_handler(sig,frame):
    global spawn_new_child
    spawn_new_child=True
    return

def fork_gem5(main_func):
    global parent_gem5_process, spawn_new_child
    spawn_new_child=True
    signal.signal(signal.SIGUSR1,sigusr1_handler)
    while spawn_new_child:
        pid = os.fork()
        spawn_new_child=False
        if pid>0:
            #parent
            out=os.waitpid(pid,0)
            print("CHILD EXIT with",out)
           
        else:
            #child
            parent_gem5_process=os.getppid()
            main_func()
            break
    print("GEM5 PARENT KILLED")
def restart_gem5():
    if parent_gem5_process is not None:
        os.kill(parent_gem5_process,signal.SIGUSR1)
        exit(0)