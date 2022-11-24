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

def do(outfile,gdbfile):
    global datarec
    datarec=DataRecord()
    datarec.sources_files.append(outfile)
    datarec.sources_files.append(gdbfile)
    #datapoint
    with open(outfile,"r") as f:
        for l in f.readlines():
            p=DataPoint.match(l)
            if p:
                datarec.add_datapoint(p)
          
    #All label should work like that
    r_explicit_label= re.compile("(\w[\w\d]+)@(\d+)")
    
    #for the moment we are using this
    r_montmul= re.compile("montmul => (\d+)")
   
    r_PMC= re.compile("PMC:(\d+)")
    r_wbits= re.compile("wbits =>  (\w+)")
    r_ew= re.compile("end window=> nblimbs =>  (\d+)")
    r_sw= re.compile("start window=> nblimbs =>  (\d+)")
    r_special=[
        (re.compile("start mbedtls_mpi_exp_mod :"),"start_fun"),
        (re.compile("end loop"),"end_loop"),
        (re.compile("end exp_mod :"),"end_fun"),
        (re.compile("start loop"),"start_loop")
    ]
    #label points
    
    #waiting point logic (waiting for points that have information on multiple lines)
    w_p=None
    def add_wp(w_p):#check everything before adding a point
        if type(w_p)==type(None):
            return
        if w_p.t==None:
            return
        datarec.add_labelpoint(w_p)
        
    with open(gdbfile,"r") as f:
        for l in f.readlines():
            m=r_montmul.match(l)
            if m:
                p=LabelPoint("montmul",int(m.group(1)))
                datarec.add_labelpoint(p)
            m=r_sw.match(l)
            
            #w_p
            if m:
                add_wp(w_p)
                w_p=LabelPoint("start_window",None)
                w_p.nblimbs=int(m.group(1))
            m=r_ew.match(l)
            if m:
                add_wp(w_p)
                w_p=LabelPoint("end_window",None)
                w_p.nblimbs=int(m.group(1))
            for r in r_special:
                m=r[0].match(l)
                if m:
                    add_wp(w_p)
                    w_p=LabelPoint("special",None)
                    w_p.setSpecial(True)
                    w_p.about=r[1]
            m=r_PMC.match(l)
            if m:
                if w_p!=None:
                    w_p.t=int(m.group(1))
            m=r_wbits.match(l)
            if m:
                if w_p!=None:
                    w_p.wbits=int(m.group(1))
            
        #adding last w_p
        add_wp(w_p)
        