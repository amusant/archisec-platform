
import gdb
import sys
import os
import tools


import time
import auto_elf

class SimpleCommand(gdb.Command):
    def __init__ (self,command:str,func,no_args=False):
        self._command = command
        self._func = func
        self._no_args=no_args
        super (SimpleCommand, self).__init__ (command,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        if self._no_args:
            self._func(arg)
        else:
            self._func(arg)
class Executor:
    def __init__(self, cmd):
        self.__cmd = cmd

    def __call__(self):
        gdb.execute(self.__cmd)
    def post(self):
        gdb.post_event(self)
        
gdb.execute("set pagination off")
def GET_M5OUT_DIR():
    global M5OUT_DIR
    return M5OUT_DIR
def GET_CONNECT_TIME():
    global  CONNECT_TIME
    return CONNECT_TIME

def CONNECT_GEM5(port,loop):
    print("GDB_PORT:",port)
    if port=="":
        return
    if loop:
        while(True):
            try:
                gdb.execute(f"target remote localhost:{port}")
                break
            except:
                pass
    else:
        gdb.execute(f"target remote localhost:{port}")
def CONNECT_GHIDRA(mi2):
    print("MI2:",mi2)
    if mi2!="":
        gdb.execute(f"new-ui mi2 /dev/pts/{mi2}")

RESETABLE_GDB_GEM5_MAIN=None     
GEM5_RESTARTING=False    
def RESETABLE_GDB_GEM5(main_func,*args, **kwargs):
    global GEM5_RESET_COUNT,RESETABLE_GDB_GEM5_MAIN
    GEM5_RESET_COUNT=0
    INIT_GDB_GEM5()
    RESETABLE_GDB_GEM5_MAIN=main_func
    RESETABLE_GDB_GEM5_MAIN(GEM5_RESET_COUNT,*args, **kwargs)
    #gdb.execute("c")
    #print("UNEXPECTED MESSAGE")
def RESETING_GDB_RUN():
    global GEM5_RESET_COUNT,RESETABLE_GDB_GEM5_MAIN
    if RESETABLE_GDB_GEM5_MAIN is not None:
        GEM5_RESET_COUNT+=1
        RESETABLE_GDB_GEM5_MAIN(GEM5_RESET_COUNT)
    else:
        print("RESETABLE_GDB_GEM5_MAIN not defined")

def RESTART_GEM5():
    global GEM5_RESTARTING
    GEM5_RESTARTING=True
    gdb.execute("monitor restart")
    
class RestartGem5Cmd(gdb.Command):
    def __init__ (self,):
        super (RestartGem5Cmd, self).__init__ ("restart_gem5",gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        RESTART_GEM5()
def GDB_GEM5_CONTINUE():
    gdb.post_event(Executor("c"))
def GDB_GEM5_INTERRUPT():
    gdb.post_event(Executor("interrupt"))
def INIT_GDB_GEM5(NO_SYMBOL=False):
    global M5OUT_DIR,GDB_PORT,CONNECT_TIME
    SimpleCommand("restart_gem5",lambda args:RESTART_GEM5())
    SimpleCommand("print_m5out",lambda args:print(GET_M5OUT_DIR()))
    
    GDB_PORT=os.environ["GDB_PORT"]
    if "MI2" in os.environ:
        MI2=os.environ["MI2"]
        CONNECT_GHIDRA(MI2)
    #GDB config
    gdb.execute("set remote Z-packet on")
    gdb.execute("set remote software-breakpoint-packet on")
    gdb.execute("set remote hardware-breakpoint-packet off")
    gdb.execute("set confirm off")
    gdb.execute("set pagination off")
    gdb.execute("set max-value-size unlimited")

    
    if not "GDB_CONNECT_LOOP" in os.environ.keys():
        os.environ["GDB_CONNECT_LOOP"]="0"
    GDB_CONNECT_LOOP=os.environ["GDB_CONNECT_LOOP"]
    print("GDB_CONNECT_LOOP:",GDB_CONNECT_LOOP)
    loop=(GDB_CONNECT_LOOP=="1")
    
    def delayed_reconnect_handler():
        global RESETABLE_GDB_GEM5_MAIN
        time.sleep(1)
        print("DELAYED CONNECT")
        #time.sleep(5)
        CONNECT_GEM5(GDB_PORT,loop)
        #continue

        RESETING_GDB_RUN()

    def connect_handler(event):
        global GEM5_RESTARTING
        print("GEM5 EXITED")
        if GEM5_RESTARTING:
            GEM5_RESTARTING=False
            gdb.post_event(delayed_reconnect_handler)
    def inferior_deleted(event):
        print("INFERIOR DELETED")
    #connect
    CONNECT_GEM5(GDB_PORT,loop)
    gdb.events.inferior_deleted.connect(inferior_deleted)
    gdb.events.exited.connect(connect_handler)
    if not NO_SYMBOL:
        auto_elf.ADD_SYMBOL_DIR()
        auto_elf.REGISTER_ALL_SYMBOL_ELF()
    
    #gdb.execute("")
    if gdb.selected_inferior().connection_num!=None:
        M5OUT_DIR=tools.m5out()
        os.chdir(M5OUT_DIR)
        print("m5out",M5OUT_DIR)
        CONNECT_TIME=time.time()