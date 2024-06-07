import importlib
def reload_module(module):
    importlib.reload(module)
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
import cryptography
import cryptography.x509
import cryptography.hazmat.primitives.serialization

reload_module(sampling)
def SM_series_to_keys(SM_series,size_bits):
    wnd_size=6
    totalbit=SM_series.count("M")*wnd_size+SM_series.count("S")
    lacking_bit=size_bits-totalbit
    out=[]
    for i in range(lacking_bit+1):
        key=[]
        for k in range(i):
            key.append("0")
        for s_m in SM_series:
            if s_m=="S":
                key.append("0")
            elif s_m=="M":
                key+=["1"]+(["X"]*(wnd_size-1))
        for k in range(i,lacking_bit):
           #print("lack bits:",k)
           key.append("X")#last window may be shorte than a normal one
        #key is necessary odd:
        key[-1]="1"
        key="".join(key)
        assert(len(key)==size_bits)
        out.append(key)
       
    return out
def PEM_to_private_key(filename):
    pem=None
    with open(filename,"rb") as f:
        pem=cryptography.hazmat.primitives.serialization.load_pem_private_key(f.read(),password=None)
    d=pem.private_numbers().d
    p=pem.private_numbers().p
    q=pem.private_numbers().q
    print(f"p[{len(bin(p))-2}]:{p}")
    print(f"p[{len(bin(q))-2}]:{q}")
    return f"{d:b}"
def public_numbers(public_key_pem):
    N,e=0,0
    with open(public_key_pem,"rb") as f:
        pem=cryptography.hazmat.primitives.serialization.load_pem_public_key(f.read())
        N=pem.public_numbers().n
        e=pem.public_numbers().e
    return N,e

def check_match(key,key_patterns):
    
    for k in key_patterns:
        real_key="0"*(len(k)-len(key))+key
        skip=0
        j=0#bit index in pattern
        for i in range(len(real_key)):
           j=i
           if j<len(k):
                if (k[j]!="X" and k[j]!=real_key[i]):
                    print("no match",i,k[j],real_key[i])
                    break
           else:
               print("run out of key bit",j)
               break
        else:
            if i!=len(k)-1:
                print("pattern is longer than key",len(k),i,k[i:])
                continue
            else:
                return k
    else:
        return k
    print("not match found ?")
    return None
def yield_key_from_pattern(pattern):
    for i in range(len(pattern)):
        if pattern[i]=="X":
            yield from yield_key_from_pattern(pattern[:i]+"0"+pattern[i+1:])
            yield from yield_key_from_pattern(pattern[:i]+"1"+pattern[i+1:])
            break
    else:
        yield pattern
def yield_key_from_2_powers(basekey,_2_powers,i=0):
    if len(_2_powers)>i:
        yield from yield_key_from_2_powers(basekey+_2_powers[i],_2_powers,i+1)
        yield from yield_key_from_2_powers(basekey,_2_powers,i+1)
    else:
        yield basekey

def basekey_2_powers_from_pattern(pattern):
    basekey=0
    powers=[]
    p=1
    for i in range(len(pattern)-1,-1,-1):
        if pattern[i]=="X":
           powers.append(p)
        elif pattern[i]=="1":
            basekey+=p
        p*=2
    return basekey,powers
def basekey_power_index(basekey,_2powers,ind):
    bin=f"{ind:b}"
    out=basekey
    for i in range(len(_2powers)):
        if i<len(bin):
            if bin[i]=="1":
                out+=_2powers[i]
        else:
            break
    return out
           

def recover_key_from_pattern(public_key_pem,key_patterns):
    count=count_possible_keys(key_patterns)
   
    progress=tools.ProgressMeasurement()
    for p in key_patterns:
        basekey,powers= basekey_2_powers_from_pattern(p)
        for k_i in range(2**len(powers)):
            k=basekey_power_index(basekey,powers,k_i)
            progress.report_1_step(count)
            progress.print_basic_msg()
    print("finish")
       
