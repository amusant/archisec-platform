#!/usr/bin/env python
# coding: utf-8
import re
import scripts.auto_tt.tools as auto_tt
import importlib

relevant_config={
    "a72":{
        None:"cpu_cluster[1]",
        "cpus":{
            None:"cpus[0,1]",
            "l1d":{None:"dcache",
            "data_tag":{
                None: ("tag_latency","data_latency"),
                "latency":["","",(0,10,)],#increasing this param tend to decrease the norm
            },
            "response_latency":(0,10,),
            "mshrs":(1,4),
            #"tgts_per_mshr":(1,16),
            "write_buffers":(1,32),
            },
            "l1i":{None:"icache",
            "data_tag":{
                None: ("tag_latency","data_latency"),
                "latency":["","",(0,10,)],
            },
            "response_latency":(0,10,),
            "mshrs":(1,4),
            #"tgts_per_mshr":(1,16,),
            },
            "mmu":{
                "itb_size":["itb.size","itb.size",(8,256,"2pow")],
                "dtb_size":["dtb.size","dtb.size",(8,256,"2pow")],
                "tlbl2_size":["l2_shared.size","l2_shared.size",(8,8192,"2pow")],
                "itb_throughput":["itb_walker.num_squash_per_cycle","itb_walker.num_squash_per_cycle",(1,10)],
                "dtb_throughput":["dtb_walker.num_squash_per_cycle","dtb_walker.num_squash_per_cycle",(1,10)]
            },
            "fetchBufferSize":(1,64,"2pow"),
            "fetchWidth":(1,16),
            "fetchQueueSize":(1,16),
            "trapLatency":(0,50,"int","unpickable"),
            "fetchTrapLatency":(0,50,"int","unpickable"),
            "decodeWidth":(0,16,"int","unpickable"),
            "renameWidth":(0,16,"int","unpickable"),
            "wbWidth":(1,16),
            "issueWidth":(1,16),
            "dispatchWidth":(1,16),
            "commitWidth":(1,16),
            "squashWidth":(1,16),
            "LQEntries":(1,64),
            "SQEntries":(1,64),
            "numIQEntries":(1,64),
            "numROBEntries":(1,128),
            #Fetch
            "fetchToDecodeDelay":(0,16,"int","unpickable"),
            "decodeToFetchDelay":(1,"fetchToDecodeDelay","int","unpickable"),
            "renameToFetchDelay":(1,"fetchToDecodeDelay","int","unpickable"),
            "iewToFetchDelay":(1,"fetchToDecodeDelay","int","unpickable"),
            "commitToFetchDelay":(1,1,"int","unpickable"),
            #Decode
            "decodeToRenameDelay":(0,16,"int","unpickable"),
            "renameToDecodeDelay":(1,1,"int","unpickable"),
            "iewToDecodeDelay":(1,"decodeToRenameDelay","int","unpickable"),
            "commitToDecodeDelay":(1,"decodeToRenameDelay","int","unpickable"),
            #Rename
            "renameToIEWDelay":(0,16,"int","unpickable"),
            "iewToRenameDelay":(1,"renameToIEWDelay","int","unpickable"),
            "commitToRenameDelay":(1,"renameToIEWDelay","int","unpickable"),
            #Issue/Execute
            "issueToExecuteDelay":(0,1,"int","unpickable"),
            "iewToCommitDelay":(0,16,"int","unpickable"),
            "commitToIEWDelay":(0,"iewToCommitDelay","int","unpickable"),
            "branchPred":{
                "globalPredictorSize":(16,8192,"2pow"),
                "globalCtrBits":(1,8,),
                "choicePredictorSize":(16,8192,"2pow"),
                "choiceCtrBits":(1,8,),
                "localPredictorSize":(256,8192,"2pow"),
                "localCtrBits":(1,8,"2pow"),
                "BTBEntries":(256,8192,"2pow"),
                "BTBTagSize":(4,32,),
                "RASSize":(16,128,),
                "indirectBranchPred":{
                    "indirectSets":(16,1024,"2pow"),
                    "indirectWays":(2,32,"2pow"),
                    "indirectTagSize":(2,32,),
                    "indirectPathLength":(1,16,),
                    "indirectGHRBits":(2,24,),
                }
            },
            "ALU":{
                None:"fuPool.FUList[0].opList[0]",
                "opLat":(1,3,),
            },
            "ComplexIntMul":{
                None:"fuPool.FUList[1].opList[0]",
                "opLat":(1,10,),
            },
            "ComplexIntDiv":{
                None:"fuPool.FUList[1].opList[1]",
                "opLat":(1,12,),
            },
            "Load":{
                None:"fuPool.FUList[2].opList[0]",
                "opLat":(1,10,),
            },
            "Store":{
                None:"fuPool.FUList[3].opList[0]",
                "opLat":(1,10,),
            },
            "miscReg":{
                None:"fuPool.FUList[5].opList[0]",
                "opLat":(1,10,),
            },
            "InstBarrier":{
                None:"fuPool.FUList[6].opList[0]",
                "opLat":(1,30,),
            },
            "MemBarrier":{
                None:"fuPool.FUList[6].opList[1]",
                "opLat":(1,30,),
            },
            "BranchOp":{
                None:"fuPool.FUList[7].opList[0]",
                "opLat":(1,30,),
            }
        },
        "l2":{
        "data_tag":{
                None: ("tag_latency","data_latency"),
                "latency":["","",(0,10,)],
            },
        "response_latency":(0,20,),
        "mshrs":(1,32),
        #"tgts_per_mshr":(1,16),
        "write_buffers":(1,32),
        },
    },
    "cci_inter":{
        None:"membus",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",(100,3000,"MHZ",100)]#W,R,values
        },
    "cci_master":{
        None:("platform.cci_m0","platform.cci_m1"),
        "req_size":(1,32),
        "resp_size":(1,32),
        "delay":["delay","_hr_values['delay']",(0,100000,"ns",1)]#W,R,values
    },
    "main_inter":{
        None:"platform.main_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",(100,3000,"MHZ",100)]#W,R,values
    },
    "perihp_inter":{
        None:"platform.perihp_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",(100,3000,"MHZ",100)]#W,R,values
    },
    "perilp_inter":{
        None:"platform.perilp_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",(100,3000,"MHZ",100)]#W,R,values
    },
    "perislv_inter":{
        None:"platform.perislv_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",(100,3000,"MHZ",100)]#W,R,values
    },
    "gics500":{
        None:"platform.gics500",
        "interrupts_latency":["interrupts_latency","_hr_values['interrupts_latency']",(0,100000,"ns",1)],#W,R,values
        "dist_pio_delay":["dist_pio_delay","_hr_values['dist_pio_delay']",(0,100000,"ns",10)],#W,R,values
        "redist_pio_delay":["redist_pio_delay","_hr_values['redist_pio_delay']",(0,100000,"ns",10)]#W,R,values
    }
}
from scripts.victim_graph import extract,raw,correlate,label_relate

