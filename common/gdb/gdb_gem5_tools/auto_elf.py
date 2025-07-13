import os
import sys
import gdb
from common import *
import common.raw_elf as raw_elf
import common.gdb_mem as gdb_mem

#importing ELF path from environement

TEE_ELF=os.environ["TEE_ELF"]
OS_ELF=os.environ["OS_ELF"]
#HOST_ELF=os.environ["HOST_ELF"]
#HOST_SE_ELF=os.environ["HOST_SE_ELF"]
#ATTACK_ELF=os.environ["ATTACK_ELF"]
#ATTACK_TA_ELF=os.environ["ATTACK_TA_ELF"]
#HOST_TA_ELF=os.environ["HOST_TA_ELF"]
GDB_SYMBOL_ELFS=os.environ["GDB_SYMBOL_ELFS"]
GDB_SYMBOL_DIRS=os.environ["GDB_SYMBOL_DIRS"]


def ADD_SYMBOL_DIR():
    for d in GDB_SYMBOL_DIRS.split():
        print(f"dir {d}")
        gdb.execute(f"dir {d}")
def REGISTER_ALL_SYMBOL_ELF():
    elf=raw_elf.RawElfInfo(OS_ELF,_flags=["linux"])
    elf=raw_elf.RawElfInfo(TEE_ELF,_flags=["tee"])
    for f in GDB_SYMBOL_ELFS.split():
        #gdb.execute(f"elfI {f}")
        elf=raw_elf.RawElfInfo(f)
        #gdb_mem.add_symbol_file(f,0)

        


def CHANGE_CURRENT_ELF(elf):
    gdb.execute("symbol-file")
    gdb.execute(f"symbol-file {elf}")