def total_known_bit(pattern):
    out=0
    for b in pattern:
        if b!="X":
            out+=1
    return out     

def count_possible_keys(keys):
    total=0
    for k in keys:
        possible_key=1
        for b in k:
            if b=="X":
                possible_key*=2
        total+=possible_key
    return total
def SM_series_deduction(M_points_x:list,ROI,_round=round,correct=0,last_correct=0.0,totalbit=1024,S_size_factor=0.8,M_size_factor=0.9):
    WND_SIZE=6
    M_points_x.sort()
    deltas=[M_points_x[i]-M_points_x[i-1]for i in range(1,len(M_points_x))]
    min_d=min(deltas)
    #min_d=deltas[0]
    min_d+=correct
    mul_th_length=(min_d)/(WND_SIZE+1)
    print("min_d",min_d,"mul:",mul_th_length)
    series="M"#start with M
    totalbit-=WND_SIZE
    for d_i in range(1,len(deltas)):
        d=deltas[d_i]
        if d_i==len(deltas)-1:
            d-=min_d*last_correct
        d-=min_d*M_size_factor
        temp="M"
        totalbit-=WND_SIZE
        #print("delta:",d,)
        while d>(mul_th_length*S_size_factor):
            d-=mul_th_length
            #for i in range(_round(d/mul_th_length)):
            series+="S"
            totalbit-=1
        series+=temp
    #ROI END 
    d=ROI[1]-M_points_x[-1]
    d-=4*mul_th_length
    while d>(mul_th_length*0.8):
        d-=mul_th_length
        if totalbit<=0:
            break
        series+="S"
        totalbit-=1
    Mlen=min_d
    Slen=mul_th_length
    print("totalbit remain:",totalbit)
    #series+="1"#allways finish with a one
    return series,Mlen,Slen
def M_point_extract(datarec:DataRecord):
    m_list=[]
    SM_series=""
    for p in datarec.label_p():
        if p.name()=="M":
            SM_series+="M"
            m_list.append(p.t)
        elif p.name()=="S":
            SM_series+="S"
    
    return m_list,SM_series
def SM_from_key(filename):
    pem=None
    with open(filename,"rb") as f:
        pem=cryptography.hazmat.primitives.serialization.load_pem_private_key(f.read(),password=None)
    d=pem.private_numbers().d
    p=pem.private_numbers().p
    q=pem.private_numbers().q
    bits=f"{d:b}"
    i=0
    SM=""
    #bit skip
    while i<len(bits):
        b=int(bits[i])
        if b!=0:
            break
        i+=1
    while i<len(bits):
        b=int(bits[i])
        print(bits[i],end="")
        if b!=0:
            if i+6>len(bits):
                while i<len(bits):
                    SM+="X"
                    i+=1
            else:
                i+=6
                SM+="M"
        else:
             i+=1  
             SM+="S"
    print()
    return SM

