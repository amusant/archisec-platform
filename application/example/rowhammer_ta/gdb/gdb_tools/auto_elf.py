import os
import sys


#importing ELF path from environement

TEE_BIN=os.environ["TEE_ELF"]
OS_BIN=os.environ["OS_ELF"]
HOST_ELF=os.environ["HOST_ELF"]
ATTACK_ELF=os.environ["ATTACK_ELF"]
ATTACK_TA_ELF=os.environ["ATTACK_TA_ELF"]
HOST_TA_ELF=os.environ["HOST_TA_ELF"]
GDB_SYMBOL_ELFS=os.environ["GDB_SYMBOL_ELFS"]
