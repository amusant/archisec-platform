 
import os
import m5
from random import random
from m5.objects import *
from m5.options import *
import argparse
m5.util.addToPath('../..')
from rockchip.rk33xx.mmc import RK_img
from common import ObjectList
from m5.util.fdthelper import *
import m5.debug
from rockchip.rk33xx.rk3399.soc import soc_conf
from contextlib import redirect_stderr
ObjectList.inspect
def main_args():
    parser = argparse.ArgumentParser(epilog=__doc__) 

    
    #WORKLOAD (FS)
    parser.add_argument("--disk-img", type=str,
                        default="system/semihosting/rockpi4.img",
                        help="rockpi4.img")
    parser.add_argument("--disk-mode", type=str,
                        default="virtual",choices=RK_img._MODE_LIST,
                        help="rockpi4.img")
    parser.add_argument("--readfile", type=str, default="",
                        help = "File to return with the m5 readfile command")
    
    
    #MACHINE CONFIG
    parser.add_argument("--cpu", type=str, choices=list(soc_conf.keys()),
                        default="slow",
                        help="CPU model to use")
    
    parser.add_argument("--add-l1", action="store_true",
                        help="add L1 caches to the machine")
    parser.add_argument("--add-l2", action="store_true",
                        help="add a L2 caches to the machine")
    parser.add_argument("--autolock-cache", action="store_true",
                        help="add a L2 caches to the machine")
    #MEMORY CONFIG
    #parser.add_argument("--mem-type", default="DDR3_1600_8x8",
    #                    choices=ObjectList.mem_list.get_names(),
    #                    help = "type of memory to use")
    parser.add_argument("--mem-channels", type=int, default=1,
                        help = "number of memory channels")
    #parser.add_argument("--mem-ranks", type=int, default=None,
    #                    help = "number of memory ranks per channel")
    #
    parser.add_argument("--ramulator-config", type=str,
                      dest="ramulator_config",
                      help="Specify the Ramulator configuration file")
    
    #start mode
    parser.add_argument("--build-bootpoint", action="store_true",
                      help="boot mode : use a specialized m5out directory to generate a boot point as fast as possible"
    )
    parser.add_argument("--from-bootpoint", action="store_true",
                      help="boot mode : restore the checkpoint from the bootpoint"
    )
    parser.add_argument("--backup-all-m5out", action="store_true",
                      help="backup all the m5out runs in m5out_ll"
    )
    parser.add_argument("--create-m5out", action="store_true",
                      help="create the m5out and its backup in m5out_ll"
    )
    #OffShoot
    parser.add_argument("--offshoot-gdb", type=str,default="",
                      help="launch GDB with the specified script")
    
    
    parser.add_argument("--restore", type=str, default=None)
    parser.add_argument("--dtb-gen", action="store_true",
                        help="Doesn't run simulation, it generates a DTB only")
    
    #semihosting
    parser.add_argument("--semi-enable", action="store_true",
                        help="Enable semihosting support")
    parser.add_argument("--semi-stdin", type=str, default="stdin",
                        help="Standard input for semihosting " \
                        "(default: gem5's stdin)")
    parser.add_argument("--semi-stdout", type=str, default="stdout",
                        help="Standard output for semihosting " \
                        "(default: gem5's stdout)")
    parser.add_argument("--semi-stderr", type=str, default="stderr",
                        help="Standard error for semihosting " \
                        "(default: gem5's stderr)")
    parser.add_argument('--semi-path', type=str,
                        default="",
                        help=('Search path for files to be loaded through '
                              'Arm Semihosting'))
    
    parser.add_argument("--trusted-mem-type", default="DDR3_1600_8x8",
                        choices=ObjectList.mem_list.get_names(),
                        help = "type of memory to use")
    #RowHammer options
    parser.add_argument(
        "--rowhammer-enable",
        default=False,
        action="store_true",
        dest="rowhammer_enable",
        help="Enable rowhammer effect analysis",
    )
    parser.add_argument(
        "--rowhammer-threshold",
        default=50000,
        action="store",
        type=int,
        dest="rowhammer_threshold",
        help="Access count for bit-flip of victim row",
    )
    parser.add_argument(
        "--rowhammer-rand-seed",
        default=random() * (2**31),
        action="store",
        type=int,
        dest="rowhammer_rand_seed",
        help="random seed for memory corruption",
    )
    parser.add_argument(
        "--rowhammer-enable-corruption",
        default=False,
        action="store_true",
        dest="rowhammer_enable_corruption",
        help="Enable host memory clear when RH threshold is met",
    )
    parser.add_argument(
        "--dram-layout",
        default=None,
        action="store",
        type=str,
        dest="dram_layout",
        help="DRAM row placement file for adjacency computation",
    )
    parser.add_argument(
        "--rowhammer-bit-flip-polynomial",
        default="1",
        type=str,
        dest="rowhammer_polynomial",
    )
    parser.add_argument(
        "--rowhammer-mitigation",
        default=None,
        choices=ObjectList.rh_mitigation_list.get_names(),
        dest="rowhammer_mitigation",
    )
    parser.add_argument(
        "--rowhammer-para-probabilty",
        default="0.001",
        type=float,
        dest="rowhammer_para_probability",
    )
    
    parser.add_argument("-P", "--param", action="append", default=[],
        help="Set a SimObject parameter relative to the root node. "
             "An extended Python multi range slicing syntax can be used "
             "for arrays. For example: "
             "'system.cpu[0,1,3:8:2].max_insts_all_threads = 42' "
             "sets max_insts_all_threads for cpus 0, 1, 3, 5 and 7 "
             "Direct parameters of the root object are not accessible, "
             "only parameters of its children.")
    
    parser.add_argument("--fast_mode", action="store_true")
    parser.add_argument("--wait_for_gdb", action="store_true")
    return parser.parse_args()