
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
import os
from datarecord import DataRecord
LENGTH_INCH=200
HEIGHT_INCH=4
THRE_HLINE_SIZE=1.0
THRE_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)
def _prop_in_axis(ax,prop:str,default_value,value=None):
    if not hasattr(ax,prop):
        setattr(ax,prop,default_value)
    if value is not None:
        setattr(ax,prop,value)
    return getattr(ax,prop)

def get_thre_color(ind):
    return THRE_COLOR_LIST[ind%len(THRE_COLOR_LIST)]

def ax_ticks_and_lims(ax,min_x=None,max_x=None,min_y=None,max_y=None,length_inch=100,tick_factor=1.0,
                      ROI_start=None,ROI_end=None,ROI_focus_factor=0.0):
    if min_x is not None and max_x is not None:
        if(ROI_start is not None and ROI_end is not None):
            x_start=ROI_start-(ROI_end-ROI_start)*ROI_focus_factor
            x_end=ROI_end+(ROI_end-ROI_start)*ROI_focus_factor
            ax.set_xlim([x_start, x_end])
            _prop_in_axis(ax,"_tl_xlims",(0,0),[x_start, x_end])

            ax.set_xticks(np.linspace(x_start, x_end, round(length_inch*tick_factor)))
            print("x_lim(ROI):",[x_start, x_end])
        else:
            ax.set_xlim([min_x, max_x])
            _prop_in_axis(ax,"_tl_xlims",(0,0),[min_x, max_x])

            ax.set_xticks(np.linspace(min_x, max_x+1, round(length_inch*tick_factor)))
            print("x_lim:",[min_x, max_x])
    if min_y is not None and max_y is not None:
        ax.set_ylim([min_y, max_y])
        _prop_in_axis(ax,"_tl_ylims",(0,0),[min_y, max_y])
def draw_threshold(ax,y,z=0,thre_color=None,**kwargs):
    if thre_color is None:
        ind=_prop_in_axis(ax,"_thre_color_ind",0)
        thre_color=get_thre_color(ind)
        _prop_in_axis(ax,"_thre_color_ind",0,ind+1)
    min_x,max_x=ax_get_xlims(ax)
    ax.hlines([y],min_x,max_x,color=thre_color,lw=THRE_HLINE_SIZE,zorder=z,**kwargs)
    
def ax_get_ylims(ax):
    return _prop_in_axis(ax,"_tl_ylims",(0,0))
def ax_get_xlims(ax):
    return _prop_in_axis(ax,"_tl_xlims",(0,0))
    
def savefig(fig,filepath,lw=(LENGTH_INCH,HEIGHT_INCH),dpi=200):
    #fig1.subplots_adjust(wspace=WSPACE, hspace=HSPACE)
    print("saving figure :",filepath,"\n (",os.path.abspath(filepath),")")
    fig.patch.set_facecolor("white")
    fig.set_size_inches(lw[0], lw[1], forward=False)
    #fig1.set_tight_layout(True)
    fig.savefig(filepath,dpi=dpi,bbox_inches='tight',pad_inches=0)