import numpy as np
import scripts.victim_graph.raw as raw
import scripts.victim_graph.extract as extract

from scripts.victim_graph import attack
import scipy.ndimage



def d_extract(roi,xvec,yvecs,prominence,min_distance,height,threshold,quanta,width):
    #prominence={"0x31d":50,"0x324":50}
    #height={"0x31d":1500,"0x324":1400}
    #width={"0x31d":2,"0x324":1}
    #threshold=threshold
    #quanta={"0x31d":1e6,"0x324":1e6}
    xvec_d,yvecs_d=attack.peaks.roi_restrict(roi,xvec,yvecs)
    peaks=attack.peaks.extract_peculiar_points(xvec_d,yvecs_d,prominence=prominence,
                height=height,min_distance=min_distance,width=width,threshold=threshold,quanta=quanta)
    #count={"0x31d":2,"0x324":3}
    #threshold={"0x31d":1800,"0x324":1800}
    #clusters={}
    #for k in yvecs_d:
    #    clusters[k]=attack.peaks.extract_cluster(xvec_d,yvecs_d[k],threshold[k],count[k],window=1e6)
    #peaks=clusters
    
    fn_starts=[px for px in peaks["0x31d"]]
    mul_vecx=[px for px in peaks["0x324"]]
    mul_len=[np.quantile([mul_vecx[i]-mul_vecx[i-1] for i in range(1,len(mul_vecx))],(i+1)/10) for i in range(10)]
    wnd_len=[fn_starts[i]-fn_starts[i-1] for i in range(1,len(fn_starts))]
    wnd_len=[round(w/mul_len[0]) for w in wnd_len]
    return fn_starts,mul_vecx,wnd_len,mul_len
def d_fixing_wnd(xvec,yvecs,fn_starts,mul_vecx,wnd_lengths,mul_len,bitwindow_size=3,window_for_correction=1e6,
                 peculiar_point_kwargs={}):
    _bitwindow_size=bitwindow_size+1
    out_fn_start=[]
    out_wnd_lengths=[]
    end_x=fn_starts[-1]
    for i in range(len(wnd_lengths)):
        wnd_len=wnd_lengths[i]
        start_x=fn_starts[i]
        end_x=fn_starts[i+1]
        if wnd_len<_bitwindow_size and wnd_len>1:#finding S correction
            #incorrect window len
            #find a mul x inside the segment
            valid_xs= [x for x in mul_vecx if x>start_x and x<end_x]
            needed_x= wnd_len-1
            if needed_x==len(valid_xs):
                #we find a good point
                #are each of them at an expected places(no test)
                out_fn_start.append(start_x)
                out_wnd_lengths.append(1)
                #adding our result
                for x in valid_xs:
                    out_fn_start.append(x)
                    out_wnd_lengths.append(1)
                continue#skiping default addition
        
        trunc_wnd_len=(end_x-start_x)//mul_len
        if trunc_wnd_len!=1 and trunc_wnd_len!=_bitwindow_size:
            #trying to find point by tuning peculiar point
            xvec_d,yvecs_d=attack.peaks.roi_restrict([start_x,end_x],xvec,yvecs)
            peaks=attack.peaks.extract_peculiar_points(xvec_d,yvecs_d,**peculiar_point_kwargs)
            new_fn_starts=[px for px in peaks["0x31d"]]
            new_fn_starts=[start_x]+new_fn_starts+[end_x]
            new_wnd_len=[new_fn_starts[i]-new_fn_starts[i-1] for i in range(1,len(new_fn_starts))]
            new_wnd_len=[round(w/mul_len) for w in new_wnd_len]
            #checking if new_wnd_len is valid
            for w in new_wnd_len:
                if w!=1 and w!=_bitwindow_size:
                    break
            else:#no break
                out_fn_start+=new_fn_starts[:-1]
                out_wnd_lengths+=new_wnd_len[:]
                continue

        #passing to out the window
        out_fn_start.append(start_x)
        out_wnd_lengths.append(wnd_len)
    out_fn_start.append(end_x)         
    return out_fn_start,out_wnd_lengths
                    
    
    
