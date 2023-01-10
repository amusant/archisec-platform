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

from datapoint import *
import extract

def draw():
    print("drawing big figure")
    #first figure
    datarec=extract.datarec
    max_t=max(datarec.all_t())
    min_t=min(datarec.all_t())
    max_y=max([r_k.y for r_k in datarec.data_p()])
    fig1,axes=plt.subplots(1,1)
    ax=axes
    offset=0
    for k in datarec.labels_keys(True):
        print("key:",k)
        l=datarec[k]
        ax.plot([p.x for p in l],[max_y*0.9+offset]*len(l),'|',label=k)
        offset-=0.1*max_y
   
    #mm=datarec["montmul"]
    #sw=datarec["start_window"]
    #ew=datarec["end_window"]
    #
    #ax.plot([p.t for p in mm],[310]*len(mm),'|',label='mont mul')
    #ax.plot([p.t for p in ew],[300]*len(ew),'<',label='window_end')
    #ax.plot([p.t for p in sw],[300]*len(sw),'>',label='window_start')
    
    spe=datarec.special_p()
    ax.plot([p.x for p in spe],[max_y*0.9+offset]*len(spe),'o',label='special')
    
    for k in datarec.data_keys():
        print("key:",k)
        ax.scatter([r_k.t for r_k in datarec(k)],[r_k.y for r_k in datarec(k)],label=k,s=(72./200)**2)
        ax.margins(0)
    ax.legend(loc='upper left')
    size_inch=200
    ax.set_xticks(np.linspace(min_t, max_t+1, size_inch))
    #ax.set_ylim(0,600)
    #ax.set_yticks(np.linspace(0, 200, 4))
    print("saving figure :",datarec.path("raw.png"))
    fig1.set_size_inches(size_inch, 8, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(datarec.path("raw.png"),dpi=200,bbox_inches='tight',pad_inches=0,format='png')