
import gdb
import sys
import os
import tools


import time
gdb.execute("set pagination off")
def M5OUT_DIR():
    global M5OUT_DIR
    return M5OUT_DIR
def GET_CONNECT_TIME():
    global  CONNECT_TIME
    return CONNECT_TIME

GDB_SYMBOL_DIRS=os.environ["GDB_SYMBOL_DIRS"]
def ADD_SYMBOL_DIR():
    for d in GDB_SYMBOL_DIRS.split():
        print(f"dir {d}")
        gdb.execute(f"dir {d}")
        
def INIT_GDB_GEM5():
    
    global M5OUT_DIR,GDB_PORT,CONNECT_TIME
    GDB_PORT=os.environ["GDB_PORT"]
    print("GDB_PORT:",GDB_PORT)

    #GDB config
    gdb.execute("set remote Z-packet on")
    gdb.execute("set confirm off")
    gdb.execute("set pagination off")
    gdb.execute("set max-value-size unlimited")
    #connect
    gdb.execute(f"target remote localhost:{GDB_PORT}")
    ADD_SYMBOL_DIR()
    
    gdb.execute("")
    M5OUT_DIR=tools.m5out()
    os.chdir(M5OUT_DIR)
    print("m5out",M5OUT_DIR)
    CONNECT_TIME=time.time()