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
from gdb_tools.tools import *
from gdb_tools.gdb_config import INIT_GDB_GEM5
import shutil




        




INIT_GDB_GEM5()
#TelnetHandler.open("system.terminal")
#TelnetHandler.open("system.realview.uart1.device")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/u-boot/spl/u-boot-spl")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/u-boot/tpl/u-boot-tpl")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/optee_os/out/arm/core/tee.elf")
gdb.execute(f"add-symbol-file  ../../../../../plat/optee-rk/u-boot/u-boot -o 0x{(0xf3f8a000-0x200000):x}")#0xf3f6a000
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/trusted-firmware-a/build/rk3399/debug/bl31/bl31.elf")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/u-boot/u-boot")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/linux/vmlinux")
gdb.execute("dir "+os.path.realpath("../../../../../plat/optee-rk/linux"))

gdb.execute("optee_ta ../../bin/a734eed9-d6a1-4244-aa50-7c99719e7b7b.ta")
gdb.execute("b plat_panic_handler")