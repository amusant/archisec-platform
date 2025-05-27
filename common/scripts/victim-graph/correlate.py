from points import DataPoint,KeyExecutionPoint
import numpy as np
import matplotlib.pyplot as plt
import sampling
import os
import random
import matplotlib
from datarecord import DataRecord

def correlate(datarec:DataRecord):
    global label_cor
    label_cor=sort(datarec.all_p)
    print("computing finished now rendering image")
    draw_lab(label_cor,datarec.path())
    
def to_2d_list(d):
    out=[[d]]
    try:
        if len(d)>0 and d[0]:
            pass
        out=[d]
        for i in range(len(d)):
            if len(d[i])!=len(d[0]):
                out=None
                break
        else:
            return d
    except:
        pass    
    return out

def ressample_sum(min_t,max_t,y_vec_dict):
    x_vec=np.arange(min_t,max_t+1)
    y_vec_dict_out={}
    for k in y_vec_dict.keys():
        y_vec_dict_out[k]=np.zeros(len(x_vec))
        for p in y_vec_dict[k]:
            if x_vec[p.t-min_t]!=p.t:
                raise ValueError(f"invalid index:{(p.t-min_t)}!={p.t}")
            y_vec_dict_out[k][p.t-min_t]+=p.y
    return x_vec,y_vec_dict_out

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
DATA_DRAW_MODE="scatter"
DATA_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)
SPLIT_DATA_POINT=False
DRAW_ONLY_WND_IND=None
def get_data_color(i):
    return DATA_COLOR_LIST[i%len(DATA_COLOR_LIST)]

def control_group(labels,points,horizon):
    lab_id=1
    point_id=0
    out_points=[]
    already_one=False
    l=labels[lab_id]
    l_1=labels[lab_id-1]
    while(point_id<len(points)):
        p=points[point_id]
        #is p betwen the 2 label and there are no point between the 2 label
        if p.t>l_1.t and p.t<l.t:
            #is the point distant from the bound for at least a horizon
            if abs(p.t-l_1.t)>horizon and abs(p.t-l.t)>horizon:
                out_points.append(p)
                l_1=p
        if l.t<p.t:
            lab_id+=1
            if lab_id>=(len(labels)):
                break
            l=labels[lab_id]
            l_1=labels[lab_id-1]
        else:
            point_id+=1
    out_labels=[]
    for p in out_points:
        new_l=p.copy()
        new_l.addr="None"
        out_labels.append(new_l)
    return out_labels
def none_labels_gen(point,count):
    point_t=[p.t for p in point]
    min_t=min(point_t)
    max_t=max(point_t)
    out=[]
    for i in range(int(count)):
        new_l=KeyExecutionPoint("None",random.randint(min_t,max_t))
        out.append(new_l)
    return out
def generate_window(temp_p,average_period,no_control_group,horizon_factor):

    def horizon(name):
        if type(horizon_factor)==dict:
            if name in horizon_factor:
                return average_period*horizon_factor[name]
            print(name,"missing in HORIZON_FACTOR")
            return average_period*horizon_factor["default"]
        return average_period*horizon_factor
    labels=[p for p in temp_p if p.isLabel()]
    points=[p for p in temp_p if p.isData()]
    labels=[l for l in labels if not l.isSpecial() and l.name()!="None"]
    if(not no_control_group):
        control=control_group(labels,points,horizon("None")*1.2)
        labels+=control
    window={}
    bound={}
    print("generating datasets")
    curr_ind=-1
    for i in range(len(labels)):
        curr_ind+=1
        try:
            l=labels[i]
            if l.name() not in window.keys():
                window[l.name()]={}
                bound[l.name()]=[]
            if i>1 and i+1<len(labels):
                bound[l.name()].append([labels[i-1],labels[i+1]])

            print("label:",i,"/",len(labels),"keys:",window.keys(),end='\r')
            for p in points:
                if abs(p.x-l.x)<horizon(l.name()):
                    if p.name() not in window[l.name()].keys():
                        window[l.name()][p.name()]=[]
                    #change pvec
                    if curr_ind>=len(window[l.name()][p.name()]):
                        curr_len=len(window[l.name()][p.name()])
                        window[l.name()][p.name()].extend([[]]*(curr_ind-curr_len+1))
                    curr_wnd=window[l.name()][p.name()][curr_ind]
                    new_p=p.copy()
                    new_p.t-=l.t
                    curr_wnd.append(new_p)
        except KeyboardInterrupt:
            break
    return window,bound
def legend_without_duplicate_labels(ax):
    handles, labels = ax.get_legend_handles_labels()
    unique = [(h, l) for i, (h, l) in enumerate(zip(handles, labels)) if l not in labels[:i]]
    ax.legend(*zip(*unique))
    