def peaks_to_m_list(x_vec,y_vecs:dict,peaks:dict,key_M,key_S,proxy_wnd=0.1e7):
    m_peaks=peaks[key_M][::]
    s_peaks=peaks[key_S][::]
    #compute ROI
    yvec=y_vecs[key_M]
    s_yvec=y_vecs[key_S]
    xvec=x_vec
    y_vec_center=yvec-np.average(yvec)
    s_y_vec_center=s_yvec-np.average(s_yvec)
    s_y_vec_center_before_drop_avg=0
    ROI=[0,0]
    original_s_drop=[]
    for i in range(len(y_vec_center)):
        if y_vec_center[i]<0 and ROI[0]==0:
            ROI[0]=xvec[i]
            print("ROI IN:",ROI[0],key_M,y_vec_center[i])
            s_y_vec_center_before_drop_avg=np.average(s_y_vec_center[:i])
            print("Sdrop thresholrd:",s_y_vec_center_before_drop_avg)
            assert(s_y_vec_center_before_drop_avg>0)
        if y_vec_center[i]>100 and ROI[0]>0:
            ROI[1]=xvec[i]
            print("ROI OUT:",ROI[1],key_M,y_vec_center[i])
            break
        if ROI[0]>0 and s_y_vec_center[i]<s_y_vec_center_before_drop_avg/3 and len(original_s_drop)==0:
            original_s_drop=(xvec[i],s_y_vec_center[i])
            print("SDROP",xvec[i],key_S,s_y_vec_center[i])
    #ROI CORRECTION
    ROI[0]=(original_s_drop[0])#Forcing original S drop as ROI
    ROI=0.0*(ROI[1]-ROI[0])+ROI[0],1.0*(ROI[1]-ROI[0])+ROI[0]
    #
    M_points=[]
    M_points_y=[]
    for speak in s_peaks:
        s_t,s_y,s_promi,s_h=speak
        for mpeak in m_peaks:
            m_t,m_y,m_promi,m_h=mpeak
           
        if s_t>ROI[0] and s_t<ROI[1]:
            if s_t not in M_points:
                M_points.append(s_t)
                M_points_y.append(s_y)
    
    #adding original drop if no M_point is near enough
    if len(original_s_drop)!=0:
        for m in M_points:
            if abs(original_s_drop[0]-m)<proxy_wnd:
                break
        else:
            M_points.append(original_s_drop[0])
            M_points_y.append(original_s_drop[1])
    #removing the last point if its to close to the ROI
    out_mpoints=[]
    out_mpoints_y=[]
    for i in range(len(M_points)):
        m=M_points[i]
        m_y=M_points_y[i]
        if abs(m-ROI[1])<proxy_wnd:
            print("excluding:",M_points[-1],"to close to ROI",ROI[1])
        else:
            out_mpoints.append(m)
            out_mpoints_y.append(m_y)
            
    
    return out_mpoints,ROI,out_mpoints_y
def sample(datarec,y="y",delta_avg_factor=16):
    _y=y
    def __y(p):
        try:
            prop=_y
            if type(prop)==str:
                a=getattr(p,prop)
                if type(a) in  [tuple, list]:
                    return a
                c=a>0#checking it comparability
                return a
            else:
                return prop(p)
        except:
            return 0
    
    xvec_dict={}
    yvec_dict={}
    for k in datarec.data_keys():
        pvec=datarec[k]
        pvec.sort()
        xvec_dict[k]=[p.t for p in pvec]
        yvec_dict[k]=[__y(p) for p in pvec]
        
    
    x_vec,y_vecs=sampling.resample_spline(xvec_dict,yvec_dict,delta_avg_factor=delta_avg_factor)
    return x_vec,y_vecs
def window_detect(x_vec,y_vecs,prominence={},min_distance=10):
    peaks={}
    keys=y_vecs.keys()
    for k in keys:
        #print(x_vecs[k],y_vecs[k])
        promi=10
        if k in prominence:
            promi=prominence[k]
        raw_peaks,props=scipy.signal.find_peaks(y_vecs[k],prominence=promi,height=min(y_vecs[k]),distance=min_distance)
        peak_promi=props["prominences"]
        peak_heights=props["peak_heights"]
        peaks[k]=[(x_vec[raw_peaks[i]],
                   y_vecs[k][raw_peaks[i]],
                   peak_promi[i],
                   peak_heights[i]) for i in range(len(raw_peaks)) ]
    return peaks
    #draw(datarec.path(),x_vecs,y_vecs,peaks)  
 
