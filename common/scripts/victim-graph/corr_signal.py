from points import DataPoint,KeyExecutionPoint
import numpy as np
import matplotlib.pyplot as plt
import sampling
import random
from datarecord import DataRecord
import correlate
import raw
LENGTH_INCH=80
HEIGHT_INCH=5
HORIZON_FACTOR=10
REVERSE_CURV_ZORDER=True
PT_SIZE=20
SMALL_FONT_SIZE = 8
MEDIUM_FONT_SIZE = 10
BIGGER_FONT_SIZE = 12
KEP_MARK=True
VERTICAL=False
WSPACE=0
HSPACE=0
TICK_PER_INCH=1
Y_LABEL="cache timing (sum over set)"
def signal_correlate(all_p):

    plt.rc('font', size=SMALL_FONT_SIZE)          # controls default text sizes
    plt.rc('axes', titlesize=BIGGER_FONT_SIZE)     # fontsize of the axes title
    plt.rc('axes', labelsize=MEDIUM_FONT_SIZE)    # fontsize of the x and y labels
    plt.rc('xtick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('ytick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('legend', fontsize=SMALL_FONT_SIZE)    # legend fontsize
    plt.rc('figure', titlesize=BIGGER_FONT_SIZE)  # fontsize of the figure title
    average_period=sum([all_p[i].x -all_p[i-1].x for i in range(1,len(all_p))])/(len(all_p)-1)
    s_p=sorted([p for p in all_p if p.isLabel()])
    p_start=s_p[0]
    p_end=s_p[-1]
    
    start_loop=[p for p in all_p if p.isLabel() and p.isSpecial() and p.name()=="start loop"]
    end_loop=[p for p in all_p if  p.isLabel() and p.isSpecial() and p.name()=="end loop"]
    if len(start_loop)>0:
        p_start=start_loop[0]
    
    if len(end_loop)>0:
        p_end=end_loop[0]
    
    temp_p=[p for p in all_p if p.t>p_start.t and p.t<p_end.t]
    print("average_period:",average_period)
    #_horizon=average_period*HORIZON_FACTOR
    def horizon(name):
        if type(HORIZON_FACTOR)==dict:
            if name in HORIZON_FACTOR:
                return average_period*HORIZON_FACTOR[name]
            print(name,"missing in HORIZON_FACTOR")
            return average_period*HORIZON_FACTOR["default"]
        return average_period*HORIZON_FACTOR


    window,bound=correlate.generate_window(temp_p,average_period,True,HORIZON_FACTOR)
    
    fig_count=len(window.keys())
    print("\n")
    fig1,axes=None,None
    if VERTICAL:
        #Vertical
        fig1,axes=plt.subplots(fig_count,1,layout='constrained', sharey=False,sharex=True)
    else:
        #horizontal
        fig1,axes=plt.subplots(1,fig_count,layout='constrained', sharey=True,sharex=False)
    
    #sorting point by address

    i=0
    #finiding max_y and min_y
    max_y=0
    min_y=float('inf')
    for l in window.keys():
        for k in sorted(window[l].keys()):
            x_vec=[p.x for p in window[l][k]]
            y_vec=[p.y for p in window[l][k]]
            max_y=max(max(y_vec),max_y)
            min_y=min(y_vec)
    
    for l in window.keys():
        print("label:",l)
        ax=axes[i] if fig_count>1 else axes
        z=0
        min_t=0
        max_t=0
        z_inc=(-1)**(i+int(REVERSE_CURV_ZORDER))
        for k in sorted(window[l].keys()):
            print("keys:",k)
            x_vec=[p.x for p in window[l][k]]
            y_vec=[p.y for p in window[l][k]]
            min_t=min(min_t,min(x_vec))
            max_t=max(max_t,max(x_vec))
            ax.scatter(x_vec,y_vec,label=k,zorder=z,s=(PT_SIZE/200)**2)
            z+=z_inc
        for k in sorted(window[l].keys()):
            for up,down in bound[l]:
                ax.vlines(up.t,min_y,max_y)
                ax.vlines(down.t,min_y,max_y)
        ylim=[min_y-(max_y-min_y)*0.05,max_y+(max_y-min_y)*0.05]
        ax.vlines(0,ylim[0],ylim[1],"black")
        if i==0:
            ax.legend(loc='upper left')
        else:
            pass#ax.yaxis.set_visible(False)
        print(l,min_t,max_t,horizon(l))
        tot_tick=round(LENGTH_INCH*TICK_PER_INCH)
        ticks=list(np.linspace(min_t, 0, (tot_tick)//2))
        ticks+=list(np.linspace(0, max_t, (tot_tick)//2))
        print(ticks)
        ax.set_xticks(ticks)
        #if(i>0):
        #    ax.get_yaxis().set_ticks([])
        ax.set_xlim([min_t,max_t])
        ax.set_ylim(ylim)
        #ax.set_xlabel("time relative to KEP")
        #ax.set_ylabel("")
        ax.set_title(l)
        i+=1
    fig1.supylabel(Y_LABEL)
    fig1.supxlabel("time relative to KEP")
    fig1.subplots_adjust(wspace=WSPACE, hspace=HSPACE)
    fig1.patch.set_facecolor('white')
    filepath=path +"/"+filename
    print("saving figure :"+filepath)
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(filepath,dpi=800,bbox_inches='tight',pad_inches=0)
    return