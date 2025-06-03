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
                "latency":["","",(0,10,"minus")],#increasing this param tend to decrease the norm
            },
            "response_latency":(0,10,"minus"),
            "mshrs":(1,4),
            "tgts_per_mshr":(1,16),
            "write_buffers":(1,32),
            },
            "l1i":{None:"icache",
            "data_tag":{
                None: ("tag_latency","data_latency"),
                "latency":["","",(0,10,"minus")],
            },
            "response_latency":(0,10,"minus"),
            "mshrs":(1,4),
            "tgts_per_mshr":(1,16,),
            },
            "commitWidth":(1,16),
            "squashWidth":(1,16),
            "wbWidth":(1,16),
            "issueWidth":(1,16),
            "dispatchWidth":(1,16),
            "branchPred":{
                "localPredictorSize":(256,8192,"2pow"),
                "localCtrBits":(4,8),
                "BTBEntries":(256,8192,"2pow"),
                "BTBTagSize":(4,32,),
                "RASSize":(16,128,),
            },
            "ALU":{
                None:"fuPool.FUList[0].opList[0]",
                "opLat":(1,3,"minus"),
            },
            "ComplexIntMul":{
                None:"fuPool.FUList[1].opList[0]",
                "opLat":(1,10,"minus"),
            },
            "ComplexIntDiv":{
                None:"fuPool.FUList[1].opList[1]",
                "opLat":(1,12,"minus"),
            },
            "Load":{
                None:"fuPool.FUList[2].opList[0]",
                "opLat":(1,10,"minus"),
            },
            "Store":{
                None:"fuPool.FUList[3].opList[0]",
                "opLat":(1,10,"minus"),
            },
            "miscReg":{
                None:"fuPool.FUList[5].opList[0]",
                "opLat":(1,10,"minus"),
            },
            "InstBarrier":{
                None:"fuPool.FUList[6].opList[0]",
                "opLat":(1,30,"minus"),
            },
            "MemBarrier":{
                None:"fuPool.FUList[6].opList[1]",
                "opLat":(1,30,"minus"),
            }
        },
        "l2":{
        "data_tag":{
                None: ("tag_latency","data_latency"),
                "latency":["","",(0,10,"minus")],
            },
        "response_latency":(0,20,"minus"),
        "mshrs":(1,32),
        "tgts_per_mshr":(1,16),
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
        "delay":["delay","_hr_values['delay']",(0,100000,"ns",10)]#W,R,values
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
    }
}

