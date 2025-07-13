#This file have to be imported inside gdb 
import os
import sys
import gdb
import re
from gdb_tools.my_commands import *
import random
import datetime
from gdb_tools.auto_elf import *
from common.binary_inv import *
from common.TA_bp import TABreakpoint,TAElfInfo
from common.linux_bp import LinuxElfInfo,LinuxBreakpoint
from common.elf_handler import RawElfInfo
from gdb_tools.tools import *
from gdb_tools.gdb_config import INIT_GDB_GEM5
import shutil




        

def b_cmds(bp,commands=[]):
    cmds='\n'.join(commands)
    execute=f"b {bp}\ncommand\n{cmds}\nend\n"
    gdb.execute(execute)



INIT_GDB_GEM5()
#TelnetHandler.open("system.terminal")
#TelnetHandler.open("system.realview.uart1.device")

#gdb.execute("linux ../../bin/attack attack")

#gdb.execute("symbol-file ../../bin/attack")
gdb.execute("b *0xfffffbfffdbf9c80 thread 5")
gdb.execute("b *0xfffffbfffdbf9c80 thread 6")
gdb.execute("symbol-file")
attack_ei=RawElfInfo("../../bin/attack",0xaaaac03b9000)
attack_ei.activate()

#gdb.execute("b sync_victim")
gdb.execute("b PpPrime_probe")
#gdb.execute("b victim_op")
#gdb.execute("b victim_op_l2_forced")
#b_cmds("victim_thread",["b 132","c"])
gdb.execute("anotateMMU 0:0:on")
gdb.execute("anotateMMU 0:1:on")
gdb.execute("anotateMMU 0:2:on")
gdb.execute("anotateMMU 0:3:on")
gdb.execute("anotateMMU 1:0:on")
gdb.execute("anotateMMU 1:1:on")