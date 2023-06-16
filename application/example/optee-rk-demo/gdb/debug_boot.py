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

TelnetHandler.open("system.terminal")
TelnetHandler.open("system.realview.uart1.device")