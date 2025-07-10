import re
import numpy as np
import random
import os
import jsonyx
import json
class Gem5ScenarioAPI():
    def run_next(self,msg:str):
        return
    def run_restart(self,msg:str,from_cpt:str):
        return
    def set_next_scenario(self,scen_name:str):
        return
    def curr_scenario(self):
        return ""
    def get_gem5_info(self,path):
        return
    def get_restart_counter(self):
        return 0
relevant_config={
    "a72":{
        None:"cpu_cluster[1]",
        "cpus":{
            None:"cpus[0,1]",
            "l1d":{None:"dcache",
            "data_latency":(0,10),
            "response_latency":(0,10),
            "mshrs":(1,4),
            "tgts_per_mshr":(1,16),
            "write_buffers":(1,32),
            },
            "l1i":{None:"icache",
            "data_latency":(0,10),
            "response_latency":(0,10),
            "mshrs":(1,4),
            "tgts_per_mshr":(1,16),
            },
            "ALU":{
                None:"fuPool.FUList[0].opList[0]",
                "opLat":(1,3),
            },
            "ComplexIntMul":{
                None:"fuPool.FUList[1].opList[0]",
                "opLat":(1,10),
            },
            "ComplexIntDiv":{
                None:"fuPool.FUList[1].opList[1]",
                "opLat":(1,12),
            },
            "Load":{
                None:"fuPool.FUList[2].opList[0]",
                "opLat":(1,10),
            },
            "Store":{
                None:"fuPool.FUList[3].opList[0]",
                "opLat":(1,10),
            },
            "miscReg":{
                None:"fuPool.FUList[5].opList[0]",
                "opLat":(1,10),
            },
            "MemBarrier":{
                None:"fuPool.FUList[6].opList[0]",
                "opLat":(1,30),
            },
            "MemBarrier":{
                None:"fuPool.FUList[6].opList[1]",
                "opLat":(1,30),
            }
        },
        "l2":{"data_latency":(0,20),
        "response_latency":(0,20),
        "mshrs":(1,32),
        "tgts_per_mshr":(1,16),
        "write_buffers":(1,32),
        },
    },
    "cci_inter":{
        None:"membus",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",]#W,R,values
        },
    "cci_master":{
        None:("platform.cci_m0","platform.cci_m1"),
        "req_size":(1,32),
        "resp_size":(1,32),
        "delay":["delay","_hr_values['delay']",]#W,R,values
    },
    "main_inter":{
        None:"platform.main_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",]#W,R,values
    },
    "perihp_inter":{
        None:"platform.perihp_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",]#W,R,values
    },
    "perilp_inter":{
        None:"platform.perilp_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",]#W,R,values
    },
    "perislv_inter":{
        None:"platform.perislv_inter",
        "clock":["clk_domain.clock","clk_domain._hr_values['clock']",]#W,R,values
    }
    }


def fix_param_path(path):
    return re.sub("\[(\d)(?:,.*?)\]","[\g<1>]",path)
def fill_relevant_config(api:Gem5ScenarioAPI,cdict,start_path="system"):
    path=start_path
    out={}
    for k in cdict:
        if k is None:
            continue
        e=cdict[k]
        if type(e)==dict:
            path=start_path+"."+k
            if None in e:
                p=e[None]
                if type(p)==tuple:
                    p=p[0]
                path=start_path+ ("" if len(p)==0 else "."+p)
            out[k]=fill_relevant_config(api,e,path)
        else:
            path=start_path+"."+k
            #we reached the leaf
            if type(e)==list:
                path=start_path+"."+e[1]
            out[k]=api.get_gem5_info(fix_param_path(path))
    return out

def gen_restart_msg_params(rdict,cdict,start_path="system"):
    out=[]
    for k in rdict:
        if k is None:
            continue
        e=rdict[k]
        if type(e)==dict:
            res=gen_restart_msg_params(e,cdict[k],None)
            if None in e:
                p=e[None]
                if type(p)==tuple:
                    #multiple sub node to add
                    for n in p:
                        for l in res:
                             out.append(n+"."+l)
                else:
                    for l in res:
                        out.append(p+("." if len(p)>0 else "")+l)
            else:#no renaming
                for l in res:
                    out.append(k+"."+l)
                
        else:
            path=k
            val=cdict[k]
            #we reached the leaf
            if type(e)==list:
                path=e[0]#Write method
            if type(val)==str:
                val=f"'{val}'"
            out.append(f"{path}={val}")
    if start_path is not None:
        #formating result for real output
        str_out=""
        for l in out:
            str_out+=f"param:{start_path}.{l}\n"
        return str_out
    else:
        return out