LENGTH_INCH=100
HEIGHT_INCH=12
PT_SIZE=100
SMALL_FONT_SIZE = 8
MEDIUM_FONT_SIZE = 10
BIGGER_FONT_SIZE = 12
KEYTEXT_FONT_SIZE = 5
REVERSE_CURV_ZORDER=True
DATA_Y_LABEL="cache timing (sum over set)"
def _plt_param():
    plt.rc('font', size=SMALL_FONT_SIZE)          # controls default text sizes
    plt.rc('axes', titlesize=BIGGER_FONT_SIZE)     # fontsize of the axes title
    plt.rc('axes', labelsize=MEDIUM_FONT_SIZE)    # fontsize of the x and y labels
    plt.rc('xtick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('ytick', labelsize=SMALL_FONT_SIZE)    # fontsize of the tick labels
    plt.rc('legend', fontsize=SMALL_FONT_SIZE)    # legend fontsize
    plt.rc('figure', titlesize=BIGGER_FONT_SIZE)  # fontsize of the figure title


def _draw_sm_window(ax,datarec,
        max_t,min_t,max_y,min_y,
        labels=None,
        m_points=None,m_points_label=None,
        series_sm=None,Mlen=None,Slen=None,length_inch=LENGTH_INCH,down_sample=1):
    offset=0
    m_color=matplotlib.colors.to_rgba('blue',0.5)
    s_color=matplotlib.colors.to_rgba('orange',0.5)
    one_color=matplotlib.colors.to_rgba('magenta',0.5)
    z_inc=(-1)**(int(REVERSE_CURV_ZORDER))
    z=0
    m_points_y=None
    if m_points_label!=None:
        m_points_y=[]
        lab_=[p for p in datarec[m_points_label]]
        lab_.sort()
        lab_i=0
        for m in m_points:
            while lab_[lab_i].t<m:
                lab_i+=1
            m_points_y.append(lab_[lab_i].y)
    
    if labels!=None:
        for k in labels:
            print("key:",k)
            l=labels[k]
            ax.plot([p.x for p in l],[max_y*0.95+offset]*len(l),'|',label=k)
            offset-=0.05*max_y
    
    for k in datarec.data_keys():
            print("data key:",k)
            data=datarec[k]
            #removing point outside range
            xvec=[p.t for p in data if p.t>=min_t and p.t<=max_t]
            yvec=[p.y for p in data if p.t>=min_t and p.t<=max_t]
            if down_sample>1:
                xvec,yvecs=sampling.resample_spline({0:xvec},{0:yvec},delta_avg_factor=down_sample)
                yvec=yvecs[0]            
            ax.scatter(xvec,yvec,label=k,s=(PT_SIZE/200)**2,zorder=z)
            z+=z_inc
            ax.margins(0)
    #adding decoding info
    z_bg=z-1 if z<0 else 1
    z_fg=1 if z<0 else z+1
    if m_points:
        if m_points_y!=None:
            ax.plot(m_points,m_points_y,"go",label='mpoints',zorder=z_fg-0.5)
        else:
            ax.vlines(m_points,min_y,max_y,colors="red",label='mpoints')
        if series_sm!=None:
            sm_i=0
            height=(max_y-min_y)
            m_i=0
            m_label="M"
            s_label="S"
            m_p=m_points[m_i]
            xy=[m_p,min_y]
            for sm_i in range(len(series_sm)):
                if m_p>max_t:
                    break
                sm=series_sm[sm_i]
                if sm=="M":
                    if xy[0]+Mlen>=min_t and xy[0]<=max_t:
                        txt="1"+"X"*5 
                        color=m_color
                        if (sm_i==len(series_sm)-1):
                            txt="1"+"X"*4+"1"
                            color=one_color
                        m_rect=matplotlib.patches.Rectangle(xy,
                        Mlen,height,color=color,label=m_label
                        ,zorder=z_fg)
                        m_label=None
                        ax.add_patch(m_rect)

                        ax.text(xy[0]+Mlen/2,xy[1]+3*height/4,txt,
                            horizontalalignment='center',
                            verticalalignment='center',
                            fontsize=KEYTEXT_FONT_SIZE)
                        print(f"M[{sm_i}]@{xy[0]}")
                    
                    m_i+=1
                    if m_i>len(m_points):
                        break
                    m_p=m_points[m_i]
                    xy=[m_p,min_y]
                elif sm=="S":
                    if xy[0]+Slen>=min_t and xy[0]<=max_t:
                        s_rect=matplotlib.patches.Rectangle(xy,
                        Slen,height,color=s_color,label=s_label
                        ,zorder=z_fg)
                        ax.add_patch(s_rect)
                        s_label=None
                        ax.text(xy[0]+Slen/2,xy[1]+3*height/4,"0",
                            horizontalalignment='center',
                            verticalalignment='center',
                            fontsize=KEYTEXT_FONT_SIZE)
                        print(f"S[{sm_i}]@{xy[0]}")
                    xy[0]+=Slen
            #Obliagtory one at the end of the number
            else:
               m_i=len(m_points) 
               
            if m_i>=len(m_points) and sm[-1]=='S':
                one_rect=matplotlib.patches.Rectangle(xy,
                Slen,height,color=one_color,zorder=z_fg)
                ax.add_patch(one_rect)
                ax.text(xy[0]+Slen/2,xy[1]+3*height/4,"1",
                    horizontalalignment='center',
                    verticalalignment='center',
                    fontsize=KEYTEXT_FONT_SIZE)

            
            
    ax.set_ylabel("cache timing (sum over set)")
    ax.set_xlabel("time (measured by PMCCNTR)")
    ax.legend(loc='upper left')
    ax.set_xlim([min_t, max_t])
    ax.set_ylim([min_y, max_y])
    ax.set_xticks(np.linspace(min_t, max_t+1, length_inch))
    
    
def draw_sm_window(datarec,filename="sm_decode.png",
        max_t=None,min_t=None,zoom_x=[[0.0,1.0]],
        **kwargs):
    _plt_param()
    filepath=datarec.path(filename)
    print("drawing big figure:",filename)
    
    all_t=[r_k.t for r_k in datarec.data_p()]
    fig1,axes=plt.subplots(len(zoom_x),1)
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)
    
    #first figure
    if min_t == None:
        _min_t=min(all_t)
    if max_t == None:
        _max_t=max(all_t)
    ax_i=0
    for z_x in zoom_x:
        
        min_t,max_t=(_max_t-_min_t)*z_x[0]+_min_t,(_max_t-_min_t)*z_x[1]+_min_t
        print("zoom:",z_x,(min_t,max_t))
        orig_all_y=[r_k.y for r_k in datarec.data_p() if r_k.t>=min_t and r_k.t<=max_t]



        z_inc=(-1)**(int(REVERSE_CURV_ZORDER))

        #Original Data
    
        max_y=np.max(orig_all_y)
        min_y=np.min(orig_all_y)
        max_y,min_y= max_y+(max_y-min_y)*0.05,min_y-(max_y-min_y)*0.05
        ax=axes
        if len(zoom_x)>1:
            ax=axes[ax_i]
            ax_i+=1
        _draw_sm_window(ax,datarec,max_t,min_t,max_y,min_y,
                        length_inch=LENGTH_INCH,
                **kwargs)
        ylabel=ax.set_ylabel("")
        if ax_i!=1:
            legend= ax.legend()
            legend.remove()
    print("saving figure :",filepath,"size(LxH):",(LENGTH_INCH, HEIGHT_INCH))
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)
    fig1.supylabel("cache timing (sum over set)")
    #fig1.set_tight_layout(True)
    fig1.savefig(filepath,dpi=200,bbox_inches='tight',pad_inches=0)
    
    
    
