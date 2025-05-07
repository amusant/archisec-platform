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


PT_SIZE=1
DATA_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)

def get_data_color(i):
    return DATA_COLOR_LIST[i%len(DATA_COLOR_LIST)]

def offset_data_color(ax,data_color_offset):
    color_ind_axis(ax,data_color_offset)
def color_ind_axis(ax,value=None):
    return _prop_in_axis(ax,"_color_ind",0,value)
def data_vec_draw(ax,xvec,yvec,label
    ,data_color=None,down_sample=1,data_draw_mode="scatter",z=0,
    pt_size=PT_SIZE):
    if data_color is None:
        color_ind=color_ind_axis(ax)
        data_color=get_data_color(color_ind)
        color_ind_axis(ax,color_ind+1)
    if down_sample>1:
            xvec,yvecs=sampling.resample_spline({0:xvec},{0:yvec},delta_avg_factor=down_sample)
            yvec=yvecs[0]
    if(data_draw_mode=="scatter"):
        ax.scatter(xvec,yvec,label=label,color=data_color,s=(pt_size/200)**2,zorder=z)
    else:
        ax.plot(xvec,yvec,data_draw_mode,label=label,zorder=z,color=data_color)
    ax.margins(0)
    _data_min_x=_prop_in_axis(ax,"_data_min_x",np.infty)
    _data_max_x=_prop_in_axis(ax,"_data_max_x",-np.infty)
    _data_min_y=_prop_in_axis(ax,"_data_min_y",np.infty)
    _data_max_y=_prop_in_axis(ax,"_data_max_y",-np.infty)
    max_x=max(max(xvec),_data_max_x)
    min_x=min(min(xvec),_data_min_x)
    max_y=max(max(yvec),_data_max_y)
    min_y=min(min(yvec),_data_min_y)
    _prop_in_axis(ax,"_data_min_x",np.infty,min_x)
    _prop_in_axis(ax,"_data_max_x",-np.infty,max_x)
    _prop_in_axis(ax,"_data_min_y",np.infty,min_y)
    _prop_in_axis(ax,"_data_max_y",-np.infty,max_y)

def data_draw(ax,p_list,_y,y_attr,label,y_label=lambda name,i:name,pt_size=PT_SIZE,
    data_color=None,down_sample=1,data_draw_mode="scatter",z=0,min_t=-np.infty,max_t=np.infty):
    all_r_k=[p for p in p_list if p.t>=min_t and p.t<=max_t]
    y_r_k=np.array([_y(r_k,y_attr) for r_k in  all_r_k ])
    x_r_k=[r_k.x for r_k in  all_r_k]
    if y_r_k.ndim>1:#multidim output
        for i in range(y_r_k.shape[1]):
            yvec=y_r_k[:,i]
            xvec=x_r_k
            data_vec_draw(ax,xvec,yvec,y_label(label,i),data_color,down_sample,data_draw_mode,z)
    else:#scalar_output
        yvec=y_r_k
        xvec=x_r_k
        data_vec_draw(ax,xvec,yvec,y_label(label,0),data_color,down_sample,data_draw_mode,z,pt_size)
        ax.margins(0)
    
    min_x=_prop_in_axis(ax,"_data_min_x",np.infty)
    max_x=_prop_in_axis(ax,"_data_max_x",-np.infty)
    min_y=_prop_in_axis(ax,"_data_min_y",np.infty)
    max_y=_prop_in_axis(ax,"_data_max_y",-np.infty)
    return (min_x,max_x),(min_y,max_y)