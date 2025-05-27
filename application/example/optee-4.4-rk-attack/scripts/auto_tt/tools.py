import re
import numpy as np
import random
class Gem5ScenarioAPI():
    def run_next(self,msg:str):
        return
    def run_restart(self,msg:str):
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
        self.number_params()
    def log(self,stra):
        if self._log_file is None:
            self._log_file="repro-explo.log"
            with open(self._log_file,"w+") as f:
                f.write("LOGGING EXPLORATION:\n")
        with open(self._log_file,"a+") as f:
                f.write(stra)
    class ReproParam:
        def __init__(self,explorer,name,paths:list,accessW, accessR,value_type):
            self.paths=paths
            self.name=name
            self.accessW=accessW
            self.accessR=accessR
            self.value_type=value_type
            self._value=None
            self._curr_explore_dir=0
            self.explorer=explorer
        def __str__(self) -> str:
            return f"{self.name}={self._value}"
        def __repr__(self):
            return str(self)
        def read_path(self):
            added="."+self.accessR if len(self.accessR)>0 else ""
            out_path=self.paths[0]+added
            return fix_param_path(out_path)
        def write_paths(self):
            added="."+self.accessW  if len(self.accessW)>0 else ""
            return [p+added for p in self.paths]
        def set_value(self,v):
            self._value=v
        def get_value(self):
            return self._value
        def _inc_dec_int(self,dir):
            self._value=int(self._value)
            self._value=self._value+dir
            if self._value>=self.value_type[1]:
                self._value=self.value_type[1]
            if self._value<=self.value_type[0]:
                    self._value=self.value_type[0]
        def _inc_dec_decode(self,dir):
             if self.value_type[2]=="MHZ":
                self._inc_dec_suffix(dir,"MHz")
             elif self.value_type[2]=="ns":
                 self._inc_dec_suffix(dir,"ns")
        def _inc_dec_suffix(self,dir,suff):
            m=re.match(f"^(\d+){suff}",str(self._value))
            value_nosuff=int(m.group(1))
            value_nosuff+=dir
            if value_nosuff<=self.value_type[0]:
                value_nosuff=self.value_type[0]
            if value_nosuff>=self.value_type[1]:
                value_nosuff=self.value_type[1]
            self._value=f"{value_nosuff}{suff}"
        def increase(self):
            self.explorer.log(f"increasing {self}\n")
            if len(self.value_type)==2:
                #integer bound
                self._inc_dec_int(+1)
            elif len(self.value_type)==3:
                self._inc_dec_decode(+1)
        def decrease(self):
            self.explorer.log(f"decreasing {self}\n")
            if len(self.value_type)==2:
                #integer bound
                self._inc_dec_int(-1)
            elif len(self.value_type)==3:
                self._inc_dec_decode(-1)
        def assess_exploration(self,new_met,old_met):
            dir=self._curr_explore_dir
            if dir==0:#exploration successfull
                return False #no change to revert
            _reverting_change=False
            if new_met<old_met:#progressing
                dir+=dir/abs(dir)
                #continue in the same direction
            else:#regression
                #reverting last update
                _reverting_change=True
                if dir>0:
                    self.decrease()
                elif dir<0:
                    self.increase()
                if dir<0:
                    #changing dir
                    dir=+1
                elif dir>0:
                    #stoping 
                    dir=0    
            self._curr_explore_dir=dir
            return _reverting_change
            
        def explore_next(self,):
            """Update value according to current explore direction
            """
            dir=self._curr_explore_dir
            if dir==0:
               dir=-1#chosing first dir
            if dir>0:
                self.increase()
            elif dir<0:
                self.decrease()
            self._curr_explore_dir=dir
            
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
        for p in tmp:
            name=p[1]
            paths=["system."+pa for pa in p[0]]
            W=p[2]
            R=p[3]
            ty=p[4]
            self.repro_params.append(ReprodutionExplorer.ReproParam(self,name,paths,W,R,ty))
        
    def explore_next(self,curr_metric):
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
        #pick a new param to explore
        i=random.randint(0,len(self.repro_params)-1)
        self.log(f"Now exploring {self.repro_params[i]}\n")
        self.repro_params[i].explore_next()
        self._curr_explore_param=i
        return True
    def extract_simvalues(self,gemapi:Gem5ScenarioAPI):
        self.log("extracting values\n")
        for p in self.repro_params:
            v=gemapi.get_gem5_info(p.read_path())
            p.set_value(v)
            self.log(f"{str(p)}\n")
    def export_simvalues_and_restart(self,gemapi:Gem5ScenarioAPI):
        restart_msg=""
        for p in self.repro_params:
            val=p.get_value()
            pws=p.write_paths()
            for pw in pws:
                restart_msg+=f"param:{pw}='{val}'\n"
        gemapi.run_restart(restart_msg)