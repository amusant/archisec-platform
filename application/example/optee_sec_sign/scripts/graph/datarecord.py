from datapoint import *

class DataRecord:
    """
        all_p:list[Point]
        data_p:list[DataPoint]
        data_dic:dict[Point]
        label_p:list[DataPoint]
        sources_files=[]
    """
    def __init__(self):
        self.all_p : list[Point]=[]
        self.data_list: list[DataPoint]=[]
        self.data_dic: dict[DataPoint]={}
        self.label_list:list[LabelPoint]=[]
        self.sources_files=[]
    
    def add_datapoint(self,p:DataPoint):
        self.all_p.append(p)
        self.data_list.append(p)
        if not p.name()in self.data_dic.keys():
            self.data_dic[p.name()]=[]
        self.data_dic[p.name()].append(p)
    def add_labelpoint(self,p:LabelPoint):
        self.all_p.append(p)
        self.label_list.append(p)
        
    def add_p(self,p:Point):
        if p.isData():
            self.add_datapoint(p)
        elif p.isLabel():
            self.add_labelpoint(p)
        else:
            self.add_p.append(p)
    def all_t(self):
        return [p.t for p in self.all_p]
    def all_y(self):
        return [p.y for p in self.all_p]
    
    def label_p(self,excl_special=True):
        out=[p for p in self.all_p if p.isLabel()]
        return [p for p in out if not p.isSpecial() or not excl_special]
    def data_p(self):
        return [p for p in self.all_p if p.isData()]
    def data_keys(self):
        return self.data_dic.keys()
    def labels_keys(self):
        return list(set([p for p in self.all_p if p.isLabel()]))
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