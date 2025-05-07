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


def roi_restrict(roi,xvec,yvecs):
    xvec_out=[]
    yvecs_out={}
    for k in yvecs:
        yvecs_out[k]=[]
    for i in range(len(xvec)):
        x=xvec[i]
        if x>roi[0] and x<roi[1]:
            xvec_out.append(x)
            for k in yvecs:
                yvecs_out[k].append(yvecs[k][i])
    return xvec_out,yvecs_out

def resample(all_p,keys,y="y",delta_avg_factor=16):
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
    
    for k in keys:
        pvec=[p for p in all_p if p.isData() and p.name()==k]
        pvec.sort()
        xvec_dict[k]=[p.t for p in pvec]
        yvec_dict[k]=[__y(p) for p in pvec]
        
    
    x_vec,y_vecs=sampling.resample_spline(xvec_dict,yvec_dict,delta_avg_factor=delta_avg_factor)
    return x_vec,y_vecs
def extract_cluster(x_vec,y_vec,threshold,count,window):
    l=min(len(x_vec),len(y_vec))
    out=[]
    curr_c=0
    curr_x=None
    for i in range(l):
        x=x_vec[i]
        y=y_vec[i]
        if curr_x is not None:
            if abs(curr_x-x)>window:
                curr_x=None
        if y<threshold:
            continue
        if curr_x is None:
            curr_x=x
            curr_c=1
        else:
            curr_c+=1
        if curr_c==count:
            out.append(x)
    return out
        
def extract_peaks(x_vec,y_vecs,prominence={},min_distance={},height={},width={}):
    peaks={}
    keys=y_vecs.keys()
    for k in keys:
        #print(x_vecs[k],y_vecs[k])
        promi=10
        h=min(y_vecs[k])
        w=1
        min_d=10
        if k in height:
            h=height[k]
        if k in prominence:
            promi=prominence[k]
        if k in width:
            w=width[k]
        if k in min_distance:
            min_d=min_distance[k]
        raw_peaks,props=scipy.signal.find_peaks(y_vecs[k],prominence=promi,height=h,distance=min_d,width=w)
        peak_promi=props["prominences"]
        peak_heights=props["peak_heights"]
        peaks[k]=[(x_vec[raw_peaks[i]],
                   y_vecs[k][raw_peaks[i]],
                   peak_promi[i],
                   peak_heights[i]) for i in range(len(raw_peaks)) ]
    return peaks

def extract_peculiar_points(x_vec,y_vecs,prominence={},min_distance={},height={},width={},threshold={},quanta={}):
    #extract point using both peaks and threashold
    peaks=extract_peaks(x_vec,y_vecs,prominence,min_distance,height,width)
    peaks_x={}
    for k in peaks:
        peaks_x[k]=[p[0] for p in peaks[k]]
    
    #now using threshold
    for i in range(len(x_vec)):
        x=x_vec[i]
        for k in y_vecs:
            y=y_vecs[k][i]
            if y<threshold[k]:
                continue
            if(len(peaks_x[k])>0):
                min_delta=min(abs(np.array(peaks_x[k])-x))
                if min_delta<quanta[k]:
                    continue
            peaks_x[k].append(x)
    for k in peaks_x:
        peaks_x[k].sort()
    return peaks_x

def resample_and_extract_peaks(all_p,data_key,promi={},min_distance=10):
    keys=set([p.name() for p in all_p if p.isData()])
    x_vec,y_vecs=resample(all_p,keys,delta_avg_factor=16)
    raw_peaks,props=scipy.signal.find_peaks(y_vecs[data_key],prominence=promi,height=min(y_vecs[data_key]),distance=min_distance)
    peak_promi=props["prominences"]
    peak_heights=props["peak_heights"]
    peaks=[(x_vec[raw_peaks[i]],
           y_vecs[data_key][raw_peaks[i]],
           peak_promi[i],
           peak_heights[i]) for i in range(len(raw_peaks)) ]
    return peaks