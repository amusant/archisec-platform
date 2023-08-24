#This file have to be imported inside gdb 
import os
import sys
import gdb
import re
from my_commands import *
import random
import datetime
from auto_elf import *
from binary_inv import *
from TA_bp import TABreakpoint
from tools import *
from gdb_config import INIT_GDB_GEM5
import shutil




        




INIT_GDB_GEM5()
#TelnetHandler.open("system.terminal")
#TelnetHandler.open("system.realview.uart1.device")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/u-boot/spl/u-boot-spl")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/u-boot/tpl/u-boot-tpl")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/optee_os/out/arm/core/tee.elf")
gdb.execute(f"add-symbol-file  ../../../../../plat/optee-rk/u-boot/u-boot -o 0x{(0xf3f8a000-0x200000):x}")#0xf3f6a000
gdb.execute("b *(dw_hdmi_phy_wait_for_hpd+72)\ncommand\nset $x0=0x200\nc\nend")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/trusted-firmware-a/build/rk3399/debug/bl31/bl31.elf")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/u-boot/u-boot")
gdb.execute("add-symbol-file  ../../../../../plat/optee-rk/linux/vmlinux")
gdb.execute("dir "+os.path.realpath("../../../../../plat/optee-rk/linux"))
#gdb.execute("b platform_cpu_warmboot")#0x31d889c
gdb.execute("b m0_start")#0x31d889c
gdb.execute("b plat_panic_handler")
gdb.execute("b sdhci_setup_host")
gdb.execute("aw *(int*)0xffff000001938324")
#b sync_exception_aarch64 -> SMC bl31
#(dw_hdmi_phy_wait_for_hpd+72)
#gdb.execute("b *0x201dd0")
#gdb.execute("b arch/arm/lib/relocate_64.S:23")
#gdb.execute("b *0xbf8a124")
#gdb.execute("../../../../plat/optee-rk/u-boot/u-boot")