def metric_v(p_vec,i):
        if i>0:
            return (p_vec[i].t-p_vec[i-1].t)
        else:
            return p_vec[i].t
def density_metric_2vec(p_list,window=10000000):
    xvec=[]
    yvec=[]
    i_low=0
    for i in range(len(p_list)):
        p=p_list[i]
        l=[]
        j=i_low
        while p_list[j].t<(p.t+window):
            if p_list[j].t<(p.t-window):
                i_low+=1
            else:
                l.append(p_list[j])
            j+=1
            if len(p_list)<=j:
                break
        xvec.append(p.index)
        wnd=(l[-1].t-l[0].t)
        yvec.append(len(l)/wnd)
    return xvec,yvec
def density_comp(data:extract.DataRecord,ref:extract.DataRecord,window=10000000):
    data_p=data.data_p()
    max_i=len(data_p)
    p_d=[p for p in data_p if p.index<max_i]
    p_ref=[p for p in ref.data_p() if p.index<max_i]
    d_metx,d_mety=density_metric_2vec(p_d,window)
    ref_metx,ref_mety=density_metric_2vec(p_ref,window)
    metric_yvec=[abs(d_mety[i]-ref_mety[i]) for i in range(len(d_metx))if d_metx[i]==ref_metx[i]]
    return ref_metx,metric_yvec
def compute_metric(data:extract.DataRecord,ref:extract.DataRecord):
    data_p=data.data_p()
    max_i=len(data_p)
    p_d=[p for p in data_p if p.index<max_i]
    p_ref=[p for p in ref.data_p() if p.index<max_i]
    metric_yvec=[abs(metric_v(p_d,i)-metric_v(p_ref,i)) for i in range(len(p_d))if p_d[i].index==i and p_ref[i].index==i]
    metric=sum(metric_yvec)
    return metric

def compute_metric(data:extract.DataRecord,ref:extract.DataRecord):
    ref_metx,metric_yvec=density_comp(data,ref)
    metric=sum(metric_yvec[-2000:])
    return metric
