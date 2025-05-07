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
import sampling
from points import *
from datarecord import DataRecord
from .ax_tools import _prop_in_axis


KEP_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)
KEP_TICK_SYM="|"
KEP_VLINE_SIZE=10

def label_plot_offset(ax,max_y):
    __label_offset_default=_prop_in_axis(ax,"_kep_offset_default",0.95)
    v=max_y*__label_offset_default
    __label_offset_default-=0.01
    _prop_in_axis(ax,"_kep_offset_default",0.95,__label_offset_default)
    return v
def get_kep_color(i):
    return KEP_COLOR_LIST[i%len(KEP_COLOR_LIST)]


#kep_mode list= ["tick","vlines","o"]
def kep_vec_draw(ax,vecx,vecy,min_y,max_y,
                 z=0,label=None,
                 kep_color=None,kep_mode="vlines",kep_legend_mode="in_legend",
                 v_line_size=KEP_VLINE_SIZE,):
    if kep_color is None:
        color_ind=_prop_in_axis(ax,"_kep_color_ind",0)
        kep_color=get_kep_color(color_ind)
        _prop_in_axis(ax,"_kep_color_ind",0,color_ind+1)
    #testing vecy
    try:
        if len(vecy)!=len(vecx):
            if len(vecy)!=len(vecx):
                out_vecy=[]
                for i in range(len(vecx)):
                    out_vecy.append(vecy[i%len(vecy)])
                vecy=out_vecy
    except:
        vecy=[vecy]*len(vecx)
    kwargs={}
    if kep_legend_mode=="in_legend":
        kwargs["label"]=label
    if kep_mode=="tick":
        ax.plot(vecx,vecy,KEP_TICK_SYM,color=kep_color, zorder=z,**kwargs)
    elif kep_mode=="vlines":
        print("LW=",v_line_size)
        ax.vlines(vecx,min_y,max_y,color=kep_color,lw=v_line_size,zorder=z,**kwargs)
    else:
        ax.plot(vecx,vecy,kep_mode,color=kep_color, zorder=z,**kwargs)
    if kep_legend_mode=="in_plot":
        for i in range(len(vecx)):
            ax.annotate(label, (vecx[i], vecy[i]))
    min_x=_prop_in_axis(ax,"_min_kep_x",np.infty)
    max_x=_prop_in_axis(ax,"_max_kep_x",-np.infty)
    min_x=min(min(vecx),min_x)    
    max_x=max(max(vecx),max_x)
    _prop_in_axis(ax,"_min_kep_x",np.infty,min_x)
    _prop_in_axis(ax,"_max_kep_x",-np.infty,max_x)

def kep_draw(ax,p_list,min_y,max_y,label=None,
             kep_mode="vlines",kep_legend_mode="in_legend",
             z=0,min_t=-np.infty, max_t=np.infty,vline_size=KEP_VLINE_SIZE):
    l=[p for p in p_list if p.t>=min_t and p.t<=max_t] 
    vecx=[p.x for p in l]
    vecy=[]
    if kep_mode!="vlines":
        vecy=[label_plot_offset(ax,max_y)]*len(l)
    else:
        vecy=[max_y]*len(l)  
    kep_vec_draw(ax,vecx,vecy,min_y,max_y,z=z,label=label,
                 kep_legend_mode=kep_legend_mode,kep_mode=kep_mode,v_line_size=vline_size)
    
    min_x=_prop_in_axis(ax,"_min_kep_x",np.infty)
    max_x=_prop_in_axis(ax,"_max_kep_x",-np.infty)
    return (min_x,max_x)