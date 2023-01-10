import numpy as np
import math
import re
import scipy
import scipy.fft
import matplotlib.pyplot as plt
import matplotlib
from matplotlib import cm
from matplotlib.colors import ListedColormap, LinearSegmentedColormap
import matplotlib.ticker as ticker
import multiprocessing as mp
import os


from datapoint import *
from datarecord import *
OUTPUT_FILE="res/output41.log"
GDB_FILE="res/gdb41.log"

def select_files(n):
    global OUTPUT_FILE,GDB_FILE
    output_file="res/output"+str(n)+".log"
    gdb_file="res/gdb"+str(n)+".log"
    if(os.path.exists(output_file) and os.path.exists(gdb_file)):
        OUTPUT_FILE=output_file
        GDB_FILE=gdb_file
def do_n(n):
    select_files(str(n))
    global OUTPUT_FILE,GDB_FILE
    do(OUTPUT_FILE,GDB_FILE)
def extract():
    global OUTPUT_FILE,GDB_FILE
    do(OUTPUT_FILE,GDB_FILE)

def do_from(folder):
    outfile=folder+"/output.log"
    gdbfile=folder+"/attack_gdb.log"
    return do(outfile,gdbfile,folder)

def do(outfile,gdbfile,res_folder):
    global datarec
    datarec=DataRecord(res_folder)
    datarec.sources_files.append(outfile)
    datarec.sources_files.append(gdbfile)
    #datapoint
    with open(outfile,"r") as f:
        for l in f.readlines():
            p=DataPoint.match(l)
            if p:
                datarec.add_datapoint(p)
    #label points
    
    #waiting point logic (waiting for points that have information on multiple lines)
    wp=None
    def add_wp(w_p):#check everything before adding a point
        if type(w_p)==type(None):
            return
        if w_p.t==None:
            return
        datarec.add_labelpoint(w_p)
        
    with open(gdbfile,"r") as f:
        for l in f.readlines():
            tmp_wp=LabelPoint.match(l)
            if tmp_wp!=None:
                add_wp(wp)
                wp=tmp_wp
                
            if wp!=None:
                wp.matchInfo(l)  
            
        #adding last w_p
        add_wp(wp)
        
    return datarec