def expand_paths(paths,expansions):
    #expanding path from the left
    if type(paths)!=list:
        paths=[paths]
    if type(expansions)!=list:
        expansions=[expansions]
    out=[]
    for p in paths:
        for e in expansions:
            p_o=p
            if len(e)!=0:
                if len(p)!=0:
                    p_o=e+"."+p  
                else:
                    p_o=e
            out.append(p_o)
    return out
def expand_name(name,expansion):
    return (expansion+"." if len(expansion)>0 else "")+name
from .repro_params import ReproParam
class ReprodutionExplorer:
    #each parameter
    #-check each direction
    #-goes in the one lowering the metric
    #-stop when metric increase again
    #-proceed to next param
    def __init__(self,config_dict):
        self._config_dict=config_dict
        self._curr_explore_param=None
        self._last_metric=np.infty
        self._log_file=None
        self._reset_pick_token=False
        self.number_params()
        self.reset_pick_param()
    def log(self,stra):
        if self._log_file is None:
            self._log_file="repro-explo.log"
            with open(self._log_file,"w+") as f:
                f.write("LOGGING EXPLORATION:\n")
        with open(self._log_file,"a+") as f:
                f.write(stra)

            
    def _repro_params(self,rdict):
        out=[]
        for k in rdict:
            if k is None:
                continue
            e=rdict[k]
            #print(k)
            if type(e)==dict:
                res=self._repro_params(e)
                if None in e:
                    p=e[None]
                    if type(p)==tuple:
                        #multiple sub node to add
                        for l in res:
                            out.append([expand_paths(l[0],list(p))]+[expand_name(l[1],k)]+l[2:])
                    else:#renaming
                        for l in res:
                            out.append([expand_paths(l[0],[p])]+[expand_name(l[1],k)]+l[2:])
                else:#no renaming
                    for l in res:
                        out.append([expand_paths(l[0],[k])]+[expand_name(l[1],k)]+l[2:])

            else:
                #we reached the leaf
                if type(e)==list:#read write method (W,R)
                    out.append([[""],k,e[0],e[1],e[2]])#value type 
                else:
                    out.append([[""],k,k,k,e])#value type 
        return out    
    
    def number_params(self):
        #transform our dict into a param numbering
        self.repro_params=[]
        #each entry is a ReproParam
        tmp=self._repro_params(self._config_dict)
        i=0
        for p in tmp:
            name=p[1]
            paths=["system."+pa for pa in p[0]]
            W=p[2]
            R=p[3]
            ty=p[4]
            self.repro_params.append(ReproParam(self,i,name,paths,W,R,ty))
            i+=1
    def reset_pick_param(self):
        self._reset_pick_token=False
        for p in self.repro_params:
            p._stalled=False
            p._in_plateau=False
    def _valid_indices_list(self,prio=0,avoid_plateau=False):
        valid_ind_list=[i for i in range(0,len(self.repro_params)) 
            if self.repro_params[i].is_pickable(avoid_plateau=avoid_plateau) and self.repro_params[i]._prio>=prio]
        return valid_ind_list
    def _pick_param_in_ind_list(self,valid_ind_list):
        i=random.randint(0,len(valid_ind_list)-1)
        return valid_ind_list[i]
    def _pick_param(self,avoid_plateau=True):
        max_prio=max([p._prio for p in self.repro_params])
        prio=max_prio
        while prio>0:
            valid_ind_list=self._valid_indices_list(prio)
            if len(valid_ind_list)>0:
                return self._pick_param_in_ind_list(valid_ind_list)
            prio-=1
        valid_ind_list=self._valid_indices_list(0,avoid_plateau=True)
        if not avoid_plateau and len(valid_ind_list)==0:
            #adding plateau to the valid ind list
            valid_ind_list=self._valid_indices_list(0,avoid_plateau=False)
        if len(valid_ind_list)==0:
            return None
        return self._pick_param_in_ind_list(valid_ind_list)
    def pick_param(self):
        p=self._pick_param(avoid_plateau=True)
        if p is not None:
            return p
        #using token
        if self._reset_pick_token:
            self.reset_pick_param()
        #trying while including plateau
        return self._pick_param(avoid_plateau=False)
    def set_in_plateau(self,i):
        self.repro_params[i]._in_plateau=True
        self.log(f"{self.repro_params[i]} is in plateau\n")
    def set_stalled(self,i):
        self.repro_params[i]._stalled=True
        self.log(f"{self.repro_params[i]} is stalled\n")
    def explore_next(self,curr_metric=None):
        if curr_metric is not None:
            last_metric=self._last_metric
            self._last_metric=curr_metric
            self.log(f"comparing metric values new:{curr_metric}, prev:{last_metric}\n")
            #assessing last exploration
            if self._curr_explore_param is not None:
                i=self._curr_explore_param
                self.log(f"assessing exploration of {self.repro_params[i]}\n")
                reverting=self.repro_params[i].assess_exploration(curr_metric,last_metric)
                if reverting:
                    self.log("Exploration reverted\n")
                    #we are reverting last changes so metric should keep its old value
                    self._last_metric=last_metric
                    #if the current exploration dir is set to 0 the param is automatically set to stalled
                        
                else:
                    if curr_metric<last_metric:#only if strict progression
                        self._reset_pick_token=True
                        self.save_json("explorer.bu.json",metric=self._last_metric)
                        #self.reset_pick_param()#other param might need to be rechecked
                    else:#no strict progression but no revert -> plateau
                        pass
        else:
            if self._curr_explore_param is not None:
                i=self._curr_explore_param
                self.repro_params[i].revert()#revert unassessed exploration
                self.log(f"Unassessed Exploration reverted for {self.repro_params[i]}\n")

        #correspond to metric value associated withq current state
        self.save_json(metric=self._last_metric)
        #pick a new param to explore
        i=self.pick_param()
        if i is None:
            return False
        self.log(f"Now exploring {self.repro_params[i]}\n")
        self.repro_params[i].explore_next()
        while(not self.repro_params[i].valid_dir()):
            #changing dir(nothing to reverse if dir is invalid)
            self.log(f"Reversing dir {self.repro_params[i]}\n")
            self.repro_params[i].reverse_dir()
            if self.repro_params[i].valid_dir():
                self.repro_params[i].explore_next()
            if not self.repro_params[i].valid_dir():
                #no dir are valid
                self.set_stalled(i)
                i=self.pick_param()
                if i is None:
                    return False
                self.log(f"picking new param:{self.repro_params[i]}\n")
                self.repro_params[i].explore_next()
        self._curr_explore_param=i
        self.log(f"Simulation ready with {self.repro_params[i]}\n")
        return True
    def save_json(self,file="explorer.json",metric=None):
        saved_dict={"params":{},"reset_pick_token":False}
        for i in range(len(self.repro_params)):
            p=self.repro_params[i]
            saved_dict["params"][p.name]=p.to_dict()
        if metric is not None:
            saved_dict["metric_value"]=metric
        saved_dict["reset_pick_token"]=self._reset_pick_token
        with open(file,"w+") as f:  
            f.write(jsonyx.dumps(saved_dict,indent=2,indent_leaves=False))
    def load_json(self,file="explorer.json"):
        if not os.path.exists(file):
            return False
        with open(file,"r+") as f:
            saved_json=f.read()
            saved_dict=json.loads(saved_json)
            for in_p in saved_dict["params"]:
                for i in range(len(self.repro_params)):
                    p=self.repro_params[i]
                    if p.name==in_p:
                        p.from_dict(saved_dict["params"][in_p])
            self._reset_pick_token=saved_dict["reset_pick_token"]
            if "metric_value"in saved_dict:
                self._last_metric=saved_dict["metric_value"]
            self.log("load values from json\n")
            self.log_state()
            return True#
    def get_params_by_name(self,name):
        for i in range(len(self.repro_params)):
            p=self.repro_params[i]
            if p.name==name: 
                return p
        return None
    def metric_valid(self):
        return self._last_metric!=np.inf
    def log_state(self):
        for p in self.repro_params:
            self.log(f"{str(p)}\n")
        self.log(f"last_metric:{self._last_metric}\n")
    def extract_simvalues(self,gemapi:Gem5ScenarioAPI):
        self.log("extracting values\n")
        for p in self.repro_params:
            v=gemapi.get_gem5_info(p.read_path())
            p.set_value(v)
            self.log(f"{str(p)}\n")
    def remove_invalid_params(self):
        to_remove=[]
        for p in self.repro_params:
            if "has no attribute" in p._value:
                to_remove.append(p)
        for p in to_remove:
            self.repro_params.remove(p)
    def export_simvalues_and_restart(self,gemapi:Gem5ScenarioAPI,from_cpt:str):
        restart_msg=""
        for p in self.repro_params:
            val=p.get_value()
            pws=p.write_paths()
            for pw in pws:
                restart_msg+=f"param:{pw}='{val}'\n"
        gemapi.run_restart(restart_msg,from_cpt)