def splines_ext(x,bij):#extend a discrete bjiection to real using splines:
    _bij={k: v for k, v in sorted(bij.items(), key=lambda item: item[0])}
    bij=list(_bij.items())
    if x < bij[0][0]:
        return bij[0][1]
    if x > bij[-1][0]:
        return bij[-1][1]
    for i in range(1,len(bij)):
        x_0,y_0=bij[i-1]
        x_1,y_1=bij[i]
        if(x>= x_0 and x<= x_1):
            return (y_1-y_0)*((x-x_0)/(x_1-x_0))+y_0
    return bij[-1][1]
        
        

def draw_synthetic_peaks(datarec,x_vec,y_vecs:dict,peaks:dict,labels=None,
         filename="peaks.png",min_t=None,max_t=None,
         ROI=None,zoom_x=[0.0,1.0],down_sample=1,star_size=10):
    _plt_param()
    
    print("drawing big figure")
    
    all_t=x_vec
    all_y=np.concatenate(list(y_vecs.values()))
   
    #first figure
    if min_t == None:
        min_t=min(all_t)
    if max_t == None:
        max_t=max(all_t)
    min_t,max_t=(max_t-min_t)*zoom_x[0]+min_t,(max_t-min_t)*zoom_x[1]+min_t
    
    orig_all_y=[r_k.y for r_k in datarec.data_p() if r_k.t>min_t and r_k.t<max_t]
    
    
    fig1,axes=plt.subplots(1,1)
    z_inc=(-1)**(int(REVERSE_CURV_ZORDER))

    #Original Data
   
    max_y=np.max(orig_all_y)
    min_y=np.min(orig_all_y)
    max_y,min_y= max_y+(max_y-min_y)*0.05,min_y-(max_y-min_y)*0.05
    ax=axes

    offset=0
    #data
    z_inc=(-1)**(int(REVERSE_CURV_ZORDER))
    z=0
    for k in datarec.data_keys():
        print("data key:",k)
        data=datarec[k]
        #removing point outside range
        xvec=[p.t for p in data if p.t>=min_t and p.t<=max_t]
        yvec=[p.y for p in data if p.t>=min_t and p.t<=max_t]
        if down_sample>1:
            xvec,yvecs=sampling.resample_spline({0:xvec},{0:yvec},delta_avg_factor=down_sample)
            yvec=yvecs[0]            
        ax.scatter(xvec,yvec,label=k,s=(PT_SIZE/200)**2,zorder=z)
        z+=z_inc
        ax.margins(0)


    if labels!=None:
        for k in labels:
            print("key:",k)
            l=labels[k]
            ax.plot([p.x for p in l],[max_y*0.95+offset]*len(l),'|',label=k)
            offset-=0.05*max_y
    for k in peaks:
            print("peaks:",k)
            data=datarec[k]
            xvec=[p[0] for p in peaks[k]]
            #p[1]=> associated data high
            biject_y={p.x:p.y for p in data}
            yvec=np.array([splines_ext(x,biject_y) for x in xvec])
            #recovering associated y_vec
            lab=f"peak:{k}"
            #h=ax.plot([],[],'*',label=lab)
            ax.plot(xvec,yvec,'*',label=lab,ms=star_size)
    if ROI!=None:
        ax.vlines(ROI, min_y, max_y,label="ROI")
 
    ax.set_ylabel(DATA_Y_LABEL)
    ax.set_xlabel("time (measured by PMCCNTR)")
    ax.set_ylabel(DATA_Y_LABEL)


    lgnd=ax.legend(loc='upper left')
    lgnd_map=lgnd.legend_handles
    for h in lgnd.legend_handles:
        print(h,h.__dict__)
        try:
            print(h._markersize)
            if "peak" in h._label:
                h._markersize=14#star legend
        except:
            pass
            
    ax.get_legend()
    ax.set_xlim([min_t, max_t])
    ax.set_ylim([min_y, max_y])
    ax.set_xticks(np.linspace(min_t, max_t+1, LENGTH_INCH))
    

    #ax.set_ylim(0,600)
    #ax.set_yticks(np.linspace(0, 200, 4))
    filepath=datarec.path(filename)
    print("saving figure :",filepath)
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(filepath,dpi=100,bbox_inches='tight',pad_inches=0)
    fig1.savefig(filepath+".png",dpi=100,bbox_inches='tight',pad_inches=0)


