 
import os
import m5
from random import random
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import argparse
import sys
m5.util.addToPath('../..')

from common import SysPaths
from common import MemConfig
from common import ObjectList
from common.cores.arm import HPI
from m5.util.fdthelper import *
import m5.debug
import workloads
from common.Caches import *
from common import ObjectList
from optee_misc import *
from optee_cluster import *
from optee_system import *
from contextlib import redirect_stderr

def main_args():
    parser = argparse.ArgumentParser(epilog=__doc__) 


    #WORKLOAD (FS)
    parser.add_argument("--disk-image", type=str,
                        default=None,
                        help="Disk to instantiate")
    parser.add_argument("--secondary-disk", type=str,
                        default=None,
                        help="secondary Disk to instantiate")
                        
    parser.add_argument("--readfile", type=str, default="",
                        help = "File to return with the m5 readfile command")
    
    #WORKLOAD (SE)
    #parser.add_argument("--se-binary", type=str, action="append",default=[],
    #                    help = "binary to run in se")
    #parser.add_argument("--se-args", type=str,action="append",default=[],
    #                    help = "argument associated with that binary")
    #parser.add_argument("--se-ld-root", type=str,default="",
    #                    help = "LD_ROOT for SE mode")
    
    #MACHINE CONFIG
    parser.add_argument("--cpu", type=str, choices=list(cpu_types.keys()),
                        default="atomic",
                        help="CPU model to use")
    parser.add_argument("--cpu-freq", type=str, default="4GHz")
    parser.add_argument("--num-cores", type=int, default=1,
                        help="Number of CPU cores")
    parser.add_argument("--add-l1", action="store_true",
                        help="add L1 caches to the machine")
    parser.add_argument("--add-l2", action="store_true",
                        help="add a L2 caches to the machine")
    #MEMORY CONFIG
    parser.add_argument("--mem-type", default="DDR3_1600_8x8",
                        choices=ObjectList.mem_list.get_names(),
                        help = "type of memory to use")
    parser.add_argument("--mem-channels", type=int, default=1,
                        help = "number of memory channels")
    parser.add_argument("--mem-ranks", type=int, default=None,
                        help = "number of memory ranks per channel")
    parser.add_argument("--mem-size", action="store", type=str,
                        default="2GB",
                        help="Specify the physical memory size")
    parser.add_argument("--ramulator-config", type=str,
                      dest="ramulator_config",
                      help="Specify the Ramulator configuration file")
    
    #start mode
    parser.add_argument("--build-bootpoint", action="store_true",
                      help="boot mode : use a specialized m5out directory to generate a boot point as fast as possible"
    )
    parser.add_argument("--from-bootpoint", action="store_true",
                      help="boot mode : restore the checkpooint from the bootpoint"
    )
    parser.add_argument("--restore", type=str, default=None)
    parser.add_argument("--dtb-gen", action="store_true",
                        help="Doesn't run simulation, it generates a DTB only")
    parser.add_argument("--mode", default="fs",type=str,
                        choices=["fs","se"],
                        help="Fullsystem [fs] or system call emulation [se]")
    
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
    #Trusted Memory option
    parser.add_argument("--rowhammer-trusted-corruption", default=False,
        action="store_true",dest="rowhammer_trusted_corruption",
        help="Enable corruption on trusted memory",
    )
    parser.add_argument("--trusted-ramulator-config", type=str,
                      dest="trusted_ramulator_config",
                      help="Specify the Ramulator configuration file")
    
    parser.add_argument("--trusted-mem-type", default="SimpleMemory",
                        choices=["SimpleMemory","Ramulator"],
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