def window_draw(all_p,no_control_group=False,path="res/",filename="corr_wnd.jpg"):
    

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


    window,bound=generate_window(temp_p,average_period,no_control_group,HORIZON_FACTOR)
    kep_count=len(window.keys())
    data_labels=list(set(sum([list(window[k].keys()) for k in window.keys()],[])))
    print("\n")
    print("data_name_list:",data_labels)
    split_data=1
    if SPLIT_DATA_POINT:
        split_data=len(data_labels)
    fig1,axes=None,None
    kwargs={}
    args=[]
    if VERTICAL:
        args=[kep_count,split_data]
        kwargs={"layout":'constrained', "sharey":False,"sharex":True}
    else:
        args=[split_data,kep_count]
        kwargs={"layout":'constrained', "sharey":True,"sharex":False}
        
    fig1,axes=plt.subplots(*args,**kwargs)
    if split_data==1:
        axes=np.array([axes])
        if not VERTICAL:
            axes=axes.transpose()
    if kep_count==1:
         axes=np.array([axes])
    #if not VERTICAL:
    #    axes=axes.transpose()
    #axes=to_2d_list(axes)
    
    print(axes)
    #sorting point by address

    i=0
    #finiding max_y and min_y
    max_y=0
    min_y=float('inf')
    for l in window.keys():
        for k in sorted(window[l].keys()):
            x_vecs=[[p.x for p in p_vec] for p_vec in window[l][k]]
            y_vecs=[[p.y for p in p_vec] for p_vec in window[l][k]]
            x_vec=sum([vec for vec in x_vecs],[])
            y_vec=sum([vec for vec in y_vecs],[])
            max_y=max(max(y_vec),max_y)
            min_y=min(min(y_vec),min_y)
    
    for l in window.keys():
        print("label:",l)
        ax_vec=axes[i]#2d_list
        z=0
        min_t=0
        max_t=0
        z_inc=(-1)**(i+int(REVERSE_CURV_ZORDER))
        k_ind=0
        for k in sorted(window[l].keys()):
            ax=ax_vec[k_ind] if len(ax_vec)>1 else ax_vec[0]
            print("keys:",k,k_ind)
            for p_vec in window[l][k]:
                p_vec.sort()
            x_vecs=[[p.x for p in p_vec] for p_vec in window[l][k]]
            y_vecs=[[p.y for p in p_vec] for p_vec in window[l][k]]
            x_vec=sum([vec for vec in x_vecs],[])
            y_vec=sum([vec for vec in y_vecs],[])
            min_t=min(min_t,min(x_vec))
            max_t=max(max_t,max(x_vec))
            label=k
                
            for ind in range(len(x_vecs)):
                if(DRAW_ONLY_WND_IND is not None):
                    if ind!=DRAW_ONLY_WND_IND:
                        continue
                handles,labels=ax.get_legend_handles_labels()
                lab_dict=dict(zip(labels,handles))
                if k in lab_dict:
                    label="_no_legend_"
                x_vec=x_vecs[ind]
                y_vec=y_vecs[ind]
                if(DRAW_ONLY_WND_IND is not None):
                    if ind!=DRAW_ONLY_WND_IND:
                        continue
                    else:
                        print("xvec=",x_vec)
                        print("yvec=",y_vec)
                if DATA_DRAW_MODE=="scatter":
                    ax.scatter(x_vec,y_vec,label=label,color=get_data_color(k_ind),
                        zorder=z,s=(PT_SIZE/200)**2)
                else:
                    ax.plot(x_vec,y_vec,DATA_DRAW_MODE,label=label,color=get_data_color(k_ind),
                        zorder=z)
            z+=z_inc
            k_ind+=1
        #legend_without_duplicate_labels(ax)
        for ax in ax_vec:
            for k in sorted(window[l].keys()):
                for up,down in bound[l]:
                    ax.vlines(up.t,min_y,max_y)
                    ax.vlines(down.t,min_y,max_y)
            ylim=[min_y-(max_y-min_y)*0.05,max_y+(max_y-min_y)*0.05]
            #KEP mark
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
    
def render_window(window,name,size_inch):
    fig_count=len(window.keys())
    
    fig1,axes=plt.subplots(fig_count,1,layout="constrained")
    
    #sorting point by address

    i=0
    for l in window.keys():
        print("label:",l)
        ax=axes[i] if fig_count>1 else axes
        for k in sorted(window[l].keys()):
            print("keys:",k)
            x_vec=[p.x for p in window[l][k]]
            y_vec=[p.y for p in window[l][k]]
            ax.plot(x_vec,y_vec,"o",label=k)
            ax.plot(x_vec,y_vec,"-",label=k)
        #ax.margins(0)
        ax.legend(loc='upper left')
        min_t=min(x_vec)
        max_t=max(x_vec)
        print(min_t,max_t)
        ax.set_xticks(np.linspace(min_t, max_t, size_inch))
        ax.set_title(l)
        i+=1
    fig1.set_size_inches(size_inch, 20, forward=False)
    return fig1
