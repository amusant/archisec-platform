
from points import DataPoint
import numpy as np
import numpy.ma
import sys
import matplotlib.pyplot as plt
import tools

SIZE_INCH=80

def draw(dict_in,x_vec,filename="none-sample",ax=None,size_inch=SIZE_INCH,):
    fig1=None
    if type(ax)==type(None):
        fig1,ax=plt.subplots(1,1)
    for k in dict_in.keys():
        print("keys:",k)
        y_vec=dict_in[k]
        ax.scatter(x_vec,y_vec,[1],label=k)
        
    #clso
    if type(fig1)!=type(None):
        
        ax.margins(0)
        ax.legend(loc='upper left')
        ax.set_title("correl_draw")
        ax.set_xticks(np.linspace(min(x_vec), max(x_vec), size_inch))
        fig1.set_size_inches(size_inch, 10, forward=False)
        #fig1.set_tight_layout(True)
        print("saving figure",filename+".jpg")
        fig1.savefig("res/"+filename+".jpg",dpi=800,bbox_inches='tight',pad_inches=0)
        plt.close(fig1)


def gaussian_filter(y_vecs,x_vec,sigma,delta):
    mu = 0 # mean
    def gaussian(x,):
            return np.exp(-np.power(x - mu, 2.) / (2 * np.power(sigma, 2.)))
    gauss_delay=10*sigma
    gauss_x=np.concatenate((np.arange(-gauss_delay,0,delta),np.arange(0,gauss_delay,delta)))
    gauss_y=gaussian(gauss_x)
    for k in y_vecs.keys():
        y_vecs[k]=np.convolve(y_vecs[k],gauss_y,mode='same')
    #x_vec-=gauss_delay
    return x_vec,y_vecs

def sample(points:list[DataPoint],delta,sigma=None):
    """_summary_

    Args:
        points (list[DataPoint]): _description_
        delta (_type_): _description_
        sigma (_type_, optional): _description_. Defaults to None.

    Returns:
        _type_: _description_
    """
    
    x_s=[p.x for p in points]
    min_t=min(x_s)
    max_t=max(x_s)
    
    y_vecs={}
    x_vec=np.arange(min_t,max_t,delta)
    i=0
    j=0
    last_i={}
    print("Sampling for delta",delta,"\n")
    while(i<len(x_vec) and j<len(points)):
        p=points[j]
        x=x_vec[i]
        y=p.y
        t=p.t
        addr=p.addr
        if p.isAddr():
            if not addr in y_vecs.keys():
                y_vecs[addr]=np.zeros(len(x_vec))
                last_i[addr]=None
            if abs(t-x)<delta:
                print("p:",j,"/",len(points),"  x:",i,"/",len(x_vec)," er:",last_i[addr]!=i,end='\033[K\r')
                y_vecs[addr][i]=y
                if last_i[addr]==i:
                    raise Exception("overwrote a value")
                last_i[addr]=i
                
                j+=1
            else:
                i+=1
        else:
            j+=1#skipping point
    print("")
    if j<len(points)-1:#allowing point at the end of time to be skipped
        raise Exception(f"points could not be ressampled:{j},{len(points)}")
    #gaussian convolution
    if sigma!=None:
        x_vec,y_vecs=gaussian_filter(y_vecs,x_vec,sigma,delta)
    
    return x_vec,y_vecs

def average_resampling(x_vec,y_vec,delta,min_t=None,max_t=None):
    if min_t==None:
        min_t=min(x_vec)
    if max_t==None:
        max_t=max(x_vec)
    
    out_x=np.arange(min_t,max_t,delta)
    out_y=np.zeros(len(out_x))
    for i in range(len(out_x)):
        x=out_x[i]

        sys.stdout.write(f"x:{x}/{max_t} i:{i}/{len(out_x)};")
        sys.stdout.write("\033[2K\r")
        sys.stdout.flush()
        x_mask=np.abs(np.array(x_vec)-x)<delta
        #print(x_mask)
        wnd=np.array(y_vec)[x_mask]
        #print(wnd)
        out_y[i]=np.average(wnd)
    return out_x,out_y

def avg(l):
    return (sum(l)/len(l))

