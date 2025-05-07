

from datarecord import DataRecord,FullPoint,KeyExecutionPoint
import scipy
import scipy.signal
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import sampling
import math
import tools
import sys
from .ax_tools import _prop_in_axis

KEYTEXT_FONT_SIZE = 5
PATCH_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)
def get_path_color(i):
    return PATCH_COLOR_LIST[i%len(PATCH_COLOR_LIST)]

from .ax_tools import _prop_in_axis

def patch_draw_vec(ax,xvec,yvec,wvec,hvec,label=None,z=0,
                   color=None,label_in_plot=True,label_in_legend=True
                   ,txt_in_plot=None):
    l=min(len(xvec),len(yvec),len(wvec),len(hvec))
    leg_label=label
    if not label_in_legend:
        leg_label=None
    if txt_in_plot is None:
        txt_in_plot=label
    if color is None:
        color_ind=_prop_in_axis(ax,"_patch_color_ind",0)
        color=get_path_color(color_ind)
        _prop_in_axis(ax,"_patch_color_ind",0,color_ind+1)
    for i in range(l):
        xy=(xvec[i],yvec[i])
        w=wvec[i]
        h=hvec[i]
        m_rect=matplotlib.patches.Rectangle(xy,
        w,h,color=color,label=leg_label
        ,zorder=z)
        m_label=None
        ax.add_patch(m_rect)
        if label_in_plot:
            txt=txt_in_plot
            ax.text(xy[0]+w/2,xy[1]+3*h/4,txt,
                horizontalalignment='center',
                verticalalignment='center',
                fontsize=KEYTEXT_FONT_SIZE)