def render_all_windows(all_p,path="res"):      
    average_period=sum([all_p[i].x -all_p[i-1].x for i in range(1,len(all_p))])/(len(all_p)-1)
    p_start=[p for p in all_p if p.isLabel() and p.isSpecial() and p.name()=="start loop"][0]
    p_end=[p for p in all_p if  p.isLabel() and p.isSpecial() and p.name()=="end loop"][0]
    temp_p=[p for p in all_p if p.t>p_start.t and p.t<p_end.t]
    print("average_period:",average_period)
    HORIZON=average_period*5
    labels=[p for p in temp_p if p.isLabel()]
    points=[p for p in temp_p if p.isAddr()]
    labels=[l for l in labels if not l.isSpecial()]
    control=control_group(labels,points,HORIZON)
    labels+=control
    window={}
    size_inch=20
    print("generating datasets")
    for i in range(len(labels)):
        window={}
        l=labels[i]
        if l.name() not in window.keys():
            window[l.name()]={}
        print("label:",i,"/",len(labels),"keys:",window.keys(),end='\r')
        for p in points:
            if abs(p.x-l.x)<HORIZON:
                if p.name() not in window[l.name()].keys():
                    window[l.name()][p.name()]=[]
                new_p=p.copy()
                new_p.t-=l.t
                window[l.name()][p.name()].append(new_p)
        
        fig1=render_window(window,f"{l.name()}@{l.t}",size_inch)
        name=l.name().replace('<','(').replace('>',')')
        filename=path+f"/wnd/{l.t}_{name}.jpg"
        print("saving figure :",filename)
        #fig1.set_tight_layout(True)
        fig1.savefig(filename,dpi=800,bbox_inches='tight',pad_inches=0)

def sort(all_p : list):
    """_summary_

    Args:
        all_p (list[DataPoint]): _description_

    Returns:
        _type_: _description_
    """
    average_period=sum([all_p[i].x -all_p[i-1].x for i in range(1,len(all_p))])/(len(all_p)-1)
    p_start=[p for p in all_p if p.isLabel() and p.isSpecial() and p.name()=="start loop"][0]
    p_end=[p for p in all_p if  p.isLabel() and p.isSpecial() and p.name()=="end loop"][0]
    temp_p=[p for p in all_p if p.t>p_start.t and p.t<p_end.t]
    print("average_period:",average_period)
    HORIZON=average_period*5
    labels=[p for p in temp_p if p.isLabel()]
    points=[p for p in temp_p if p.isData()]
    point_x,point_ys=sampling.sample(points,average_period/10,average_period)
    labels=[l for l in labels if not l.isSpecial()]
    control=none_labels_gen(points,len(labels)/3)
    labels+=control
    label_cor={}
        
    print("generating datasets")
    for l in labels:
        print("keys:",label_cor.keys(),end='\r')
        x_indices=np.where(abs(point_x-l.x)<HORIZON)
        for k in point_ys.keys():
            x_view=point_x[x_indices]
            y_view=point_ys[k][x_indices]
            if not l.name() in label_cor.keys():
                x_view-=int(np.mean(x_view))#centering
                label_cor[l.name()]=[x_view,{}]# x_vec,y_vec
            if not k in label_cor[l.name()][1].keys():
                label_cor[l.name()][1][k]=y_view
            else:
                if len(label_cor[l.name()][1][k])==len(y_view):
                    label_cor[l.name()][1][k]+=y_view
                else:
                    print("illegal size:",len(y_view),len(label_cor[l.name()][1][k]))
                    label_cor[l.name()][1][k][0:len(y_view)]+=y_view
    print("")
    return label_cor

def draw_lab(label_cor,path):
    fig_count=len(label_cor.keys())
    
    fig1,axes=plt.subplots(fig_count,1)
    
    #sorting point by address

    i=0
    size_inch=20
    for l in label_cor.keys():
        print("label:",l)
        ax=axes[i]
        x_vec=label_cor[l][0]
        y_vec_dict=label_cor[l][1]
        for k in y_vec_dict.keys():
            print("keys:",k)
            y_vec=y_vec_dict[k]
            ax.plot(x_vec,y_vec,"-",label=k)
        ax.margins(0)
        ax.legend(loc='upper left')
        min_t=min(x_vec)
        max_t=max(x_vec)
        print(min_t,max_t)
        ax.set_xticks(np.linspace(min_t, max_t, size_inch))
        ax.set_title(l)
        i+=1

    print("saving figure : "+path+"/correl.jpg")
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(os.path.abspath(path+"/correl.jpg").abspath(),dpi=800,bbox_inches='tight',pad_inches=0)
    return

