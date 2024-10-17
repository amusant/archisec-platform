
import gdb
import sys
import os
import tools


import time
import auto_elf
gdb.execute("set pagination off")
def M5OUT_DIR():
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
def INIT_GDB_GEM5(NO_SYMBOL=False):
    
    global M5OUT_DIR,GDB_PORT,CONNECT_TIME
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
    #connect
    CONNECT_GEM5(GDB_PORT,loop)
    if not NO_SYMBOL:
        auto_elf.ADD_SYMBOL_DIR()
        auto_elf.REGISTER_ALL_SYMBOL_ELF()
    
    #gdb.execute("")
    if gdb.selected_inferior().connection_num!=None:
        M5OUT_DIR=tools.m5out()
        os.chdir(M5OUT_DIR)
        print("m5out",M5OUT_DIR)
        CONNECT_TIME=time.time()