__main__call_counter=0
__explore_manager=None
ref_rec,data_rec,old_rec=None,None,None
def __main__(scen_api:auto_tt.Gem5ScenarioAPI):
    global __main__call_counter,__explore_manager
    global ref_rec,data_rec,old_rec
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
    from scripts.victim_graph import extract,raw,correlate,label_relate
    print(extract.Point.all_subclasses())
    print(ref_rec,data_rec)



    reload_module(extract)
    FOLDER="."
    KEY_FILES=("../../../config/rockchip/rk33xx/rk3399/a72.py","../../../config/rockchip/rk33xx/rk3399/misc.py","../../../config/rockchip/rk33xx/rk3399/soc.py")
    extract.FullPoint.POINT_MODE=""
    extract.FullPoint.AVERAGE_DIR=False
    extract.FullPoint.SORT_TIMINGS=True
    extract.FullPoint.DYNAMIC_THRE="means"
    extract.FullPoint.ABNORMAL_TIMING=1000
    extract.FullPoint.ABNORMAL_DELTA=300,400
    extract.FullPoint.ABNORMAL_AVERAGE=500
    new_data_rec=extract.do_from(FOLDER,"extract.res",gdbfile=None)
    new_data_rec._key_files={}
    for f in KEY_FILES:
        with open(f,"r") as fi:
            new_data_rec._key_files[f]=fi.read()
    if ref_rec is None:
        ref_rec=extract.do_from(".","output.res.3",gdbfile=None)
    if data_rec is None:
        data_rec=new_data_rec
    elif data_rec.all_t()[0:10]!=new_data_rec.all_t()[0:10]:
        print("new data rec")
        old_rec=data_rec
        data_rec=new_data_rec
    else:
        newmax_t=max([p.t for p in new_data_rec.data_p()])
        oldmax_t=max([p.t for p in data_rec.data_p()])
        if newmax_t>oldmax_t:
            data_rec=new_data_rec#updating current data rec
        else:
            print("new:",oldmax_t,"old=",newmax_t)
    print(old_rec,data_rec,ref_rec)


    import matplotlib.pyplot as pyplot


    fig=pyplot.figure()
    data_p=data_rec.data_p()
    ref_p=ref_rec.data_p()
    p_dict={"d":data_p,"ref":ref_p,"old":old_rec.data_p()if old_rec is not None else None}
    max_t=max([p.t for p in data_p])
    max_i=100000
    print(max_t)
    for p_k in p_dict:
        print(p_k)
        if p_dict[p_k] is None:
            continue
        p_list=[p for p in p_dict[p_k] if p.t<max_t and p.index<max_i]
        xvec=[p.index for p in p_list]
        yvec=[p.t for p in p_list]
        pyplot.plot(xvec,yvec,label=p_k)
    fig.set_size_inches(18.5, 10.5)
    pyplot.legend()
    fig.savefig("measure.track.png",dpi=200,bbox_inches='tight',pad_inches=0)


    # In[4]:


    fig=pyplot.figure()
    data_p=data_rec.data_p()
    ref_p=ref_rec.data_p()
    p_dict={"d":data_p,"old":old_rec.data_p()if old_rec is not None else None}
    max_i=100000
    print(max_t)
    for p_key in p_dict:
        if p_dict[p_key] is None:
            continue
        p_d=[p for p in p_dict[p_key] if p.index<max_i]
        p_ref=[p for p in ref_p if p.index<max_i]
        print(len(p_ref),len(p_d))
        xvec=[p.index for p in p_d]
        yvec=[p_d[i].t-p_ref[i].t for i in range(len(p_d))if p_d[i].index==i and p_ref[i].index==i]
        pyplot.plot(xvec,yvec,label=p_key+".t-ref.t")
    fig.set_size_inches(18.5, 10.5)
    pyplot.legend()
    fig.savefig("measure.comp.png",dpi=200,bbox_inches='tight',pad_inches=0)

    # In[5]:


    import numpy as np
    data_p=data_rec.data_p()
    ref_p=ref_rec.data_p()
    p_dict={"d":data_p,"ref":ref_p,"old":old_rec.data_p()if old_rec is not None else None}
    max_t=max([p.t for p in data_p])
    max_i=2000
    fig,axes=pyplot.subplots(len(p_dict),1)
    i=0
    for p_key in p_dict:
        ax=axes[i]
        i+=1
        if p_dict[p_key] is None:
            continue
        p_d=[p for p in p_dict[p_key] if p.index<max_i]
        vec=sum([p.timings for p in p_d],[])
        bins=list(range(20,600,10))
        counts, bins = np.histogram(vec,bins)
        #ax.stairs(counts/len(vec), bins,label=p_key)
        ax.hist(bins[:-1], bins, weights=np.log(counts+(counts==0)),label=p_key)
        ax.legend()
    fig.set_size_inches(28.5, 10.5)
    fig.savefig("timing.histo.png",dpi=200,bbox_inches='tight',pad_inches=0)

    # In[6]:


    import numpy as np
    data_p=data_rec.data_p()
    ref_p=ref_rec.data_p()
    p_dict={"d":data_p,"ref":ref_p,"old":old_rec.data_p()if old_rec is not None else None}
    max_t=max([p.t for p in data_p])
    max_i=2000
    fig,axes=pyplot.subplots(len(p_dict),1)
    i=0
    for p_key in p_dict:
        ax=axes[i]
        i+=1
        if p_dict[p_key] is None:
            continue
        p_d=[p for p in p_dict[p_key] if p.index<max_i]
        vec=[p_d[i].t-(p_d[i-1].t+p_d[i-1].length) for i in range(1,len(p_d))]
        bins=list(range(10000,30000,100))
        counts, bins = np.histogram(vec,bins)
        #ax.stairs(counts/len(vec), bins,label=p_key)
        ax.hist(bins[:-1], bins, weights=np.log(counts+(counts==0)),label=p_key)
        ax.legend()
    fig.set_size_inches(28.5, 10.5)
    fig.savefig("delta.histo.png",dpi=200,bbox_inches='tight',pad_inches=0)
    pyplot.close('all')

    print("POST SCENARIO SCRIPT FINISHED")
    #config=fill_relevant_config(scen_api,relevant_config)
    #print(config)
    #rst_msg=gen_restart_msg_params(relevant_config,config,)
    #computing metric
    max_i=2000
    p_d=[p for p in data_rec.data_p() if p.index<max_i]
    p_ref=[p for p in ref_rec.data_p() if p.index<max_i]
    metric_yvec=[abs(p_d[i].t-p_ref[i].t) for i in range(len(p_d))if p_d[i].index==i and p_ref[i].index==i]
    metric=sum(metric_yvec)
    print("curr metric values:",metric)
    if __explore_manager is None:
        importlib.reload(auto_tt)
        __explore_manager=auto_tt.ReprodutionExplorer(relevant_config)
        __explore_manager.extract_simvalues(scen_api)
        ini_loaded=__explore_manager.load_json()
        print("ini loaded:",ini_loaded)
        if ini_loaded:
            __explore_manager.explore_next(None)#no new value to provide
            __explore_manager.export_simvalues_and_restart(scen_api,"attack_start")
            return
        else:
            __explore_manager.extract_simvalues(scen_api)
            if __explore_manager.explore_next(metric):
                #recreating attack_start checkpoint
                __explore_manager.export_simvalues_and_restart(scen_api,None)
                return
    else:
        __explore_manager.extract_simvalues(scen_api)
        if __explore_manager.explore_next(metric):
            __explore_manager.export_simvalues_and_restart(scen_api,"attack_start")
            return


