
import json
import numpy as np
from itertools import chain, combinations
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
    def toJSON(self):
        return json.dumps(self, default=lambda o: o.__dict__, 
            sort_keys=True, indent=4)
    def save_to_file(self,filename):
        with open(filename, 'w') as f:
            f.write(self.toJSON())
    def save_data(self,filename):
        with open(filename, 'w') as f:
            for e in self.point_list:
                f.write(">>>")
                f.write(e[0])
                f.write("\n")
                for d in e[1]:
                    for c in d:
                        f.write(c)
                        f.write(";")
                    f.write("\n")  
    def __init__(self):
        self.index_size=0
        self.score={}
        self.best_addr={}
        self.point_list=[]
        self.hit_count={"None":{}}
        
    def register_name(self,name):
        if name !="None":
            if name not in self.score.keys():
                self.score[name]={}
                self.best_addr[name]={}
                self.hit_count[name]={}
    def define_score_value(self,name,s):
        if name not in self.score.keys():
                self.score[name]={}
                print("name was not register => heuristics might be bogus")
        if s not in self.score[name].keys():
            self.score[name][s]=0
    def update_hit_count(self,name,s):
        if name not in self.hit_count.keys():
            self.hit_count[name]={}
        if s not in self.hit_count[name].keys():
            self.hit_count[name][s]=1
        else:
            self.hit_count[name][s]+=1
        for k in self.hit_count.keys():
            if not s in self.hit_count[k].keys():
                self.hit_count[k][s]=0
    def update_best_address(self,name,s,addr):
        if name!="None":    
            if not name in self.best_addr.keys():
                self.register_name(name)
                print("name was not registered")
            if not s in self.best_addr[name].keys(): 
                self.best_addr[name][s]={}
            if not addr in self.best_addr[name][s].keys():
                self.best_addr[name][s][addr]=1
            else:
                self.best_addr[name][s][addr]+=1
        for k in self.best_addr.keys():
            if not s in self.best_addr[k].keys(): 
                self.best_addr[k][s]={}
            if not addr in self.best_addr[k][s].keys():
                self.best_addr[k][s][addr]=0
    def add_cache_block_dump(self,name:str,block:list):
        """add a block dump to the dictionary

        Args:
            name (str): "name of the point" (None is a special point)
            block (list): list of tupple (Addr, set,...)
        """
        self.point_list.append((name,block.copy()))
        for b in block:
            self.index_size=int(b[1],16)if int(b[1],16)>self.index_size else 0
            self.update_score(name,b[1])
            self.update_best_address(name,b[1],b[0])
            self.update_hit_count(name,b[1])
    def update_score(self,name,s):

        if name=="None":
            for k in self.score.keys():
                self.define_score_value(k,s)
                self.score[k][s]-=100
        else:
            self.define_score_value(name,s)
            self.score[name][s]+=10
            for k in self.score.keys():
                if k!=name:
                    self.define_score_value(k,s)
                    self.score[k][s]-=1
    def sort_by_score(self,name):
        self.score[name]={k: v for k, v in sorted(self.score[name].items(), key=lambda item: item[1],reverse=True)}
    def sort_addr_for_set(self,name,s):
        if s in self.best_addr[name].keys():
            self.best_addr[name][s]={k: v for k, v in sorted(self.best_addr[name][s].items(), key=lambda item: item[1],reverse=True)}
        else:
            print("no addr from", name,"for set",s)
    def print_top_score(self,n=1):
        for k in self.score.keys():
            self.sort_by_score(k)
        print("Top Score:")
        for k in self.score.keys():
            l=list(self.score[k].items())
            for s in l[0:n]:
                self.sort_addr_for_set(k,s[0])
            print(k,":",[(l[i],self.hit_count[k][l[i][0]],list(self.best_addr[k][l[i][0]].keys())[0]) for i in range(n)])
    

scan=None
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