def draw(datarec,x_vec,y_vecs:dict,peaks:dict,labels=None,
         filename="peaks.png",min_t=None,max_t=None,
         ROI=None,m_points=None,series_sm=None,Mlen=None,Slen=None,zoom_x=[0.0,1.0]):
    _plt_param()
    
    print("drawing big figure")
    
    all_t=x_vec
    all_y=np.concatenate(list(y_vecs.values()))
   
    #first figure
    if min_t == None:
        min_t=min(all_t)
    if max_t == None:
        max_t=max(all_t)
    min_t,max_t=(max_t-min_t)*zoom_x[0]+min_t,(max_t-min_t)*zoom_x[1]+min_t
    
    orig_all_y=[r_k.y for r_k in datarec.data_p() if r_k.t>min_t and r_k.t<max_t]
    
    
    fig1,axes=plt.subplots(3,1)
    z_inc=(-1)**(int(REVERSE_CURV_ZORDER))

    #Original Data
   
    max_y=np.max(orig_all_y)
    min_y=np.min(orig_all_y)
    max_y,min_y= max_y+(max_y-min_y)*0.05,min_y-(max_y-min_y)*0.05
    ax=axes[0]
    _draw_sm_window(ax,datarec,max_t,min_t,max_y,min_y,
            labels,m_points,series_sm=series_sm,Mlen=Mlen,Slen=Slen,m_points_label=None,
            length_inch=LENGTH_INCH)

    #Peaks
    ax=axes[1]
    offset=0
    if labels!=None:
        for k in labels:
            print("key:",k)
            l=labels[k]
            ax.plot([p.x for p in l],[max_y*0.95+offset]*len(l),'|',label=k)
            offset-=0.05*max_y
    for k in peaks:
            print("peaks:",k)
            xvec=[p[0] for p in peaks[k]]
            #p[1]=> associated data high
            yvec=np.array([p[1]for p in peaks[k]]) -np.average(y_vecs[k]) 
            ax.plot(xvec,yvec,'*',label=k) 
    if ROI!=None:
        ax.plot(ROI,len(ROI)*[0.0],'o',label="ROI")
    if m_points:
        ax.plot(m_points,len(m_points)*[0.0],'|',label="m points")   
    ax.set_ylabel(DATA_Y_LABEL)
    ax.set_xlabel("time (measured by PMCCNTR)")
    ax.set_ylabel(DATA_Y_LABEL)
    z_inc=(-1)**(int(REVERSE_CURV_ZORDER))
    z=0
    for k in y_vecs:
        print("data key:",k)
        y_r_k=np.array(y_vecs[k])-np.average(y_vecs[k])
        x_r_k=x_vec
        ax.scatter(x_r_k,y_r_k,label=k,s=(PT_SIZE/200)**2,zorder=z)
        z+=z_inc
        ax.margins(0)
    ax.legend(loc='upper left')
    ax.set_xlim([min_t, max_t])
    ax.set_ylim(None)
    ax.set_xticks(np.linspace(min_t, max_t+1, LENGTH_INCH))
    
    #Next subplot    
    ax=axes[2]
    offset=0
    for k in peaks:
            print("peaks:",k)
            xvec=[p[0] for p in peaks[k]]
            #p[2]:Prominence, p[3]:heigh
            yvec=[abs(p[2]) for p in peaks[k]]
            ax.plot(xvec,yvec,'*',label=k) 
    ax.set_ylim(None)
    ax.set_xlim([min_t, max_t])
    ax.set_xticks(np.linspace(min_t, max_t+1, LENGTH_INCH))
    #ax.set_ylim(0,600)
    #ax.set_yticks(np.linspace(0, 200, 4))
    filepath=datarec.path(filename)
    print("saving figure :",filepath)
    fig1.set_size_inches(LENGTH_INCH, HEIGHT_INCH, forward=False)

    #fig1.set_tight_layout(True)
    fig1.savefig(filepath,dpi=100,bbox_inches='tight',pad_inches=0)
    fig1.savefig(filepath+".png",dpi=200,bbox_inches='tight',pad_inches=0)

        