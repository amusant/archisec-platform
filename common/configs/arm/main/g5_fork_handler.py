import os
import signal
import m5
import fcntl
global parent_gem5_process,spawn_new_child
spawn_new_child=False
parent_gem5_process=None
def sigusr1_handler(sig,frame):
    global spawn_new_child
    spawn_new_child=True
    return

def fork_gem5(main_func):
    global parent_gem5_process, spawn_new_child,parent_pipe,pending_restart_msg
    if "GEM5_NO_FORK" in os.environ:
        if os.environ["GEM5_NO_FORK"]=="1":
            print("GEM5 PARENT: RUNNING NORMALLY (NO FORK)")
            return main_func("")
    pending_restart_msg=""
    spawn_new_child=True
    restart_msg=None
   
    signal.signal(signal.SIGUSR1,sigusr1_handler)
    fr,fw=None,None
    while spawn_new_child:
        parent_pipe= os.pipe()
        fcntl.fcntl(parent_pipe[0], fcntl.F_SETFL, os.O_NONBLOCK)
        pid = os.fork()
        spawn_new_child=False
        if pid>0:
            #parent
            os.close(parent_pipe[1])
            
            fr=os.fdopen(parent_pipe[0],'rb')
            out=os.waitpid(pid,0)
            print("GEM5 PARENT: pipe opened")
            restart_msg=""
            print("peeking...")
            print("pekking:",fr.peek(1))
            if len(fr.peek(1))>0:
                restart_msg=fr.read().decode()
            fr.close()
            print("GEM5 PARENT: got",restart_msg)
            print("CHILD EXIT with",out,restart_msg)
        else:
            #child
            os.close(parent_pipe[0])
            parent_gem5_process=os.getppid()
            main_func(restart_msg)
            break
    print("GEM5 PARENT KILLED")
def restart_gem5(msg="",root=None):
    if root is not None:
        root.system.restart_gem5()
    global parent_pipe,pending_restart_msg
    if parent_gem5_process is not None:
        os.kill(parent_gem5_process,signal.SIGUSR1)
        msg=pending_restart_msg+msg
        fw=os.fdopen(parent_pipe[1],'wb',len(msg))
        print("writing to pipe")
        fw.write(msg.encode()+b"\n")
        fw.close()
        exit(0)
def append_restart_message(counter,msg):
    global pending_restart_msg
    if counter==0:
        pending_restart_msg=""
    pending_restart_msg+=msg