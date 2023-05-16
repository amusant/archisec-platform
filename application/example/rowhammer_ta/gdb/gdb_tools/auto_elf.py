import os
import sys
import gdb

#importing ELF path from environement

TEE_ELF=os.environ["TEE_ELF"]
OS_ELF=os.environ["OS_ELF"]
HOST_ELF=os.environ["HOST_ELF"]
ATTACK_ELF=os.environ["ATTACK_ELF"]
ATTACK_TA_ELF=os.environ["ATTACK_TA_ELF"]
HOST_TA_ELF=os.environ["HOST_TA_ELF"]
GDB_SYMBOL_ELFS=os.environ["GDB_SYMBOL_ELFS"]
GDB_SYMBOL_DIRS=os.environ["GDB_SYMBOL_DIRS"]


def ADD_SYMBOL_DIR():
    for d in GDB_SYMBOL_DIRS.split():
        print(f"dir {d}")
        gdb.execute(f"dir {d}")
def REGISTER_ALL_SYMBOL_ELF():
    for f in GDB_SYMBOL_ELFS.split():
        print(f"add-symbol-file {f}")
        gdb.execute(f"add-symbol-file {f}")


def CHANGE_CURRENT_ELF(elf):
    gdb.execute("symbol-file")
    gdb.execute(f"symbol-file {elf}")