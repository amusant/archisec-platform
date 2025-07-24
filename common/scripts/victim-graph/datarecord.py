from points import *
import json
import tools
import copy
_POINT_TYPE_DICT={t.__name__:t for t in Point.all_subclasses()}



def point_type_decode(name):
    return _POINT_TYPE_DICT[name]

class DataRecord:
    class JSONEncoder(json.JSONEncoder):
        def default(self, o):
            try:
                if hasattr(o,"toJSON") and type(o)!=type(Point):
                    #print(type(o),o)
                    return o.toJSON()
                else:
                    _v=list(o)
                    return _v
            except BaseException as e:
                print(type(o),o)
                raise e
    """
        all_p:list[Point]
        data_p:list[DataPoint]
        data_dic:dict[Point]
        label_p:list[DataPoint]
        sources_files=[]
    """
    def __init__(self,path):
        self._path=path
        self.all_p : list[Point]=[] #all poinr should be added to all_p
        self.data_list: list[DataPoint]=[]
        self.data_dic: dict[str,DataPoint]={}
        self.label_list:list[KeyExecutionPoint]=[]
        self.sources_files=[]
        self.about=[]
        self.unique_label={}
    def copy(self):
        return copy.deepcopy(self)
    def addAbout(self,txt):
        self.about.append(txt)
    def addAboutFile(self,file):
        with open(file, 'r') as f:
            self.about.append(f.read())
    def save(self,filename):
        with open(self.path(filename), 'w') as f:
            json_dump=json.dumps(self.all_p,cls=DataRecord.JSONEncoder,indent=4)
            f.write(json_dump)
    def load(self,filename):
        _all_p=None
        with open(self.path(filename), 'r') as f:
            _all_p=json.load(f)
        progress=tools.ProgressMeasurement()
        for _p in _all_p:
            p=point_type_decode(_p["type"]).fromJSON(_p["dict"])
            self.add_p(p)
            progress.report_1_step(len(_all_p))
            progress.print_basic_msg()
        self.all_p.sort()
    def add_datapoint(self,p:DataPoint):
        self.all_p.append(p)
        self.data_list.append(p)
        if not p.name()in self.data_dic.keys():
            self.data_dic[p.name()]=[]
        self.data_dic[p.name()].append(p)
    def add_labelpoint(self,p:KeyExecutionPoint):
        self.all_p.append(p)
        self.label_list.append(p)
        if p.unique_property:
            self.unique_label[p.name()]=p
    def add_p(self,p:Point):
        if p.isData():
            self.add_datapoint(p)
        elif p.isLabel():
            self.add_labelpoint(p)
        else:
            self.add_p.append(p)
    def remove_p(self,p:Point):
        if p in self.all_p:
            if p.isData():
                self.data_list.remove(p)
                self.data_dic[p.name()].remove(p)
            if p.isLabel():
                self.label_list.remove(p)
                if p.unique_property:
                    self.unique_label[p.name()].remove(p)
            self.all_p.remove(p)
    def remove_p_name(self,name):
        to_remove=[]
        for p in self.all_p:
            if p.name()==name:
                to_remove.append(p)
        for p in to_remove:
            self.remove_p(p)
        return to_remove
    def all_t(self):
        return [p.t for p in self.all_p]
    def min_t(self):
        return min(self.all_t())
    def max_t(self):
        return max(self.all_t())
    def all_y(self):
        return [p.y for p in self.all_p]
    
    def all_data_y(self):
        return [p.y for p in self.all_p if p.isData()]
    
    def label_p(self,excl_special=True):
        out=[p for p in self.all_p if p.isLabel()]
        return [p for p in out if not p.isSpecial() or not excl_special]
    def data_p(self):
        return [p for p in self.all_p if p.isData()]
    def data_keys(self):
        return self.data_dic.keys()
    def labels_keys(self,no_special=True):
        return list(set([p.name() for p in self.all_p if p.isLabel() and not (no_special and p.isSpecial())]))
    def special_p(self):
        return [p for p in self.label_list if p.isSpecial()]
    def __call__(self,a:str):
        """return data point from dict with key a
        Args:
            a (str): key

        Returns:
            list[DataPoint]: a list of DataPoint 
        """
        return self.data_dic[a]
    
    def __getitem__(self,a:str):
        """return data from all_p with name()==a

        Args:
            a (str): key

        Returns:
            _type_: list of Point
        """
        return [p for p in self.all_p if p.name()==a]
    
    def path(self,path=""):
        return self._path+"/"+path
    
    def transform_labelpoint(self,old_start,old_end,new_start,new_end):
        self._transform_labelpoint(old_start,new_start,(old_end-old_start),(new_end-new_start))
    def _transform_labelpoint(self,old_0,new_0,old_unit,new_unit):
        for p in self.label_p(False):
            old_t=p.t
            p.t=((old_t-old_0)/old_unit)*new_unit+new_0
    
    def auto_rescale_labelpoint(self):
        old_start=self.unique_label["start"].t
        old_end=self.unique_label["end"].t
        data_p=self.data_p()
        new_start=min([p.t for p in data_p])
        new_end=max([p.t for p in data_p])
        self.transform_labelpoint(old_start,old_end,new_start,new_end)
    def get_average_ressample(self,delta):
        if hasattr(self,"_ressample_avg"):
            if delta in self._ressample_avg:
                return self._ressample_avg[delta]
    def set_average_ressample(self,delta,vecs):
        if not hasattr(self,"_ressample_avg"):
            self._ressample_avg={}
        self._ressample_avg[delta]=vecs
    def get_avg_time_sample(self,name=None):
        ps=[]
        if name==None:
            ps=self.data_p()
        else:
            ps=self[name]
        deltas=[(ps[i].t - ps[i-1].t)for i in range(1,len(ps))]
        return sum(deltas,0)/len(deltas)
    def get_std_time_sample(self,name=None):
        ps=[]
        if name==None:
            ps=self.data_p()
        else:
            ps=self[name]
        deltas=[(ps[i].t - ps[i-1].t)**2 for i in range(1,len(ps))]
        return np.sqrt(sum(deltas,0)/len(deltas))
    def auto_ressample_average(self,delta_factor):
        import sampling
        