
import json
import numpy as np
from itertools import chain, combinations
from .kep import KEP
import re
class CacheBloc:
    def __init__(self,addr,_set):
        self.addr=addr
        self.set=_set
        self.iter=1
    def incr(self,count=1):
        self.iter+=count
    def __eq__(self,other):
        return str(self.addr)==str(other)
    def __lt__(self,other):
        return self.iter<other.iter
    def __gt__(self,other):
        return self.iter>other.iter
    def __str__(self):
        return str(self.addr)
    def __int__(self):
        return self.iter
    def __add__(self,other):
        return int(self)+int(other)
    def __radd__(self,other):
        return int(self)+int(other)
    def secure(self):
        return self.addr[0:3]=="0x6"
    def __repr__(self):
        return f"{self.addr}:{self.iter}"
    def hit(self,c):
        if hasattr(c,"set"):
            return self.set==c.set
        else: 
            return self.set==c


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
    def __init__(self):
        self.index_size=0
        self.way_count=0
        self.score_dict={}
        self.score_value={"none":1,"kep":2,"conflict":1}
        self.best_addr={"None":{}}
        self.point_list=[]
        self.attack_addr=[]
        self.attack_full_hit={}
        self.label_count={"None":0}
        self.hit_count={"None":{}}
        self.hit_count_muted_conflict={"None":{}}
        self._full_dump_file=""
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
    def register_name(self,name):
        if name in self.label_list(True):
            return
        print("registering label",name)
        if name !="None":
            self.best_addr[name]={}
            self.hit_count[name]={}
            self.hit_count_muted_conflict[name]={}
            self.label_count[name]=0
        #filling with 0
        for s in self.hit_count["None"].keys():
            self.hit_count[name][s]=0
            self.best_addr[name][s]={}
            self.hit_count_muted_conflict[name][s]=0
    def hit(self,name,l):
        return self.hit_count[name][l]
    def label_list(self,include_none=False):
        return [a for a in self.hit_count.keys() if a!="None" or include_none]
    def sets_for_label(self,name):
        return self.hit_count[name].keys()
    def score(self,name,s):
        val=0
        h=self.hit_count
        l=self.label_count
        w=self.score_value
        labels=self.hit_count.keys()
        for n in self.hit_count.keys():
            sets=self.hit_count[n].keys()
            if s in self.hit_count[n].keys():
                if h[n][s]!=0:
                    if n =="None":
                        val-=w["none"]*h[n][s]/l[n]
                    elif n==name:
                        val+=w["kep"]*h[n][s]/l[n]
                    else:
                        val-=w["conflict"]*(h[n][s]/l[n])/(len(labels)-1)
                        pass
        return val
    def increase_hit_count(self,name,s,ignore_conflict):
        if s not in self.hit_count[name].keys():
            self.hit_count[name][s]=1
            self.hit_count_muted_conflict[name][s]=int(ignore_conflict)
        else:
            self.hit_count[name][s]+=1
            self.hit_count_muted_conflict[name][s]+=int(ignore_conflict)
        for k in self.hit_count.keys():
            if not s in self.hit_count[k].keys():
                self.hit_count[k][s]=0
                self.hit_count_muted_conflict[k][s]=0
        
        
        
        
    def update_best_address(self,name,s,addr): 
        #counting address for the designated name (even None)
        if not s in self.best_addr[name].keys(): 
            self.best_addr[name][s]={}#adding the lacking set
        if not addr in self.best_addr[name][s].keys():
            self.best_addr[name][s][addr]=1
        else:
            self.best_addr[name][s][addr]+=1
        #adding the address to other names 
        for k in self.best_addr.keys():
            if not s in self.best_addr[k].keys(): 
                self.best_addr[k][s]={}#adding the lacking set
            if not addr in self.best_addr[k][s].keys():
                self.best_addr[k][s][addr]=0
    def add_dump_info(self,dump):
        """
        dump is a list of [paddr,set,way]
        """
        for b in dump:
            self.index_size=int(b[1],16)if int(b[1],16)>self.index_size else self.index_size 
            self.way_count=int(b[2],16)if int(b[2],16)>self.way_count else self.way_count 
    def add_cache_block_dump(self,name:str,block:list,ignore_conflict=False):
        """add a block dump to the dictionary
            Don't use this function please
        Args:
            name (str): "name of the point" (None is a special point)
            block (list): list of tupple (Addr, set,way)
        """
        self.save_dump(name,block.copy())
        hit_set=[]
        primed_set={}
        self.register_name(name)
        self.label_count[name]+=1
        for b in block:
            self.index_size=int(b[1],16)if int(b[1],16)>self.index_size else self.index_size 
            self.way_count=int(b[2],16)if int(b[2],16)>self.way_count else self.way_count 
            self.update_best_address(name,b[1],b[0])
            #counting each   
            if b[0] in self.attack_addr:
                if b[0] not in primed_set.keys():
                    primed_set[b[0]]=0
                primed_set[b[0]]+=1
                continue #ignoring attack addresses (address that are from the prime set)set only once even if in multiple way
            if b[1] not in hit_set:
                self.increase_hit_count(name,b[1],ignore_conflict)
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
    def add_kep_state_list(self,name,state_addr_list:list,ignore_conflict=False):
        """
        Register a new KEP event from class *name*
        state_addr_list is a list of [state,[addr0,addr1,...]]
        where state is a individual detectable state
        and addr0,addr1 is a list of addr that caused that state
        """
        self.register_name(name)
        self.label_count[name]+=1
        for e in state_addr_list:
            self.add_kep_individual_state(name,e[0],e[1],ignore_conflict)
    
    def add_kep_individual_state(self,name:str,state,addrs:list,ignore_conflict=False):
        self.register_name(name)
        for a in addrs:
            self.update_best_address(name,state,a)
        self.increase_hit_count(name,state,ignore_conflict)
    def generate_score_ranking(self,name):
        score_table={k: self.score(name,k) for k in self.hit_count[name].keys()}
        return {k: v for k, v in sorted(score_table.items(), key=lambda item: item[1],reverse=True)}
    def sort_hit_count(self,name):
            self.hit_count[name]={k: v for k, v in sorted(self.hit_count[name].items(), key=lambda item: item[1],reverse=True)}
    def sort_addr_for_set(self,name,s):
        if s in self.best_addr[name].keys():
            #prefer addresses from secure space over unsecure adresses
            self.best_addr[name][s]={k: v for k, v in sorted(self.best_addr[name][s].items(), key=lambda item: (item[1]*10+(1 if item[0][0:3]=="0x6" else 0)),reverse=True)}
        else:
            print("no addr from", name,"for set",s)
    def print_top_score(self,n=1,top_setn=3,m=3):
        print("Top Score:")
        for k in self.label_list():
            l=list(self.generate_score_ranking(k).items())
            self.sort_hit_count(k)
            for s in l[0:n]:
                self.sort_addr_for_set(k,s[0])
            for i in range(len(l[0:n])):
                best_addr=list(self.best_addr[k][l[i][0]].keys())
                if len(best_addr)>0:
                    best_addr=self.addr_print(best_addr[0])
                else:
                    best_addr=None
                print(k,"(",i,")",":",
                l[i],
                self.hit_count[k][l[i][0]],"/",self.label_count[k],
                best_addr
                )
        print("Top Set:")   
        for k in self.label_list():
            for i in range(min(top_setn,len(self.hit_count[k]))):
                print(k,"(",i,")",":",list(self.hit_count[k].items())[i])
        print("Noise (None):")
        self.sort_hit_count("None")
        l=list(self.hit_count["None"].keys())
        for s in l[0:m]:
            self.sort_addr_for_set("None",s)
        noisy_set=list(self.hit_count["None"].items())[0:m]
        least_noisy_set=list(self.hit_count["None"].items())[-m:]
        print("noisy sets:",noisy_set)
        print("\t",[list(self.best_addr["None"][s[0]].items())[0] for s in noisy_set])
        print("lest noisy:",least_noisy_set)
        print("attack full hit :",self.attack_full_hit)
    def export_info(self,n,addr_n,top_setn=4):
        header=""
        header+="victim scan info\n"
        header+=f"score value:{self.score_value}\n"
        header+=f"Score ranking:\n"
        def l_bound_or_max(n,l:list):
            return min(n if n>0 else len(l),len(l))

        for k in self.label_list():
            self.sort_hit_count(k)
            header+=f">>>>{k}->max_hit:{list(self.hit_count[k].items())[0]}\n"
            l=list(self.generate_score_ranking(k).items())
            
            for i in range(0,l_bound_or_max(n,l)):
                s=l[i]
                self.sort_addr_for_set(k,s[0])
                header+=f"({i+1}):{s[0]}\n"
                header+=f"\t score:{s[1]}:{self.score(k,s[0])}\n"
                header+=f"\t hit_count:{self.hit_count[k][s[0]]}\n"
                header+=f"\t top_addr:\n"
                addr_list=list(self.best_addr[k][s[0]].items())
                for j in range(l_bound_or_max(addr_n,addr_list)):
                    addr=addr_list[j][0]
                    hit=addr_list[j][1]
                    header+=f"\t\t{j+1}@{hit}={self.addr_print(addr)}\n"
            l=list(self.hit_count[k].items())
            header+=f"Set ranking:\n"
            for i in range(0,l_bound_or_max(top_setn,l)):
                s=l[i]
                self.sort_addr_for_set(k,s[0])
                header+=f"({i+1}):{s[0]}\n"
                header+=f"\t hit_count:{self.hit_count[k][s[0]]}\n"
                header+=f"\t top_addr:\n"
                addr_list=list(self.best_addr[k][s[0]].items())
                for j in range(l_bound_or_max(addr_n,addr_list)):
                    addr=addr_list[j][0]
                    hit=addr_list[j][1]
                    header+=f"\t\t{j+1}@{hit}={self.addr_print(addr)}\n"
        header+="\n"
        #Noisy set info:
        set_per_line=10
        header+="Noisy sets:"
        self.sort_hit_count("None")
        noisy_set=list(self.hit_count["None"].items())
        for i in range(len(noisy_set)):
            s=noisy_set[i]
            self.sort_addr_for_set("None",s[0])
            if(i%10==0):
                header+="\n"
            best_a=list(self.best_addr["None"][s[0]].items())[0][0]
            header+=f"{s}:{best_a}, "
        return header
                
            
                
    def export_top_victims(self):
        out=[]
        try:
            for k in self.label_list():
                top=list(self.generate_score_ranking(k).items())[0]
                self.sort_addr_for_set(k,top[0])
                out.append(list(self.best_addr[k][top[0]].keys())[0])
        except:
            pass
        return out
    
    def save_report(self,filename,addons_text,label_csv):
        with open(filename, "w") as f:
            info=self.export_info(30,30,30)
            f.write(info)
            f.write("\n\n*******ADDONS INFO*****\n")
            f.write(addons_text)
            f.write("\n\n*******TOP VICTIMS*****\n")
            f.write(f"top_victims={self.export_top_victims()}")
            f.write("\n\n*********LABEL CSV********\n")
            with open(label_csv) as f_lab:
              f.write(f_lab.read())
    #def registerLabels(self,li:list[Label]):
    #    tain_list = [l for l in li if l.isTainting()]
    #    for l in li:
    #        if l.isLabel():
    #            self.register_name(self.)
if __name__ == "__main__":
    #test class
    FOLDER_SOURCE="m5out/victim-scan-a2"
    
    scan=DynamicVScan()
    scan.register_name("montmul")
    scan.register_name("wnd_entry")
    scan.register_name("wnd_exit")
    files=[("montmul",FOLDER_SOURCE+"/montmul"),
           ("wnd_entry",FOLDER_SOURCE+"/wnd_entry"),
           ("wnd_exit",FOLDER_SOURCE+"/wnd_exit"),
           ("None",FOLDER_SOURCE+"/none")
           ]
    for fn in files:
        with open(fn[1]) as f:
            print("handling", fn[1])
            blocks =[]
            for l in f.readlines():
                
                m=re.search("^(0x[a-f|\d]*);(0x[a-f|\d]*)",l)
                if m:
                    blocks.append((m.group(1),m.group(2)))
                else:
                    scan.add_cache_block_dump(fn[0],blocks)
                    blocks =[]
            scan.add_cache_block_dump(fn[0],blocks)
            blocks =[]
            scan.print_top_score()
