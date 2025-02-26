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


LENGTH_INCH=200
HEIGHT_INCH=4
ROI_FOCUS=False
ROI_FOCUS_FACTOR=0.01
NO_SPECIAL=False
PT_SIZE=1
SMALL_FONT_SIZE = 8
MEDIUM_FONT_SIZE = 10
BIGGER_FONT_SIZE = 12
XLABEL_FONTSIZE=10
YLABEL_FONTSIZE=10
KEP_TICK=False
KEP_SYM="|"
KEP_TICK_SIZE=1.0
NO_LEGEND=False
KEP_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)
DATA_COLOR_LIST=list(matplotlib.colormaps["tab10"].colors)
DATA_DRAW_MODE="scatter"
SUB_AXIS_LABEL=True
Y_LABEL="cache timing (sum over set)"
X_LABEL="time (measured by PMCCNTR)"
REVERSE_CURV_ZORDER=True
TICK_FACTOR=1
WSPACE=0
HSPACE=0
DATA_COLOR_OFFSET=0
LEGEND_FOR_KEP="in_legend"#"in_plot","none"

SPLIT_DATA_POINT=False
def _y_dflt(p,y):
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
def point_list_to_dict(point_list):
    point_dict={}
    for p in point_list:
        if not p.name() in point_dict:
            point_dict[p.name()]=[]
        point_dict[p.name()].append(p)
    return point_dict

def get_kep_color(i):
    return KEP_COLOR_LIST[i%len(KEP_COLOR_LIST)]
def get_data_color(i):
    return DATA_COLOR_LIST[i%len(DATA_COLOR_LIST)]

