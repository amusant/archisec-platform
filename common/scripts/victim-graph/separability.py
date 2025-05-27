from points import Point,DataPoint,KeyExecutionPoint
import numpy as np
import matplotlib.pyplot as plt
import sampling
import random
from datarecord import DataRecord

    
HORIZON_FACTOR=1.0
LENGTH_INCH=80
HEIGHT_INCH=5
REVERSE_CURV_ZORDER=True
FORCE_T_SYMETRY=False
PT_SIZE=20
SMALL_FONT_SIZE = 8
MEDIUM_FONT_SIZE = 10
BIGGER_FONT_SIZE = 12
VERTICAL_SUBPLOT=True
Y_LABEL="cache timing (sum over set)"
WSPACE=0
HSPACE=0
LEGEND=['upper left']

def produce_windows(all_p:list,double_sided=False):
    """_summary_

    Args:
        all_p (list[Point]): _description_
        double_sided (bool, optional): _description_. Defaults to False.

    Returns:
        _type_: _description_
    """
    windows={}#window of point following a specific label
    #each entry is a tupple with the producing labels and all it following points
    all_p.sort()
    pending_lab=None
    starting_lab=None
    pending_window=[]
    starting_lab_i=0
    pending_lab_i=0
    double_side_wait=True
    label_p=[p for p in all_p if p.isLabel() and not p.isSpecial()]
    i=0
    while i <len(all_p):
        p=all_p[i]

        print(f"{sum([len(w) for w in windows.values()],0)}/{len(label_p)} {i}/{len(all_p)}",end='\r')
        if p.isLabel() and not p.isSpecial():
            if double_sided and not double_side_wait:
                double_side_wait=True
                pending_lab_i=i
                pending_lab=p.copy()
            else:
                if starting_lab!=None:
                    name=pending_lab.name()
                    if name not in windows:
                        windows[name]=[]
                    finish_lab=p.copy()
                    finish_lab.t-=starting_lab.t
                    windows[name].append(([starting_lab,finish_lab],pending_window))
                    delta=(pending_lab.t-starting_lab.t)
                    pending_lab=None
                    starting_lab=None
                    pending_window=[]
                    if double_sided:
                       
                        #centering window
                        for p in windows[name][-1][0]:#labels
                            p.t-=delta
                        for p in windows[name][-1][1]:#data
                            p.t-=delta
                        windows[name][-1][0].append(pending_lab)
                        #rolling back 
                        i=starting_lab_i+1
                        #and preparing the new entry
                        #pending_lab=p.copy()
                        #starting_lab_i=pending_lab_i
                        #starting_lab=p.copy()
                        #double_side_wait=False
                    else:
                        #doing the same label again
                        i-=1
                else:
                    pending_lab=p.copy()
                    starting_lab_i=i
                    pending_lab_i=i
                    starting_lab=p.copy()
                    double_side_wait=False
        if p.isData():
            if starting_lab!=None:
                new_p=p.copy()
                new_p.t-=starting_lab.t
                pending_window.append(new_p)
        i+=1
    #last window pushing
    if pending_lab!=None and not double_sided:
        name=pending_lab.name()
        if name not in windows:
            windows[name]=[]
        finish_lab=p.copy()
        finish_lab.t-=pending_lab.t
        windows[name].append(((pending_lab,finish_lab),pending_window))
    print("")   
    return windows
                
                
    
    
