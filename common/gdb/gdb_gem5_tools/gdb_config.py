
import gdb
import sys
import os
import gdb_tools.tools as tools
import traceback

import time
import gdb_tools.auto_elf as auto_elf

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
    os.environ["GDB_PORT"]=port

def CONNECT_GHIDRA(mi2):
    print("MI2:",mi2)
    if mi2!="":
        gdb.execute(f"new-ui mi2 /dev/pts/{mi2}")

RESETABLE_GDB_GEM5_MAIN=None     
GEM5_RESTARTING=False    
BONUS_RESTART_DELAY=0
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
        try:
            RESETABLE_GDB_GEM5_MAIN(GEM5_RESET_COUNT)
        except BaseException as e:
                traceback.print_exc(file=sys.stdout)
                raise e
        except:
            traceback.print_exc(file=sys.stdout)
            raise BaseException("Unknown exception")
    else:
        print("RESETABLE_GDB_GEM5_MAIN not defined")

def RESTART_GEM5(msg="",delayed=False,from_cpt=None):
    global GEM5_RESTARTING,BONUS_RESTART_DELAY
    GEM5_RESTARTING=True
    if from_cpt is not None:
        msg=f"cpt:{from_cpt}\n"+msg
    msg=msg.replace("\n","§")
    BONUS_RESTART_DELAY=len(msg)/200
    #avoiding too long messages
    i=0
    while (len(msg)-i)>100:
        gdb.execute(f"monitor restart_msg:{i}:{msg[i:i+100]}")
        i+=100
    if delayed:
        gdb.post_event(Executor(f"monitor restart:{msg[i:]}"))
    else:
        print(f"RESTARTING WITH {msg[i:]}")
        gdb.execute(f"monitor restart:{msg[i:]}")
         
        
        
    
#class RestartGem5Cmd(gdb.Command):
#    def __init__ (self,):
#        super (RestartGem5Cmd, self).__init__ ("restart_gem5",gdb.COMMAND_USER)
#    def invoke (self, arg, from_tty):
#        RESTART_GEM5()
def GDB_GEM5_CONTINUE():
    gdb.post_event(Executor("c"))
def GDB_GEM5_INTERRUPT():
    gdb.post_event(Executor("interrupt"))
def INIT_GDB_GEM5(NO_SYMBOL=False):
    global M5OUT_DIR,GDB_PORT,CONNECT_TIME
    SimpleCommand("restart_gem5_on_cpt",lambda args:RESTART_GEM5("",False,from_cpt=args))
    SimpleCommand("restart_gem5",lambda args:RESTART_GEM5(args))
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
    os.environ["MAIN"]=os.path.realpath(".")
    
    if not "GDB_CONNECT_LOOP" in os.environ.keys():
        os.environ["GDB_CONNECT_LOOP"]="0"
    GDB_CONNECT_LOOP=os.environ["GDB_CONNECT_LOOP"]
    print("GDB_CONNECT_LOOP:",GDB_CONNECT_LOOP)
    loop=(GDB_CONNECT_LOOP=="1")
    
    def delayed_reconnect_handler():
        global RESETABLE_GDB_GEM5_MAIN,BONUS_RESTART_DELAY
        time.sleep(1+BONUS_RESTART_DELAY)
        print("DELAYED CONNECT")
        #time.sleep(5)
        CONNECT_GEM5(GDB_PORT,loop)
        #continue
        #maybe m5out changed ?
        M5OUT_DIR=tools.m5out()
        os.chdir(M5OUT_DIR)
        print("m5out",M5OUT_DIR)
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