def d_remove_trail(wnd_len,window_bitsize=3):
    _window_bitsize=window_bitsize+1
    out=[]
    pending=[]
    for w in wnd_len:
        if w>_window_bitsize:
            out+=pending
            pending=[]
        pending.append(w)
    if len(out)==0:
        return pending
    return out
def SM_extract(wnd_len,fn_starts,mul_len,sl_wnd_size=3,label_with_size=False):
    _sl_wnd_size=sl_wnd_size+1
    out=[]
    print("extracting SM : wnd:",len(wnd_len),"fn_starts:",len(fn_starts))
    for i in range(len(wnd_len)):
        ww=wnd_len[i]
        fn_s=fn_starts[i]
        fn_end=fn_starts[i+1]
        if(label_with_size):
                    out.append(
                    (ww,fn_s,fn_end-fn_s)
                )
        else:
            if ww>_sl_wnd_size/2:#M
                out.append(
                    ("M",fn_s,mul_len*_sl_wnd_size)
                )
            else:#S
                out.append(
                    ("S",fn_s,mul_len)
                )
    return out
def draw_sm_with_fn_hint(ax,d_sm,y_pos,height):
    M_xywh=[(sm[1],y_pos,sm[2],(height)) for sm in d_sm if sm[0]=="M"]
    S_xywh=[(sm[1],y_pos,sm[2],(height)) for sm in d_sm if sm[0]=="S"]
    print(M_xywh,S_xywh)
    raw.draw_tools.patch_draw_vec(ax,
                    [(xywh[0]) for xywh in M_xywh],
                    [(xywh[1]) for xywh in M_xywh],
                    [(xywh[2]) for xywh in M_xywh],
                    [xywh[3] for xywh in M_xywh],
                    label=None,z=0,
                   color=None,label_in_plot=True,label_in_legend=True
                   ,txt_in_plot="M")
    raw.draw_tools.patch_draw_vec(ax,
                    [xywh[0] for xywh in S_xywh],
                    [xywh[1] for xywh in S_xywh],
                    [xywh[2] for xywh in S_xywh],
                    [xywh[3] for xywh in S_xywh],
                    label=None,z=0,
                   color=None,label_in_plot=True,label_in_legend=True
                   ,txt_in_plot="S")
def draw_wndmul_with_fn_hint(ax,pseudo_sm,y_pos,height):
    color=["red","blue"]
    i=0
    for sm in pseudo_sm:
        xywh=[sm[1],y_pos,sm[2],height]
        raw.draw_tools.patch_draw_vec(ax,
                [xywh[0]],
                [xywh[1]],
                [xywh[2]],
                [xywh[3]],
                label=None,z=0,
               color=color[i%len(color)],label_in_plot=True,label_in_legend=True
               ,txt_in_plot=str(sm[0]))
        i+=1
def draw_SM(ax,sm_list,start,y_pos,height,wnd_len,mul_len):
    M_xywh=[]
    S_xywh=[]
    x=start
    _wnd_len=wnd_len+1
    for sm in sm_list:
        w=0
        if sm=="S" or sm=="X":
            w=mul_len
            S_xywh.append((x,y_pos,w,height))
        elif sm=="M":
            w=_wnd_len*mul_len
            M_xywh.append((x,y_pos,w,height))
        x+=w
        
    raw.draw_tools.patch_draw_vec(ax,
                    [(xywh[0]) for xywh in M_xywh],
                    [(xywh[1]) for xywh in M_xywh],
                    [(xywh[2]) for xywh in M_xywh],
                    [xywh[3] for xywh in M_xywh],
                    label=None,z=0,
                   color=None,label_in_plot=True,label_in_legend=True
                   ,txt_in_plot="M")
    raw.draw_tools.patch_draw_vec(ax,
                    [xywh[0] for xywh in S_xywh],
                    [xywh[1] for xywh in S_xywh],
                    [xywh[2] for xywh in S_xywh],
                    [xywh[3] for xywh in S_xywh],
                    label=None,z=0,
                   color=None,label_in_plot=True,label_in_legend=True
                   ,txt_in_plot="S")