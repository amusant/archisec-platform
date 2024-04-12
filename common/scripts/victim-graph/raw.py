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

from points import *
from datarecord import DataRecord


LENGTH_INCH=200
HEIGHT_INCH=4
ROI_FOCUS=False
ROI_FOCUS_FACTOR=0.01
NO_SPECIAL=False
PT_SIZE=1
SMALL_FONT_SIZE = 8
MEDIUM_FONT_SIZE = 10
BIGGER_FONT_SIZE = 12
KEP_TICK=False
KEP_SYM="|"
KEP_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)

REVERSE_CURV_ZORDER=True

def draw(datarec:DataRecord,filename="raw.png",min_t=None,max_t=None,y="y",y_label=lambda name,i:name):
    plt.rc('font', size=SMALL_FONT_SIZE)          # controls default text sizes
    plt.rc('axes', titlesize=BIGGER_FONT_SIZE)     # fontsize of the axes title
    plt.rc('axes', labelsize=MEDIUM_FONT_SIZE)    # fontsize of the x and y labels
    plt.rc('xtick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('ytick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('legend', fontsize=SMALL_FONT_SIZE)    # legend fontsize
    plt.rc('figure', titlesize=BIGGER_FONT_SIZE)  # fontsize of the figure title
    print("drawing big figure")
    list_y=[y]
    if type(y)==list:
        list_y=y
    def _y(p,y):
        try:
            prop=y
            if type(y)==dict:
                prop=y[p.name()]
            a=getattr(p,prop)
            if type(a) in  [tuple, list]:
                return a
            c=a>0#checking it comparability
            return a
        except:
            return 0
    #first figure
    if min_t == None:
        min_t=min(datarec.all_t())
    if max_t == None:
        max_t=max(datarec.all_t())
        
    fig1,axes=plt.subplots(len(list_y),1)
    for j in range(len(list_y)):

        y_r_k=[_y(r_k,list_y[j]) for r_k in datarec.data_p() if r_k.t>=min_t and r_k.t<=max_t]
        max_y=np.max(y_r_k)
        min_y=np.min(y_r_k)
        max_y,min_y= max_y+(max_y-min_y)*0.05,min_y-(max_y-min_y)*0.05
        ax=axes
        if len(list_y)>1:
            ax=axes[j]
        offset=0
        i=0
        for k in datarec.labels_keys(True):
            print("key:",k)
            lab="KEP:"+k
            l=datarec[k]
            if KEP_TICK:
                ax.plot([p.x for p in l],[max_y*0.95+offset]*len(l),KEP_SYM,color=KEP_COLOR_LIST[i],label=lab)
            else:
                ax.vlines([p.x for p in l],min_y,max_y,label=lab,color=KEP_COLOR_LIST[i])
            offset-=0.05*max_y
            i+=1
        ROI_start=min_t
        ROI_end=max_t
        if len(datarec.label_p(False))>0:
            ROI_start=min([p.t for p in datarec.label_p(False)])
            ROI_end=max([p.t for p in datarec.label_p(False)])
        #mm=datarec["montmul"]
        #sw=datarec["start_window"]
        #ew=datarec["end_window"]
        #
        #ax.plot([p.t for p in mm],[310]*len(mm),'|',label='mont mul')
        #ax.plot([p.t for p in ew],[300]*len(ew),'<',label='window_end')
        #ax.plot([p.t for p in sw],[300]*len(sw),'>',label='window_start')
        if not NO_SPECIAL:
            spe=datarec.special_p()
            print("special:",len(spe))
            ax.plot([p.x for p in spe],[max_y*0.9+offset]*len(spe),'o',label='special')
        ax.set_ylabel("cache timing (average over set)")
        ax.set_xlabel("time (measured by PMCCNTR)")
        z_inc=(-1)**(int(REVERSE_CURV_ZORDER))
        z=0
        for k in datarec.data_keys():
            print("key:",k)
            y_r_k=np.array([_y(r_k,list_y[j]) for r_k in datarec(k)])
            x_r_k=[r_k.t for r_k in datarec(k)]
            if y_r_k.ndim>1:
                for i in range(y_r_k.shape[1]):
                    ax.scatter(x_r_k,y_r_k[:,i],label=y_label(k,i),s=(PT_SIZE/200)**2,zorder=z)
                    z+=z_inc
                    ax.margins(0)
            else:
                ax.scatter(x_r_k,y_r_k,label=y_label(k,0),s=(PT_SIZE/200)**2,zorder=z)
                z+=z_inc
                ax.margins(0)
        ax.legend(loc='upper left')
        if(ROI_FOCUS):
            x_start=ROI_start-(ROI_end-ROI_start)*ROI_FOCUS_FACTOR
            x_end=ROI_end+(ROI_end-ROI_start)*ROI_FOCUS_FACTOR
            ax.set_xlim([x_start, x_end])
            ax.set_ylim([min_y, max_y])
            ax.set_xticks(np.linspace(x_start, x_end, LENGTH_INCH))
        else:
            ax.set_xlim([min_t, max_t])
            ax.set_ylim([min_y, max_y])
            ax.set_xticks(np.linspace(min_t, max_t+1, LENGTH_INCH))
        #ax.set_ylim(0,600)
        #ax.set_yticks(np.linspace(0, 200, 4))
    print("saving figure :",datarec.path(filename))
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(datarec.path(filename),dpi=200,bbox_inches='tight',pad_inches=0)