def axis_draw(ax,data_p,label_p,special_p,min_t=None,max_t=None,max_y=None,min_y=None,
              ROI_start=None,ROI_end=None,ROI_focus_factor=0.01,data_draw_mode="scatter",
              length_inch=LENGTH_INCH,tick_factor=TICK_FACTOR,kep_legend_mode="in_legend",
            has_legend=True,legend_kwarg={'loc':'upper left'},data_color_offset=0,
             _y=_y_dflt,y_label=lambda name,i:name,y_attr="y",down_sample=1):
    
    global __label_offset_default
    __label_offset_default=0.95
    def label_plot_offset(max_y):
        global __label_offset_default
        v=max_y*__label_offset_default
        __label_offset_default-=0.01
        return v
    
    y_r_k=[_y(r_k,y_attr) for r_k in data_p if r_k.t>=min_t and r_k.t<=max_t]

    #DRAW LABEL
    _max_y=np.max(y_r_k) if max_y==None else max_y
    _min_y=np.min(y_r_k) if min_y==None else min_y
    _max_y,_min_y= _max_y+(_max_y-_min_y)*0.05,_min_y-(_max_y-_min_y)*0.05
    offset=0
    z=0
    i=0
    label_dict={}
    for p in label_p:
        if not p.name() in label_dict:
            label_dict[p.name()]=[]
        label_dict[p.name()].append(p)
    for k in label_dict:
        print("key:",k)
        lab="KEP:"+k
        l=[p for p in label_dict[k] if p.t>=min_t and p.t<=max_t] 
        vecx=[p.x for p in l]
        vecy=[label_plot_offset(_max_y)]*len(l)
        kwargs={}
        if kep_legend_mode=="in_legend":
            kwargs["label"]=lab
        if KEP_TICK:
            ax.plot(vecx,vecy,KEP_SYM,color=get_kep_color(i), zorder=z,**kwargs)
        else:
            ax.vlines(vecx,_min_y,_max_y,color=get_kep_color(i),lw=KEP_TICK_SIZE,zorder=z,**kwargs)
        if kep_legend_mode=="in_plot":
            for i in range(len(vecx)):
                ax.annotate(lab, (vecx[i], vecy[i]))
        offset-=0.05*_max_y
        z-=1
        i+=1

    #mm=datarec["montmul"]
    #sw=datarec["start_window"]
    #ew=datarec["end_window"]
    #
    #ax.plot([p.t for p in mm],[310]*len(mm),'|',label='mont mul')
    #ax.plot([p.t for p in ew],[300]*len(ew),'<',label='window_end')
    #ax.plot([p.t for p in sw],[300]*len(sw),'>',label='window_start')
    if len(special_p)>0:
        spe=special_p
        print("special:",len(spe))
        spe_dict={}
        for p in spe:
            if p.name() not in spe_dict:
                spe_dict[p.name()]=[]
            spe_dict[p.name()].append(p)
        for k in spe_dict:
            spe_tab=spe_dict[k]
            vecx=[p.x for p in spe_tab]
            vecy=[label_plot_offset(_max_y)]*len(spe_tab)
            ax.plot(vecx,vecy,'o')
            for i in range(len(vecx)):
                ax.annotate(k, (vecx[i], vecy[i]))
    if(SUB_AXIS_LABEL):
        ax.set_ylabel(Y_LABEL,fontsize=YLABEL_FONTSIZE)
        ax.set_xlabel(X_LABEL,fontsize=XLABEL_FONTSIZE)
    z_inc=(-1)**(int(REVERSE_CURV_ZORDER))
    data_dict=point_list_to_dict(data_p)
    z=len(data_dict)
    color_ind=data_color_offset
    for k in data_dict:
        print("key:",k)
        all_r_k=[p for p in data_dict[k] if p.t>=min_t and p.t<=max_t]
        y_r_k=np.array([_y(r_k,y_attr) for r_k in  all_r_k ])
        x_r_k=[r_k.t for r_k in  all_r_k]
        if y_r_k.ndim>1:#multidim output
            for i in range(y_r_k.shape[1]):
                yvec=y_r_k[:,i]
                xvec=x_r_k
                yvecs=[yvec]
                if down_sample>1:
                    xvec,yvecs=sampling.resample_spline({0:xvec},{0:yvec},delta_avg_factor=down_sample)
                if(data_draw_mode=="scatter"):
                    ax.scatter(xvec,yvecs[0],label=y_label(k,i),color=get_data_color(color_ind),s=(PT_SIZE/200)**2,zorder=z)
                else:
                    ax.plot(xvec,yvecs[0],data_draw_mode,label=y_label(k,i),zorder=z,color=get_data_color(color_ind))
                z+=z_inc
                ax.margins(0)
                color_ind+=1
        else:#scalar_output
            yvec=y_r_k
            xvec=x_r_k
            yvecs=[yvec]
            if down_sample>1:
                xvec,yvecs=sampling.resample_spline({0:xvec},{0:yvec},delta_avg_factor=down_sample)
            if(data_draw_mode=="scatter"):
                ax.scatter(xvec,yvecs[0],label=y_label(k,0),color=get_data_color(color_ind),s=(PT_SIZE/200)**2,zorder=z)
            else:
                ax.plot(xvec,yvecs[0],data_draw_mode,color=get_data_color(color_ind),label=y_label(k,0),zorder=z)
            z+=z_inc
            color_ind+=1
            ax.margins(0)
    if(has_legend):
        ax.legend(**legend_kwarg)
    if(ROI_start is not None and ROI_end is not None):
        x_start=ROI_start-(ROI_end-ROI_start)*ROI_focus_factor
        x_end=ROI_end+(ROI_end-ROI_start)*ROI_focus_factor
        ax.set_xlim([x_start, x_end])
        ax.set_ylim([_min_y, _max_y])
        ax.set_xticks(np.linspace(x_start, x_end, round(LENGTH_INCH*TICK_FACTOR)))
        print("x_lim(ROI):",[x_start, x_end])
    else:
        ax.set_xlim([min_t, max_t])
        ax.set_ylim([_min_y, _max_y])
        ax.set_xticks(np.linspace(min_t, max_t+1, round(LENGTH_INCH*TICK_FACTOR)))
        print("x_lim:",[min_t, max_t])
    #ax.set_ylim(0,600)
    #ax.set_yticks(np.linspace(0, 200, 4))