def x_vector(x_vecs,delta_avg_factor=16):
    all_x=sum([x_vecs[k] for k in x_vecs],[])
    all_x.sort()
    x_delta_avg=avg([abs(all_x[i]-all_x[i-1]) for i in range(1,len(all_x))])
    min_x=min(all_x)
    max_x=max(all_x)
    x_delta_avg*=delta_avg_factor
    print(min_x,max_x,x_delta_avg)
    out_x=np.arange(min_x,max_x,x_delta_avg)
    return out_x,min_x,max_x,x_delta_avg
def xvec_yvec_matrix(x_vecs,y_vecs):
    nan=float("NaN")
    keys=[k for k in x_vecs]
    yvecs=[y_vecs[k] for k in keys]
    xvecs=[x_vecs[k] for k in keys]
    #Making the vecs square matrix
    max_len=max([len(x) for x in xvecs])
    for i in range(len(xvecs)):
        dlen=max_len-len(xvecs[i])
        dlen=dlen if dlen>0 else 0
        print(dlen)
        if(dlen>0):
            xvecs[i]+=[nan]*(dlen)
            yvecs[i]+=[0]*(dlen)
    xvecs=np.array(xvecs)
    yvecs=np.array(yvecs)
    return xvecs,yvecs,keys
def resample_avg_func(x,xvecs,yvecs,delta,*args):
    x_mask=np.array(np.abs(xvecs-x)<delta,dtype=float)
    #print(x_mask)
    wnd=yvecs*x_mask
    with numpy.errstate(divide='ignore'):
        denominator=np.sum(x_mask,axis=1)
        avg_vec=np.sum(wnd,axis=1)/denominator
        avg_vec[denominator==0]=0
        return avg_vec,None

def _resample_with_func(x_vecs:dict,y_vecs:dict,delta_avg_factor=16,itt_func=resample_avg_func):

    #print(x_vecs)
    out_x,min_x,max_x,x_delta_avg=x_vector(x_vecs,delta_avg_factor)
    out_ys={}
    #print(x_vecs)
    xvecs,yvecs,keys=xvec_yvec_matrix(x_vecs,y_vecs)
    print(type(xvecs),xvecs.shape,yvecs.shape)
    print("\n")
    sys.stdout.flush()
    c=xvecs.shape[0]
    out_ys=np.zeros((len(out_x),c))
    progress=tools.ProgressMeasurement()
    args=[]
    for i in range(len(out_x)):
            x=out_x[i]
            eta=progress.report_step(i,len(out_x))
            progress.print_progress_msg(f"\rx:{round(x)}/{max_x} i:{i}/{len(out_x)} rem_time:{eta};")
            out_ys[i],args=itt_func(x,xvecs,yvecs,x_delta_avg,args)
    print("\n")
    out_ys=out_ys.transpose()
    return out_x,{keys[i]:out_ys[i] for i in range(len(keys))}    

def resample_avg(x_vecs:dict,y_vecs:dict,delta_avg_factor=16):
   return _resample_with_func(x_vecs,y_vecs,delta_avg_factor,itt_func)
def resample_spline_func(x,xvecs,yvecs,delta,args):
    i_len=len(xvecs)
    j_len=len(xvecs[0])
    out_ys=np.zeros(i_len)
    last_js=[0]*i_len
    if args!=None and len(args)==i_len:
        last_js=args
    for i in range(i_len):
        for j in range(last_js[i],j_len):
          if xvecs[i][j]>x:
            if j==j_len-1:
              y_1=yvecs[i][j]
              x_1=xvecs[i][j]
              out_ys[i]=y_1
            elif j>0:
              y_1=yvecs[i][j]
              y_0=yvecs[i][j-1]
              x_1=xvecs[i][j]
              x_0=xvecs[i][j-1]
              out_ys[i]=(y_1)*((x-x_0)/(x_1-x_0)) + (y_0)*((x-x_1)/(x_0-x_1))
            else:
              y_1=yvecs[i][j]
              x_1=xvecs[i][j]
              out_ys[i]=y_1
            last_js[i]=j
            break
    return out_ys,last_js

def resample_spline(x_vecs:dict,y_vecs:dict,delta_avg_factor=16):
   return _resample_with_func(x_vecs,y_vecs,delta_avg_factor,resample_spline_func)