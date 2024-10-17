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

def b_cmds(bp,commands=[]):
    cmds='\n'.join(commands)
    execute=f"b {bp}\ncommand\n{cmds}\nend\n"
    gdb.execute(execute)

def add_symbol_file(file,offset=0):
    path=os.path.realpath(file)
    if offset!=0:
        gdb.execute(f"add-symbol-file  {path} -o 0x{offset:x}")
    else:
        gdb.execute(f"add-symbol-file  {path}")
    gdb.execute(f"monitor elf:{offset},{path}")




INIT_GDB_GEM5(True)
#TelnetHandler.open("system.terminal")
#TelnetHandler.open("system.realview.uart1.device")
#add_symbol_file("../../../../../plat/optee-rk/u-boot/spl/u-boot-spl")
#add_symbol_file("../../../../../plat/optee-rk/u-boot/tpl/u-boot-tpl")
add_symbol_file("../../../../../plat/optee-rk/optee_os/out/arm/core/tee.elf")
add_symbol_file("../../../../../plat/optee-rk/u-boot/u-boot",(0xf3f8a000-0x200000))#0xf3f6a000
gdb.execute("b *(dw_hdmi_phy_wait_for_hpd+72)\ncommand\nset $x0=0x200\nc\nend")
add_symbol_file("../../../../../plat/optee-rk/trusted-firmware-a/build/rk3399/debug/bl31/bl31.elf")
add_symbol_file("../../../../../plat/optee-rk/linux/vmlinux")
#add_symbol_file("../../../../../plat/optee-rk/u-boot/u-boot")
gdb.execute("dir "+os.path.realpath("../../../../../plat/optee-rk/linux"))
#gdb.execute("b platform_cpu_warmboot")#0x31d889c
gdb.execute("b m0_start")#0x31d889c
gdb.execute("b plat_panic_handler")
gdb.execute("b wfe_loop")
gdb.execute("b sdhci_setup_host")
#gdb.execute("aw *(int*)0xffff000001938324")
gdb.execute("b do_one_initcall\ncommand\n\nc\nend")
gdb.execute("b do_sys_openat2\ncommand\n\nc\nend")
#b_cmds("random.c:717",["p $w4","c"])#set $w3=0x100-$w1
b_cmds("_credit_init_bits",["p input_pool.init_bits","set input_pool.init_bits=0x100-bits","p input_pool.init_bits","c"])
#******************
#Debuging RAM
#******************
#gdb.execute("b lpddr4_mr_detect")
#gdb.execute("b sdram_detect_row_3_4")
gdb.execute("b sdram_detect_cs1_row")
#*****************
#Debuggin O3 and HPI
#*******************
#gdb.execute("b *0xffff800008d35860")#where it crashes
#gdb.execute("b dummy_timer_register\ncommand\ndebugFlagOn Faults\nc\n")
#gdb.execute("b init_irq_stacks")#before cache bugs

#*******************
#debugging cache detection
#********************
#gdb.execute("b cacheinfo_sysfs_init")
#b_cmds("detect_cache_attributes",[])

# its_cpu_init_lpis
#gdb.execute("b clk_debug_init\ncommand\ndebugFlagOn CacheVerbose,CacheAll,SnoopFilter,CoherentXBar\nend")
#gdb.execute("b ksys_write\ncommand\n\nc\nend")
#gdb.execute("b do_writev\ncommand\n\nc\nend")
#gdb.execute("b do_pwritev\ncommand\n\nc\nend")
#gdb.execute("b uart_close")
#gdb.execute("b serial8250_interrupt")
##gdb.execute("b dw_mci_rk3288_set_ios")
#gdb.execute("b platform_get_irq")
#gdb.execute("b efi_partition")
#gdb.execute("b efi.c:335")
#gdb.execute("b efi.c:430")
#gdb.execute("b efi.c:434")
#gdb.execute("b efi.c:584")
#gdb.execute("b efi.c:596")
#gdb.execute("b dw_mci_set_ios")
#gdb.execute("b mmc_attach_sd")
#gdb.execute("b mmc_attach_mmc")
#gdb.execute("b mmc_send_if_cond_pcie")
#gdb.execute("b mmc_rescan_try_freq")
#gdb.execute("b mmc_decode_scr")
#gdb.execute("b mmc_app_send_scr")
#gdb.execute("b mmc_rescan")
#b sync_exception_aarch64 -> SMC bl31
#(dw_hdmi_phy_wait_for_hpd+72)
#gdb.execute("b *0x201dd0")
#gdb.execute("b arch/arm/lib/relocate_64.S:23")
#gdb.execute("b *0xbf8a124")
#gdb.execute("../../../../plat/optee-rk/u-boot/u-boot")