def add_rec_to_draw_dict(draw_dict:dict,in_list:list,name="old"):
    for i in range(len(in_list)):
        r=old_recs[i]
        draw_dict[f"{name}[{i}]"]=r

def explorer_main(scen_api,metric):
    global __main__call_counter,__explore_manager
    if __explore_manager is None:
        importlib.reload(auto_tt)
        __explore_manager=auto_tt.ReprodutionExplorer(relevant_config)
        __explore_manager.extract_simvalues(scen_api)
        __explore_manager.remove_invalid_params()
        ini_loaded=__explore_manager.load_json()
        print("ini loaded:",ini_loaded)
        if ini_loaded:
            if __explore_manager.metric_valid():
                __explore_manager.explore_next(None)#no new value to provide
                __explore_manager.export_simvalues_and_restart(scen_api,"attack_start")
                return
            else:#acquiring value for current state
                __explore_manager.export_simvalues_and_restart(scen_api,"attack_start")
                return
        else:
            __explore_manager.extract_simvalues(scen_api)
            #recreating attack_start checkpoint
            __explore_manager.export_simvalues_and_restart(scen_api,None)
            return
    else:
        __explore_manager.extract_simvalues(scen_api)
        if __explore_manager.explore_next(metric):
            __explore_manager.export_simvalues_and_restart(scen_api,"attack_start")
            return