def draw(all_p,path="res/",double_sided=True,filename="sep_wnd.jpg"):
    
    def _legend(i):
        if i<len(LEGEND):
            return LEGEND[i]
        return LEGEND[0]
    plt.rc('font', size=SMALL_FONT_SIZE)          # controls default text sizes
    plt.rc('axes', titlesize=BIGGER_FONT_SIZE)     # fontsize of the axes title
    plt.rc('axes', labelsize=MEDIUM_FONT_SIZE)    # fontsize of the x and y labels
    plt.rc('xtick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('ytick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('legend', fontsize=SMALL_FONT_SIZE)    # legend fontsize
    plt.rc('figure', titlesize=BIGGER_FONT_SIZE)  # fontsize of the figure title
    
    #determinating actual function ROI
    s_p=sorted([p for p in all_p if p.isLabel()])
    p_start=s_p[0]
    p_end=s_p[-1]
    start_loop=[p for p in all_p if p.isLabel() and p.isSpecial() and p.name()=="start loop"]
    end_loop=[p for p in all_p if  p.isLabel() and p.isSpecial() and p.name()=="end loop"]
    if len(start_loop)>0:
        p_start=start_loop[0]
    
    if len(end_loop)>0:
        p_end=end_loop[0]
    
    roi_all_p=[p for p in all_p if p.t>p_start.t and p.t<p_end.t]
    
    
    
    
    print("computing data sets")
    windows=produce_windows(roi_all_p,double_sided)
    
    fig_count=len(windows.keys())
    fig_max_t={k:max([e[0][1].t for e in windows[k]])for k in windows}
    
    summed_windows={}
    for k in windows:
        if k not in summed_windows:
            summed_windows[k]={}
        for e in windows[k]:
            extended_plist=[e[0][0]]+e[1]+[e[0][1]]
            for p in extended_plist:
                if p.name() not in summed_windows[k]:
                    summed_windows[k][p.name()]=[]
                summed_windows[k][p.name()].append(p)
                

            
                
    
    fig1,axes=None,None
    print("Finished")
    if VERTICAL_SUBPLOT:
        fig1,axes=plt.subplots(fig_count,1,layout='constrained', sharey=False,sharex=False)
    else:
        fig1,axes=plt.subplots(1,fig_count,layout='constrained', sharey=True,sharex=False)
    
    #sorting point by address

    i=0
    global_ymax=0
    global_ymin=float('inf')
    for l in summed_windows.keys():
        print("label:",l)
        ax=axes[i] if fig_count>1 else axes
        max_y=0
        min_y=float('inf')
        z=0
        min_t=0
        max_t=0
        z_inc=(-1)**(i+int(REVERSE_CURV_ZORDER))
        #key are timing names and entries are point list with this name
        for k in sorted(summed_windows[l].keys()):
            print("keys:",k)
            if summed_windows[l][k][0].isData():
                x_vec=[p.x for p in summed_windows[l][k]]
                y_vec=[p.y for p in summed_windows[l][k]]
                min_t=min(min_t,min(x_vec))
                max_t=max(max_t,max(x_vec))
                max_y=max(max(y_vec),max_y)
                min_y=min(min(y_vec),min_y)
                ax.scatter(x_vec,y_vec,label=k,zorder=z,s=(PT_SIZE/200)**2)
                z+=z_inc
        for k in sorted(summed_windows[l].keys()):
            if summed_windows[l][k][0].isLabel():
                for p in summed_windows[l][k]:
                    ax.vlines(p.t,min_y,min_y,lw=1.0)
        ylim=[min_y-(max_y-min_y)*0.05,max_y+(max_y-min_y)*0.05]
        global_ymax=max(global_ymax,max_y)
        global_ymin=min(global_ymin,min_y)
        
        if(_legend(i) is not None):
            ax.legend(loc=_legend(i))
        print("y_lim:",ylim)
        print("t_lim:",min_t,max_t)
        if FORCE_T_SYMETRY and min_t<0:
            min_t=-max_t if (-max_t>min_t) else min_t
            max_t=-min_t if (-min_t<max_t) else max_t
            print("t_lim_sym:",min_t,max_t)
        delta_t=max_t-min_t
        mid_t=(max_t+min_t)/2
        min_t,max_t=mid_t-HORIZON_FACTOR*(delta_t/2),mid_t+HORIZON_FACTOR*(delta_t/2)
        ax.set_xticks(np.linspace(min_t, max_t, LENGTH_INCH//2))
        ax.set_xlim([min_t,max_t])
        ax.set_ylim(ylim)
        if VERTICAL_SUBPLOT:
            if(HSPACE)>0:
                #ax.set_xlabel("time relative to KEP")
                pass
        else:
            if(WSPACE)>0 and i==0:
                ax.set_ylabel(Y_LABEL)
        ax.set_title(l)
        i+=1
    i=0
    for l in summed_windows.keys():
        print("label:",l)
        ax=axes[i] if fig_count>1 else axes
        d=global_ymax-global_ymin
        ylim=[global_ymin-(d)*0.05,global_ymax+(d)*0.05]
        ax.vlines(0,ylim[0],ylim[1],"black")
        i+=1
        
    fig1.subplots_adjust(wspace=WSPACE, hspace=HSPACE)
    if VERTICAL_SUBPLOT:
        fig1.supylabel(Y_LABEL)
    else:
        fig1.supxlabel("time relative to KEP")

    print("saving figure :"+path +"/"+filename)
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(path+filename,dpi=800,bbox_inches='tight',pad_inches=0)
    return
    