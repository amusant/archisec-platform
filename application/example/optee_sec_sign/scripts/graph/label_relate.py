

import extract
from datapoint import DataPoint,LabelPoint
import numpy as np
import matplotlib.pyplot as plt
import sampling
import random

SIZE_INCH=30
def draw(all_p,path):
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
    labels=[p for p in temp_p if p.isLabel()]
    points=[p for p in temp_p if p.isAddr()]
    labels=[l for l in labels if not l.isSpecial()]
    
    sort_labels={}
    for l in labels:
        if not l.name() in sort_labels.keys():
            sort_labels[l.name()]=[]
        sort_labels[l.name()].append(l)
        
    
    timing_relate={}#[l.name()][p.name()](x,y)
    for k in sort_labels.keys():
        for p in points:
            lab_list=sort_labels[k]
            D=[l.x-p.x for l in lab_list]
            D_plus=[d for d in D if d>0]
            D_minus=[-d for d in D if d<0]
            if not p.name() in timing_relate.keys():
                timing_relate[p.name()]={}
            if not k in timing_relate[p.name()].keys():
                timing_relate[p.name()][k]=[]
            if len(D_plus)>0:
                timing_relate[p.name()][k].append((min(D_plus),p.y))
            if len(D_minus)>0:
                timing_relate[p.name()][k].append((-min(D_minus),p.y))
    
    fig_count=len(timing_relate.keys())
    fig1,axes=plt.subplots(fig_count,1)
    i=0
    for l in timing_relate.keys():
        print("label:",l)
        ax=axes[i] if fig_count>1 else axes
        max_y=0
        min_y=float('inf')
        z=0
        z_inc=1
        for k in sorted(timing_relate[l].keys()):
            print("keys:",k)
            x_vec=[p[0] for p in timing_relate[l][k]]
            y_vec=[p[1] for p in timing_relate[l][k]]
            max_y=max(max(y_vec),max_y)
            min_y=min(y_vec)
            ax.plot(x_vec,y_vec,".",label=k,zorder=z)
            z+=z_inc
        
        ax.legend(loc='upper left')
        min_t=min(x_vec)
        max_t=max(x_vec)
        print(min_t,max_t)
        ax.set_xticks(np.linspace(min_t, max_t, SIZE_INCH))
        ax.set_xlim([min_t,max_t])
        ax.set_ylim([min_y-(max_y-min_y)*0.05,max_y+(max_y-min_y)*0.05])
        ax.set_title(l)
        i+=1
    fig_file=path +"/relate_label.jpg"
    print("saving figure :",fig_file)
    fig1.set_size_inches(SIZE_INCH, 20, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(fig_file,dpi=800,bbox_inches='tight',pad_inches=0)
    return