__main__call_counter=0
__explore_manager=None
ref_rec,data_rec,best_recs,old_recs=None,None,{},[]
def __main__(scen_api:auto_tt.Gem5ScenarioAPI):
    global __main__call_counter,__explore_manager
    global ref_rec,data_rec,best_recs,old_recs
    __main__call_counter+=1
    print("global_test:",__main__call_counter)
    if scen_api.curr_scenario()!="attack_monitor":
        print("WRONG SCENARIO:",scen_api.curr_scenario())
        return
    import sys
    import os
    import importlib
    import matplotlib

    sys.path.append("../../../")
    def reload_module(module):
        importlib.reload(module)

    print(extract.Point.all_subclasses())
    print(ref_rec,data_rec)



    reload_module(extract)
    FOLDER="."
    top="../../../config/common/rockchip/rk33xx/rk3399"
    KEY_FILES=(f"{top}/a72.py",f"{top}/misc.py",f"{top}/soc.py")
    extract.FullPoint.POINT_MODE=""
    extract.FullPoint.AVERAGE_DIR=False
    extract.FullPoint.SORT_TIMINGS=True
    extract.FullPoint.DYNAMIC_THRE="means"
    extract.FullPoint.ABNORMAL_TIMING=1000
    extract.FullPoint.ABNORMAL_DELTA=300,400
    extract.FullPoint.ABNORMAL_AVERAGE=500
    if ref_rec is None:
        ref_rec=extract.do_from(".","output.res.3",gdbfile=None)

    
    if __explore_manager is None:
        #the explorer has not started this run
        return explorer_main(scen_api,None)
    #loading new data REC
    new_data_rec=extract.do_from(FOLDER,"extract.res",gdbfile=None)
    new_data_rec._key_files={}

    if data_rec is None:
        data_rec=new_data_rec
    elif data_rec.all_t()[0:10]!=new_data_rec.all_t()[0:10]:
        print("new data rec")
        best_recs[data_rec._metric]=data_rec
        old_recs=[data_rec]+old_recs
        data_rec=new_data_rec
    else:
        newmax_t=max([p.t for p in new_data_rec.data_p()])
        oldmax_t=max([p.t for p in data_rec.data_p()])
        if newmax_t>oldmax_t:
            data_rec=new_data_rec#updating current data rec
        else:
            print("new:",oldmax_t,"old=",newmax_t)
    #keeping only recent oldrec
    old_recs=old_recs[:4]
    #sorting best_dict (and removing entry off podium)
    best_recs=dict(sorted(best_recs.items())[:3])

    #starting Data processing
    import matplotlib.pyplot as pyplot
    metric=compute_metric(data_rec,ref_rec)
    data_rec._metric=metric
    print("curr metric values:",metric)

    fig=pyplot.figure()
    p_dict={"d":data_rec,"ref":ref_rec}
    add_rec_to_draw_dict(p_dict,old_recs,"old")
    add_rec_to_draw_dict(p_dict,best_recs,"best")

    max_t=max([p.t for p in p_dict["d"].data_p()])
    max_i=100000
    print(max_t)
    for p_k in p_dict:
        print(p_k)
        if p_dict[p_k] is None:
            continue
        rec=p_dict[p_k]
        data_p=rec.data_p()
        p_list=[p for p in data_p if p.t<max_t and p.index<max_i]
        xvec=[p.index for p in p_list]
        yvec=[p.t for p in p_list]
        pyplot.plot(xvec,yvec,label=p_k)
    fig.set_size_inches(18.5, 10.5)
    pyplot.legend()
    fig.savefig("measure.track.png",dpi=200,bbox_inches='tight',pad_inches=0)


    # In[4]:
    fig=pyplot.figure()
    ref_p=ref_rec.data_p()
    p_dict={"d":data_rec}
    add_rec_to_draw_dict(p_dict,old_recs,"old")
    add_rec_to_draw_dict(p_dict,best_recs,"best")
    max_i=100000
    print(max_t)
    for p_k in p_dict:
        if p_dict[p_k] is None:
            continue
        rec=p_dict[p_k]
        data_p=rec.data_p()
        p_d=[p for p in data_p if p.index<max_i]
        p_ref=[p for p in ref_p if p.index<max_i]
        print(len(p_ref),len(p_d))
        xvec=[p.index for p in p_d]
        yvec=[p_d[i].t-p_ref[i].t for i in range(len(p_d))if p_d[i].index==i and p_ref[i].index==i]
        pyplot.plot(xvec,yvec,label=p_k+f":{rec._metric}")
    fig.set_size_inches(18.5, 10.5)
    pyplot.legend()
    fig.savefig("measure.comp.png",dpi=200,bbox_inches='tight',pad_inches=0)

    # In[4]:
    fig,axes=pyplot.subplots(2,1)
    ref_p=ref_rec.data_p()
    p_dict={"d":data_rec}
    add_rec_to_draw_dict(p_dict,old_recs,"old")
    add_rec_to_draw_dict(p_dict,best_recs,"best")
    max_i=100000
    print(max_t)
    for p_k in p_dict:
        if p_dict[p_k] is None:
            continue
        rec=p_dict[p_k]
        data_p=rec.data_p()
        p_d=[p for p in data_p if p.index<max_i]
        p_ref=[p for p in ref_p if p.index<max_i]
        print(len(p_ref),len(p_d))
        xvec=[p.index for p in p_d]
        yvecs=[[],[]]
        v=0
        for i in range(len(p_d)):
            if p_d[i].index==i and p_ref[i].index==i:
                yvecs[0].append(abs(metric_v(p_d,i)-metric_v(p_ref,i)))
                v+=yvecs[0][-1]
            yvecs[1].append(v)
        axes[0].plot(xvec,yvecs[0],label=f"met_v{p_k}):{rec._metric}")
        axes[1].plot(xvec,yvecs[1],label=f"met_v{p_k}):{rec._metric}")
    fig.set_size_inches(18.5, 10.5)
    pyplot.legend()
    fig.savefig("measure_v.comp.png",dpi=200,bbox_inches='tight',pad_inches=0)

    # In[5]:
    import numpy as np
    p_dict={"d":data_rec,"ref":ref_rec}
    max_t=max([p.t for p in p_dict["d"].data_p()])
    max_i=2000
    fig,axes=pyplot.subplots(len(p_dict),1)
    i=0
    for p_k in p_dict:
        ax=axes[i]
        i+=1
        if p_dict[p_k] is None:
            continue
        rec=p_dict[p_k]
        data_p=rec.data_p()
        p_d=[p for p in data_p if p.index<max_i]
        vec=sum([p.timings for p in p_d],[])
        bins=list(range(20,600,10))
        counts, bins = np.histogram(vec,bins)
        #ax.stairs(counts/len(vec), bins,label=p_key)
        ax.hist(bins[:-1], bins, weights=np.log(counts+(counts==0)),label=p_k)
        ax.legend()
    fig.set_size_inches(28.5, 10.5)
    fig.savefig("timing.histo.png",dpi=200,bbox_inches='tight',pad_inches=0)

    # In[6]:
    import numpy as np
    p_dict={"d":data_rec.data_p(),"ref":ref_rec.data_p()}
    max_t=max([p.t for p in p_dict["d"]])
    max_i=len(p_dict["d"])
    print("max_i:",max_i)
    fig,axes=pyplot.subplots(len(p_dict),1)
    i=0
    for p_k in p_dict:
        ax=axes[i]
        i+=1
        if p_dict[p_k] is None:
            continue
        p_d=[p for p in p_dict[p_k] if p.index<max_i]
        vec=[p_d[i].t-(p_d[i-1].t+p_d[i-1].length) for i in range(1,len(p_d))]
        bins=list(range(10000,30000,100))
        counts, bins = np.histogram(vec,bins)
        #ax.stairs(counts/len(vec), bins,label=p_k)
        ax.hist(bins[:-1], bins, weights=np.log(counts+(counts==0)),label=p_k)
        ax.legend()
    fig.set_size_inches(28.5, 10.5)
    fig.savefig("delta.histo.png",dpi=200,bbox_inches='tight',pad_inches=0)

    
    p_dict={"d":data_rec,"ref":ref_rec}
    max_t=max([p.t for p in p_dict["d"].data_p()])
    max_i=max([p.index for p in p_dict["d"].data_p()])
    fig,axes=pyplot.subplots(len(p_dict))
    print(max_t)
    ax_i=0
    t_unit=1e7
    for p_k in p_dict:
        ax=axes[ax_i]
        ax_i+=1
        print(p_k)
        if p_dict[p_k] is None:
            continue
        rec=p_dict[p_k]
        data_p=rec.data_p()
        p_list=[p for p in data_p if p.index<max_i]
        xvec=[p.index for p in p_list]
        yvec=[sum(p.timings) for p in p_list]
        t_graduation=[]
        for p in p_list:
            last_grad=p_list[0]
            if len(t_graduation)>0:
                last_grad=t_graduation[-1]
            if p.t-last_grad.t>t_unit:
                t_graduation.append(p)
        #draw
        ax.vlines([p.index for p in t_graduation],min(yvec),max(yvec),lw=3,colors=["orange"])
        ax.plot(xvec,yvec,'.',label=p_k,)
        ax.legend()
    fig.set_size_inches(18.5, 10.5)
    pyplot.xlabel(f"t_graduation unit={t_unit}")
    fig.savefig("raw.comp.png",dpi=200,bbox_inches='tight',pad_inches=0)

    #Density compute
    fig=pyplot.figure()
    p_dict={"d":data_rec,"ref":ref_rec}
    add_rec_to_draw_dict(p_dict,old_recs,"old")
    add_rec_to_draw_dict(p_dict,best_recs,"best")
    max_t=max([p.t for p in p_dict["d"].data_p()])
    max_i=100000
    window=10000000
    print(max_t)
    for p_k in p_dict:
        print(p_k)
        if p_dict[p_k] is None:
            continue
        rec=p_dict[p_k]
        data_p=rec.data_p()
        p_list=[p for p in data_p if p.t<max_t and p.index<max_i]
        xvec,yvec=density_metric_2vec(p_list,window)
        pyplot.plot(xvec,yvec,label=p_k)
    fig.set_size_inches(18.5, 10.5)
    pyplot.legend()
    fig.savefig("density.track.png",dpi=200,bbox_inches='tight',pad_inches=0)

    #density compare
    fig=pyplot.figure()
    p_dict={"d":data_rec}
    max_t=max([p.t for p in p_dict["d"].data_p()])
    add_rec_to_draw_dict(p_dict,old_recs,"old")
    add_rec_to_draw_dict(p_dict,best_recs,"best")
    max_i=100000
    window=10000000
    print(max_t)
    for p_k in p_dict:
        print(p_k)
        if p_dict[p_k] is None:
            continue
        rec=p_dict[p_k]
        xvec,yvec=density_comp(rec,ref_rec,window=window)
        pyplot.plot(xvec,yvec,label=p_k)
    fig.set_size_inches(18.5, 10.5)
    pyplot.legend()
    fig.savefig("density.comp.png",dpi=200,bbox_inches='tight',pad_inches=0)

    pyplot.close('all')

    print("POST SCENARIO SCRIPT FINISHED")
    #config=fill_relevant_config(scen_api,relevant_config)
    #print(config)
    #rst_msg=gen_restart_msg_params(relevant_config,config,)
    #computing metric
    with open("output.gdb","r") as f:
        lcount=0
        for l in f.readlines():
            __explore_manager.log(f"GDB_TT:{l}")
            lcount+=1
    with open("system.platform.uart2.terminal","r") as f:
        lcount=0
        for l in f.readlines():
            __explore_manager.log(f"UART2:{l}")
            if "PP_KERN_MODULE" in l:
                lcount=0
            lcount+=1
        if lcount<6:
            metric=np.inf#ignore case for which execution has not advanced
            if __explore_manager._last_metric==np.inf:
                #Trying to find a suitable start point
                __explore_manager.extract_simvalues(scen_api)
                for params in __explore_manager.repro_params:
                    params.decrease()
                __explore_manager.export_simvalues_and_restart(scen_api,"attack_start")
                return


    explorer_main(scen_api,metric)

