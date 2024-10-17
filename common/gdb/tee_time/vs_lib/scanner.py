
import json
import numpy as np
from itertools import chain, combinations
from collections.abc import Iterable 
from .kep import KEP
import re
import math

class DynamicVScan:
    def set_addr_printer(self,f):
        self.addr_printer_f=f
    def addr_print(self,addr):
        if hasattr(self,"addr_printer_f"):
            return self.addr_printer_f(addr)
        else:
            return addr
    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, 
            sort_keys=True, indent=4)
    def save_to_file(self,filename):
        with open(filename, 'w') as f:
            f.write(self.toJSON())
    def save_dump(self,name,blocks):
        self.point_list.append(blocks)
    def setAssoc(self,v):
        self.way_count=v
    def setSetCount(self,v):
        self.index_size=v
    def isNone(self,name):
        return name in self.none_labels
    def noneKEPs(self):
        return self.none_labels
    def __init__(self):
        self.index_size=0
        self.way_count=0
        self.score_dict={}
        self.score_value={"none":1,"kep":1,"conflict":1}
        self.best_addr={"None":{}}
        self.none_labels=["None"]
        self.point_list=[]
        self.attack_addr=[]
        self.attack_full_hit={}
        self.kep_count={"None":0}
        self.hit_count={"None":{}}
        self.hit_count_muted_conflict={"None":{}}
        self._full_dump_file=""
        self.report_count={
            "score":800,
            "addr":30,
            "sets":800,
            "noise":400,
            "noise_addr":0,
        }
    def full_dump_file(self,file):
        self._full_dump_file=file
    #def write_dump_file(self,addr,):
    #    if(self._full_dump_file!=""):
    #        with open(self._full_dump_file,"+a") as f:
    #            f.write(block)
    def register_attack_addr(self, addr_list:list):
        for a in addr_list:
            if not a in self.attack_addr:
                print("Vscan: adding ",a,"to ignore list")
                self.attack_addr.append(a)
    def register_kep(self,kep):
        if kep in self.kep_list(True):
            return
        print("registering label",kep)
        if not self.isNone(kep):
            self.best_addr[kep]={}
            self.hit_count[kep]={}
            self.hit_count_muted_conflict[kep]={}
            self.kep_count[kep]=0
        #filling with 0
        for none_kep in self.noneKEPs():
            for kds in self.hit_count[none_kep].keys():
                self.hit_count[kep][kds]=0
                self.best_addr[kep][kds]={}
                self.hit_count_muted_conflict[kep][kds]=0
    def register_none(self,name):
        print("registering new none label",name)
        if not self.isNone(name):
            self.none_labels.append(name)
            self.best_addr[name]={}
            self.hit_count[name]={}
            self.hit_count_muted_conflict[name]={}
            self.kep_count[name]=0
    def hit(self,name,l):
        return self.hit_count[name][l]
    def kep_list(self,include_none=False):
        l=[a for a in self.hit_count.keys() if not self.isNone(a) or include_none]
        l.sort()
        return l
    def sets_for_kep(self,kep):
        return self.hit_count[kep].keys()
    def score(self,kep,kds):
        val=0
        h=self.hit_count
        l=self.kep_count
        w=self.score_value
        kep_list=self.hit_count.keys()
        for kep_n in kep_list:
            kds_list=self.hit_count[kep_n].keys()
            if kds in kds_list:
                if h[kep_n][kds]!=0:
                    if self.isNone(kep_n):
                        val-=w["none"]*h[kep_n][kds]/l[kep_n]
                    elif kep_n==kep:
                        val+=w["kep"]*h[kep_n][kds]/l[kep_n]
                    else:
                        val-=w["conflict"]*(h[kep_n][kds]/l[kep_n])/(len(kep_list)-1)
                        pass
        if type(val)==complex:
            if w["none"].imag!=0 or w["kep"].imag!=0 or w["conflict"].imag!=0:
                val=abs(val)
            else:
                val=val.real
        return val
    def increase_hit_count(self,kep,kds,ignore_conflict):
        if kds not in self.hit_count[kep].keys():
            self.hit_count[kep][kds]=1
            self.hit_count_muted_conflict[kep][kds]=int(ignore_conflict)
        else:
            self.hit_count[kep][kds]+=1
            self.hit_count_muted_conflict[kep][kds]+=int(ignore_conflict)
        for kep_i in self.hit_count.keys():
            if not kds in self.hit_count[kep_i].keys():
                self.hit_count[kep_i][kds]=0
                self.hit_count_muted_conflict[kep_i][kds]=0
        
        
        
        
    def update_best_address(self,kep,kds,addr): 
        #counting address for the designated kep (even None)
        if not kds in self.best_addr[kep].keys(): 
            self.best_addr[kep][kds]={}#adding the lacking set
        if not addr in self.best_addr[kep][kds].keys():
            self.best_addr[kep][kds][addr]=1
        else:
            self.best_addr[kep][kds][addr]+=1
            
        #adding the address to other names 
        for kep_i in self.best_addr.keys():
            if not kds in self.best_addr[kep_i].keys(): 
                self.best_addr[kep_i][kds]={}#adding the lacking set
            if not addr in self.best_addr[kep_i][kds].keys():
                self.best_addr[kep_i][kds][addr]=0
    def add_dump_info(self,dump):
        """
        dump is a list of [paddr,set,way]
        """
        for b in dump:
            self.index_size=int(b[1],16)if int(b[1],16)>self.index_size else self.index_size 
            self.way_count=int(b[2],16)if int(b[2],16)>self.way_count else self.way_count 
    def add_cache_block_dump(self,kep:str,block:list,ignore_conflict=False):
        """add a block dump to the dictionary
            Don't use this function please
        Args:
            name (str): "name of the point" (None is a special point)
            block (list): list of tupple (Addr, set,way)
        """
        self.save_dump(kep,block.copy())
        hit_set=[]
        primed_set={}
        self.register_kep(kep)
        self.kep_count[kep]+=1
        for b in block:
            self.index_size=int(b[1],16)if int(b[1],16)>self.index_size else self.index_size 
            self.way_count=int(b[2],16)if int(b[2],16)>self.way_count else self.way_count 
            self.update_best_address(kep,b[1],b[0])
            #counting each   
            if b[0] in self.attack_addr:
                if b[0] not in primed_set.keys():
                    primed_set[b[0]]=0
                primed_set[b[0]]+=1
                continue #ignoring attack addresses (address that are from the prime set)set only once even if in multiple way
            if b[1] not in hit_set:
                self.increase_hit_count(kep,b[1],ignore_conflict)
                hit_set.append(b[1])
        
        #counting the fact that the prime set is complete as 
        #a hit for all name that are not None
        #if name != "None":
        #    for s in primed_set.keys():
        #        if primed_set[s]==self.way_count:
        #            if s not in hit_set:
        #               self.increase_hit_count(name,s,ignore_conflict)
        #               hit_set.append(b[1])
        #               if s not in self.attack_full_hit.keys():
        #                   self.attack_full_hit[s]=0
        #               self.attack_full_hit[s]+=1
    def add_kep_state_list(self,kep,state_addr_list:list,ignore_conflict=False):
        """
        Register a new KEP event from class *name*
        state_addr_list is a list of [state,[addr0,addr1,...]]
        where state is a individual detectable state
        and addr0,addr1 is a list of addr that caused that state
        """
        self.register_kep(kep)
        self.kep_count[kep]+=1
        for kds,addrs in state_addr_list:
            self.add_kep_individual_state(kep,kds,addrs,ignore_conflict)
    
    def add_kep_individual_state(self,kep:str,kds,addrs:list,ignore_conflict=False):
        self.register_kep(kep)
        for a in addrs:
            self.update_best_address(kep,kds,a)
        self.increase_hit_count(kep,kds,ignore_conflict)
    def generate_score_ranking(self,kep):
        score_table={kds: self.score(kep,kds) for kds in self.hit_count[kep].keys()}
        return {k: v for k, v in sorted(score_table.items(), key=lambda item: item[1],reverse=True)}
    def sort_hit_count(self,kep):
        d_in={}
        if type(kep) in [list,tuple]:
            for k in kep:
                for kds in self.hit_count[k]:
                    if kds in d_in:
                        d_in[kds]+=self.hit_count[k][kds]
                    else:
                        d_in[kds]=self.hit_count[k][kds]
        else:
            d_in=self.hit_count[kep]
        d={k: v for k, v in sorted(d_in.items(), key=lambda item: item[1],reverse=True)}
        if type(kep) in [list,tuple]:
            return d
        self.hit_count[kep]=d
        return d
    def _addr_dict_hit_sorter(self,d_in):
        #prefer addresses from secure space over unsecure adresses
        d={k: v for k, v in sorted(d_in.items(), key=lambda item: (item[1]*10+(1 if item[0].s() else 0)),reverse=True)}
        return d
    def sort_addr_for_kds(self,kep_list,kds):
        d_in={}
        if type(kep_list) in [list,tuple]:
            for kep in kep_list:
                #$s$ is in best addr for name $n$
                if kds in self.best_addr[kep]:
                    for addr in self.best_addr[kep][kds]:
                        if addr in d_in:
                            d_in[addr]+=self.best_addr[kep][kds][addr]
                        else:
                            d_in[addr]=self.best_addr[kep][kds][addr]
        else:
            kep=kep_list
            if not kds in self.best_addr[kep].keys():
                print("no addr from", kep,"for set",kds)
                return {}
            d_in=self.best_addr[kep][kds]

        d=self._addr_dict_hit_sorter(d_in)
        if not type(kep) in [list,tuple]:
            self.best_addr[kep][kds]=d
        return d
    def total_kep_count(self,kep_list):
        tot=0
        for kep in kep_list:
            tot+=self.kep_count[kep]
        return tot
    def print_top_score(self,kep_N=1,kds_N=3,noise_N=3):
        print("Top Score:")
        for kep in self.kep_list():
            l=list(self.generate_score_ranking(kep).items())
            hit_rank=self.sort_hit_count(kep)
            kep_count=self.kep_count[kep]
            best_addr_d={}
            for s in l[0:kep_N]:
                kds=s[0]
                best_addr_d[kds]=self.sort_addr_for_kds(kep,kds)
            for i in range(len(l[0:kep_N])):
                kds=l[i][0]
                best_addr=list(best_addr_d[kds])
                if len(best_addr)>0:
                    best_addr=self.addr_print(best_addr[0])
                else:
                    best_addr=None
                print(kep,"(",i,")",":",
                l[i],
                hit_rank[kds],"/",kep_count,
                best_addr
                )
        print("Top KDS:")   
        for kep in self.kep_list():
            hit_rank=self.sort_hit_count(kep)
            hit_rank_l=list(hit_rank.items())
            for i in range(min(kds_N,len(hit_rank))):
                print(kep,"(",i,")",":",hit_rank_l[i])
        print(f"Noise ({self.noneKEPs()}):")
        noise_d=self.sort_hit_count(self.noneKEPs())
        l=list(noise_d.keys())
        noise_addr_s={}
        for kds in l[0:noise_N]:
            noise_addr_s[kds]=self.sort_addr_for_kds(self.noneKEPs(),kds)
        noisy_kds=list(noise_d.items())[0:noise_N]
        least_noisy_kds=list(noise_d.items())[-noise_N:]
        lab_c_d={none_kep:self.kep_count[none_kep] for none_kep in self.noneKEPs()}
        print(f"Noisy KDS ({lab_c_d})",noisy_kds)
        noisy_addr_list=[list(noise_addr_s[s[0]].items()) for s in noisy_kds]
        print("\t",[l[0] for l in noisy_addr_list if len(l)>0])
        print("lest noisy:",least_noisy_kds)
        print("attack full hit :",self.attack_full_hit)
    def export_info(self,stream,kep_N,addr_n,kds_N=4,noisy_n=4,noisy_addr_n=2):
        #SYnthetic ranking
        stream.write(f"Synthetic Score ranking:\n")
        for kep in self.kep_list():
            l=list(self.generate_score_ranking(kep).items())
            hit_rank=self.sort_hit_count(kep)
            kep_count=self.kep_count[kep]
            if len(l)>1:
                kds=l[0][0]
                best_addr_d=self.sort_addr_for_kds(kep,kds)

                best_addr=list(best_addr_d)
                if len(best_addr)>0:
                    best_addr=self.addr_print(best_addr[0])
                else:
                    best_addr=None
                stream.write(f"{kep}(top):{kds} {hit_rank[kds]}/{kep_count} {best_addr}\n")
            
        #all rankings
        stream.write("Victim scan info\n")
        stream.write(f"score value:{self.score_value}\n")
        stream.write(f"All Score ranking:\n")
        def l_bound_or_max(n,l:list):
            return min(n if n>0 else len(l),len(l))

        for kep in self.kep_list():
            self.sort_hit_count(kep)
            l_hitcount=list(self.hit_count[kep].items())
            total=self.kep_count[kep]
            stream.write(
                f">>>>{kep}->max_hit:{l_hitcount[0] if len(l_hitcount)>0 else None} total:{total}\n")
            l=list(self.generate_score_ranking(kep).items())
           
            for i in range(0,l_bound_or_max(kep_N,l)):
                s=l[i]
                score=s[1]
                kds=s[0]
                hit_count=self.hit_count[kep][kds]
                addr_list=list(self.sort_addr_for_kds(kep,kds).items())
                stream.write(f"({i+1}):{kds}\n")
                stream.write(f"\t score:{score}\n")
                stream.write(f"\t hit_count:{hit_count}\n")
                stream.write(f"\t top_addr:\n")
                
                for j in range(l_bound_or_max(addr_n,addr_list)):
                    addr=addr_list[j][0]
                    hit=addr_list[j][1]
                    stream.write(f"\t\t{j+1}@{hit}={self.addr_print(addr)}\n")
           
            stream.write(f"KDS hit rannking:\n")
            for i in range(0,l_bound_or_max(kds_N,l_hitcount)):
                s=l_hitcount[i]
                hit_total=s[1]
                kds=s[0]
                if hit_total==0:
                    #skipping if empty
                    continue
                addr_list=list(self.sort_addr_for_kds(kep,kds).items())
                stream.write(f"({i+1}):{kds}\n")
                stream.write(f"\t hit_count:{hit_total}\n")
                stream.write(f"\t top_addr:\n")
                for j in range(l_bound_or_max(addr_n,addr_list)):
                    addr=addr_list[j][0]
                    hit=addr_list[j][1]
                    if hit>0:
                        stream.write(f"\t\t{j+1}@{hit}={self.addr_print(addr)}\n")
        stream.write("\n")
        #Noisy set info:
        lab_c_d={n:self.kep_count[n] for n in self.noneKEPs()}
        stream.write(f"Noisy KDS ({lab_c_d}):\n")
        noisy_kds=list(self.sort_hit_count(self.noneKEPs()).items())
        for i in range(l_bound_or_max(noisy_n,noisy_kds)):
            s=noisy_kds[i]
            hit_total=s[1]
            kds=s[0]
            if hit_total==0:
                #Skiping if empty
                continue
            best_a=self.sort_addr_for_kds(self.noneKEPs(),kds)
            best_a=list(best_a.items())
            stream.write(f"\t<{i}>:{kds}:{hit_total}:\n")
            for j in range(l_bound_or_max(noisy_addr_n,best_a)):
                    addr=best_a[j][0]
                    hit=best_a[j][1]
                    if hit>0:
                        stream.write(f"\t\t{j+1}@{hit}={self.addr_print(addr)}\n")
        return stream
                
    def export_top_states(self):
        out=[]
        try:
            for k in self.kep_list():
                top=list(self.generate_score_ranking(k).items())[0]
                out.append(top[0])
        except:
            pass
        return out
    def kds_summary(self,stream):
        kds_dict={}#key: kds values:[[list of kep], dict of addr]
        for kep in self.kep_list():
            l=list(self.generate_score_ranking(kep).items())
            if len(l)==0:
                continue
            kds=l[0][0]
            addr_list=self.best_addr[kep][kds].items()
            if not kds in kds_dict:
                kds_dict[kds]=([], {})
            kds_dict[kds][0].append(kep)
            addr_dict=kds_dict[kds][1]
            for addr,count in addr_list:
                if not addr in addr_dict:
                    addr_dict[addr]=0
                addr_dict[addr]+=count
        
        for kds in kds_dict:
            kep_list=kds_dict[kds][0]
            addr_dict=kds_dict[kds][1]
            c=sum([self.hit_count[kep][kds] for kep in kep_list])
            stream.write(f'-KDS: "{kds}" ({kds.__config__()}) :\n')
            
            stream.write(f"\tKEP(count:{c}):")
            for kep in kep_list:
                stream.write(f' "{kep}",')
            stream.write("\n")
            d=self._addr_dict_hit_sorter(addr_dict)
            a,c=next(iter(d.items()))
            stream.write(f"\tAddr(count:{c}): {str(a)} >> {self.addr_print(a)}\n")
        return
    def export_top_victims(self):
        out=[]
        try:
            for kep in self.kep_list():
                top=list(self.generate_score_ranking(kep).items())[0]
                self.sort_addr_for_kds(kep,top[0])
                out.append(list(self.best_addr[kep][top[0]].keys())[0])
        except:
            pass
        return [str(a) for a in out]
    
    def save_report(self,filename,addons_text,label_csv):
        print("saving report to",filename)
        with open(filename, "w") as f:
            self.export_info(f,
                self.report_count["score"],
                self.report_count["addr"],
                self.report_count["sets"],
                self.report_count["noise"],
                self.report_count["noise_addr"])
            f.write("\n\n******KDS SUMMARY******\n")
            self.kds_summary(f)
            f.write("\n\n*******ADDONS INFO*****\n")
            f.write(addons_text)
            f.write("\n\n*******TOP VICTIMS*****\n")
            f.write(f"top_victims={self.export_top_victims()}\n")
            f.write(f"detectable_states={self.export_top_states()}\n")
            f.write("\n*********LABEL CSV********\n")
            with open(label_csv) as f_lab:
              f.write(f_lab.read())
    #def registerLabels(self,li:list[Label]):
    #    tain_list = [l for l in li if l.isTainting()]
    #    for l in li:
    #        if l.isLabel():
    #            self.register_name(self.)
    class KDS_configuration:
     
      def __init__(self,kds,config_id,keps,addr,detail):
         self.kds=[kds]
         self.keps=keps
         self.addr=addr
         self.addr_detail=detail
         self.config_id=config_id
      def __iconcat__(self,other):#+=
          if self.config_id==other.config_id:
            self.kds+=other.kds
            self.keps+=other.kep
      def __str__(self):
        return f"{self.kds}({self.config_id}):{self.addr}"
    @classmethod
    def extract_kds_from_report(cls,report_path):
        #return a dict with key as KDS and values as configuraiont

        out={}
        in_kds_summary_section=False
        pending_kds={}
        with open(report_path) as f:
            for l in f.readlines():
                #finding KDS summary
                m=re.search(r"^\*+",l)
                if m:
                    in_kds_summary_section=False
                m=re.search(r"^\*+KDS SUMMARY\*+",l)
                if m:
                    in_kds_summary_section=True
                if in_kds_summary_section:
                    m=re.search(r'^-KDS: "(.+)" \((.+)\)',l)
                    if m:
                        #print("found (KDS)")
                        pending_kds["kds"]=m.group(1)
                        pending_kds["id"]=m.group(2)
                    m=re.search(r"KEP\(.+\): (.+)$",l)
                    if m:
                        #print("found (KEP)")
                        pending_kds["keps"]=m.group(1)
                    m=re.search(r"Addr\(.+\): (0x[a-fA-F\d]+) >> (.+)$",l)
                    if m:
                        addr=m.group(1)
                        detail=m.group(2)
                        kds=pending_kds["kds"]
                        keps=pending_kds["keps"]
                        id=pending_kds["id"]
                        conf=cls.KDS_configuration(
                            kds,id,keps,addr,detail
                        )
                        print("KDS found:",str(conf))
                        if id in out:
                            out[id]+=conf
                        else:
                            out[id]=conf
                        
                        pending_kds={}
            if len(out)==0:#not found falling back to old method
                attack_victims=[]
                KD_states=[]
                for l in f.readlines():
                    m=re.search("top_victims=(.+)",l)
                    if m:
                        top_victims=re.sub("\'|\[|\]| ","",str(m.group(1))).split(',')
                        attack_victims=" ".join(top_victims)
                    m=re.search("detectable_states=(.+)",l)
                    if m:
                        st=str(m.group(1))[1:-1]
                        KD_states=re.split(r',\s*(?=[^)]*(?:\(|$))', st) 
                for i in range(len(KD_states)):
                    addr=attack_victims[i]
                    kds=KD_states[i]
                    id=kds
                    out[kds]=cls.KDS_configuration(
                            kds,id,"",addr,""
                        )
        return out
            
        