def sub_draw(axes:list,datarec:DataRecord,min_t=None,max_t=None,max_y=None,min_y=None,
             legend_kwarg={'loc':'upper left'},only_data_p=[],data_color_offset=0,
             _y=_y_dflt,y_label=lambda name,i:name,list_y=["y"],down_sample=1):
    
    print("list_y",list_y, "axes:",axes)
    #first figure
    if min_t == None:
        min_t=min(datarec.all_t())
    if max_t == None:
        max_t=max(datarec.all_t())
    _max_y=max_y
    _min_y=min_y  
    ROI_start=min_t
    ROI_end=max_t
    if ROI_FOCUS:
        if ("start" in datarec.unique_label and
            "end" in datarec.unique_label):
            ROI_start=datarec.unique_label["start"].t
            ROI_end=datarec.unique_label["end"].t
        elif len(datarec.label_p(False))>0:
            ROI_start=min([p.t for p in datarec.label_p(False)])
            ROI_end=max([p.t for p in datarec.label_p(False)])
        
    for j in range(len(list_y)):
        y_r_k=[_y(r_k,list_y[j]) for r_k in datarec.data_p() if r_k.t>=min_t and r_k.t<=max_t]
        max_y=np.max(y_r_k) if _max_y==None else _max_y
        min_y=np.min(y_r_k) if _min_y==None else _min_y
        max_y,min_y= max_y+(max_y-min_y)*0.05,min_y-(max_y-min_y)*0.05
        ax=axes[j]
        offset=0
        i=0
        data_p=datarec.data_p()
        _data_p=[]
        for name in only_data_p:
            _data_p+=[p for p in data_p if p.name()==name]
        if len(_data_p)>0:
            data_p=_data_p
        label_p=datarec.label_p()
        special_p=datarec.special_p()
        axis_draw(ax,data_p,label_p,special_p,min_t,max_t,max_y,min_y,
              ROI_start,ROI_end,ROI_focus_factor=0.01,
              length_inch=LENGTH_INCH,tick_factor=TICK_FACTOR,
              data_draw_mode=DATA_DRAW_MODE,kep_legend_mode=LEGEND_FOR_KEP,
            has_legend=True,legend_kwarg=legend_kwarg,data_color_offset=data_color_offset,
             _y=_y,y_label=y_label,y_attr=list_y[j],down_sample=down_sample)
        #ax.set_ylim(0,600)
        #ax.set_yticks(np.linspace(0, 200, 4))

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
            out=d
    except:
        pass    
    return out
def draw(datarec:DataRecord,filename="raw.png",min_t=None,max_t=None,
         min_y=None,max_y=None,legends={'loc':'upper left'},
         y="y",y_label=lambda name,i:name,down_sample=1):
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
        
    datarecs=to_2d_list(datarec)
    legends=to_2d_list(legends)
    only_data_p_for_dr=[]
    if datarecs==None:
        return
    for i in range(len(datarecs)):
        _datarec_vec=datarecs[i]#original
        datarec_vec=[]#output
        only_data_p_for_dr_vec=[]
        _legends_vec=legends[i]
        legend_vec=[]
        for j in range(len(_datarec_vec)):
            if SPLIT_DATA_POINT:
                name_list=list(_datarec_vec[j].data_keys())
                #for each data name
                for n in name_list:
                    for y in list_y:#duplicated for each element of list_y
                        datarec_vec.append(_datarec_vec[j])
                        legend_vec.append(_legends_vec[j])
                        only_data_p_for_dr_vec.append([n])
            else:
                for y in list_y:#duplicated for each element of list_y
                    datarec_vec.append(_datarec_vec[j])
                    legend_vec.append(_legends_vec[j])
                    only_data_p_for_dr_vec.append([])
        #changing sub vector of 2d list
        only_data_p_for_dr.append(only_data_p_for_dr_vec)
        datarecs[i]=datarec_vec
        legends[i]=legend_vec
    

    
    fig1,axes=plt.subplots(len(datarecs[0]),len(datarecs),layout='constrained')
    axes=to_2d_list(axes)

    print(axes)
    data_color_offset=DATA_COLOR_OFFSET
    for i in range(len(datarecs)):
        for j in range(len(datarecs[0])):
            d=datarecs[i][j]
            l=legends[i][j]
            sub_draw_count=len(list_y)
            only_data=only_data_p_for_dr[i][j]
            print(only_data)
            
            axs=axes[i][j*sub_draw_count:sub_draw_count*(j+1)]
            _list_y=list_y
            sub_draw(axs,d,min_t=min_t,max_t=max_t,min_y=min_y,max_y=max_y,
                     legend_kwarg=l,only_data_p=only_data,data_color_offset=data_color_offset,
                     _y=_y,y_label=y_label,list_y=_list_y,down_sample=down_sample)
            data_color_offset+=1
            
    if len(axes)>1:
        fig1.supxlabel(X_LABEL,fontsize=XLABEL_FONTSIZE)
        fig1.supylabel(Y_LABEL,fontsize=YLABEL_FONTSIZE)
    print("saving figure :",datarecs[0][0].path(filename))
    #fig1.subplots_adjust(wspace=WSPACE, hspace=HSPACE)
    fig1.patch.set_facecolor("white")
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)
    #fig1.set_tight_layout(True)
    fig1.savefig(datarecs[0][0].path(filename),dpi=200,bbox_inches='tight',pad_inches=0)