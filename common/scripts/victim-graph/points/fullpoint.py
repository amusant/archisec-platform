from .datapoint import DataPoint
import re
import numpy as np
import time
import collections
def avg(l):
    return sum(l)/len(l)
def mean(l):
    l.sort()
    if len(l)%2==1:
        return l[(len(l)//2)+1]
    else:
        return (l[len(l)//2]+l[(len(l)//2)+1])/2

class FullPoint(DataPoint):
    POINT_THRESHOLD_DICT={}
    SORT_TIMINGS=True
    POINT_MODE=""#delta,average,threshold
    AVERAGE_DIR=False
    ABNORMAL_TIMING=500
    ABNORMAL_DELTA=500
    ABNORMAL_AVERAGE=1000
    DYNAMIC_THRE="mean"
    UNIFIED_NAME=False
    Y_FUNCTION=lambda self: self.value()
    @staticmethod
    def fromJSON(_dict):
        def convert(p):
            if type(p) in [list,tuple]:
                return [convert(k) for k in p]
            elif type(p) in [dict]:
                return {k:convert(p[k]) for k in p}
            elif type(p) ==str:
                return eval(p)
            else:
                return p
        id=_dict["id"]
        t=int(_dict["t"])
        length=int(_dict['length'])
        timings=[int(t) for t in _dict['timings']]
        p=FullPoint(id,t,length,timings)
        for prop in _dict["_copyable"]:
            v=_dict[prop]
            p.set_copiable(prop,convert(v))
        return p
    
    @staticmethod
    def register_threshold(id,thre):
        FullPoint.POINT_THRESHOLD_DICT[id]=thre
        print("FP threshold:",FullPoint.POINT_THRESHOLD_DICT)
    """
    id,
    """
    def __init__(self,id,t,length,timings,index=0):
        self.id=id
        self.__ignored_attr__=[]
        self.t=t
        self._t=t
        self.length=length
        self.timings=timings
        self._thre=None
        self.index=index
        self._copyable=[]
        for i in range(len(self.timings)):
            self.__set_auto_attr__(f"_timing_{i}",lambda self:self.timings[i])
        self.filter_timings()

    REGEX="\[(\d+)\](.+):\[(\d+),(\d+)\]:(\d+)>(.+)"
    @staticmethod
    def match(line):
        """Example line
            [0]300d0dc0:[11196112,11205751]:16>146, 588, 367, 367, 367, 573, 367, 367, 368, 367, 277, 277, 277, 278, 277, 277, 
            [i]id[start,end]count>
        Args:
            line (_type_): _description_

        Returns:
            _type_: _description_
        """
        match=re.match(FullPoint.REGEX,line)
        if match:
            index=int(match.group(1))
            id=str(match.group(2))
            start=int(match.group(3))
            end=int(match.group(4))
            count=int(match.group(5))
            data=match.group(6).split(', ')
   
            try:
                data_i=[int(s) for s in data if len(s)>0]
                data_i=[i if True else 0 for i in data_i]
                if FullPoint.SORT_TIMINGS:
                    data_i.sort()
                    ##as they are sorted we can remove abnormal timings
                    #for i in range(len(data_i)):
                    #    if data_i[i]>FullPoint.ABNORMAL_TIMING:
                    #        if i>0:
                    #            data_i[i]=data_i[i-1]
                    #        else:
                    #            data_i[i]=data_i[i+1]
                else:
                    pass
                    #for i in range(len(data_i)):
                    #   if data_i[i]>FullPoint.ABNORMAL_TIMING:
                    #       data_i[i]=min(data_i)
            except:
                print("data_i",data)
                print("l",)
                raise BaseException()
            return FullPoint(id,start,end-start,data_i,index)
        return False
    def set_copiable(self,name,value):
        setattr(self,name,value)
        self.add_copiable(name) 
    def add_copiable(self,*args):
        for prop in args:
            self._copyable.append(prop)
    def copy(self):
        p=FullPoint(self.id,self.t,self.length,self.timings,self.index)
        if hasattr(self,"_timing_avg"):
            p._timing_avg=self._timing_avg
        p._copyable=self._copyable
        for prop in self._copyable:
            setattr(p,prop,getattr(self,prop))
        p._thre=self._thre
        return p
    def name(self):
        if FullPoint.UNIFIED_NAME:
            m=re.search(r"(0x[a-fA-F\d]+)",self.id)
            if m:
                out=m.group(1)
                
                return out.replace("'","")#first hex number
        return self.id
    def isTiming(self):
            return True
    def isData(self):
            return True
    def timing(self,i):
        if self.timings[i]>FullPoint.ABNORMAL_TIMING:
            return min(self.timings)
        else:
            return self.timings[i]
    def filter_timings(self):
        self.__ignored_attr__.append("ftimings")
        self.ftimings=self.timings[::]
        for i in range(len(self.ftimings)):
            if self.ftimings[i]>FullPoint.ABNORMAL_TIMING:
                    self.ftimings[i]=min(self.timings)
    def thre(self):
        if self._thre==None:
            if self.id in self.POINT_THRESHOLD_DICT:
                self._thre=self.POINT_THRESHOLD_DICT[self.id]
            else:
                #trying to guess threshold
                try:
                    if "," in self.id:
                        thre=16-int(self.id.split(",")[1])
                        self.POINT_THRESHOLD_DICT[self.id]=thre
                    else:
                        raise Exception("error")
                except: 
                    print("missing threshold",self.id)      
        return self._thre
    def dynamic_thre(self,wnd_p,t_resting_value,max_timing,max_thre=15):
        #The TRE is the timing number used to detect information
        t_len=min(len(self.timings),max_thre)
        wnd_p=[p for p in wnd_p if self.id==p.id]
        thre_measure=[]
        if FullPoint.DYNAMIC_THRE=="average":
            self._local_averages(wnd_p)
            thre_measure=self.timing_averages            
        else:
            self._local_means(wnd_p)
            thre_measure=self.timing_means

        self._thre=0
        for i in range(t_len):
            if thre_measure[i]>max_timing:
                break
            self._thre=i
            if thre_measure[i]>t_resting_value:
                break
            self._thre_measure=thre_measure[self._thre]
    @staticmethod
    def compute_dynamic_thre(all_p,wnd_horizon,t_resting_value,max_timing,max_thre):
        return FullPoint.local_prop_compute(all_p,wnd_horizon,
                lambda p,*args, **kwargs:p.dynamic_thre(*args, **kwargs),
                t_resting_value,max_timing,max_thre)
    @staticmethod
    def local_prop_compute(all_p,wnd_horizon,fun_prop,*args, **kwargs):
        def time_fmt(t):
            m=(t//60)%60
            h=(t//60)//60
            s=t%60
            return f"{int(h):3}:{int(m):02}:{s:04.04}"
        print("local_prop_compute: sorting")
        all_p.sort()
        len_all_p=len(all_p)
        w_p_low_j=0
        w_p_high_j=0
        wnd=collections.deque()
        last_res=None
        start_time=time.time_ns()
        for i in range(len_all_p):
            p=all_p[i]
            curr_time=time.time_ns()
            eta="..." if i==0 else (
                time_fmt(((len_all_p-i)*(curr_time-start_time)/i)/(10**9))
            )
            print((f"computing local prop {i}/{len_all_p}, {round((i/len_all_p)*100,2):3.2f}%,"+
                f"{w_p_low_j:10}:{w_p_high_j:10}, "+
                f"{all_p[w_p_low_j].t:2.4e}:{all_p[w_p_high_j].t:2.4e} "+
                f"remaining time:{eta} len_wnd:{len(wnd)}       "),
                  end="\r",flush=True)
            if type(p)==FullPoint:
                #wnd=[]
                for j in range(w_p_low_j,len_all_p):
                    w_p=all_p[j]
                    if type(w_p)==FullPoint:
                        delta=(w_p.t-p.t)
                        if delta>wnd_horizon:
                            w_p_high_j=j
                            break
                        elif delta>-wnd_horizon:
                            if j>=w_p_high_j:
                                wnd.append(w_p)
                        else:
                            w_p_low_j=j+1#we can now ignore point j
                            wnd.popleft()
                if last_res!=None:
                    last_res=fun_prop(p,wnd,*args,last_res=last_res **kwargs)
                else:
                    last_res=fun_prop(p,wnd,*args, **kwargs)
    @staticmethod
    def compute_local_averages(all_p,wnd_horizon):
        FullPoint.local_prop_compute(all_p,wnd_horizon,
            lambda self,*args, **kwargs: self._local_averages(*args, **kwargs))
    @staticmethod
    def compute_local_means(all_p,wnd_horizon):
        FullPoint.local_prop_compute(all_p,wnd_horizon,
            lambda self,*args, **kwargs: self._local_means(*args, **kwargs))   
    @staticmethod
    def compute_spliced_average(all_p,wnd_horizon,max_avg_value):
        FullPoint.local_prop_compute(all_p,wnd_horizon,
            lambda self,*args, **kwargs: self._spliced_average(*args,max_avg_value, **kwargs))   
    @staticmethod
    def compute_delta_timing(all_p):
        last_p={}
        for p in all_p:
            if type(p)==FullPoint:
                if p.id in last_p:
                    p.delta_timings=[0]*len(p.timings)
                    last=last_p[p.id]
                    for i in range(len(p.timings)):
                        p.delta_timings[i]=(p.timings[i]-last.timings[i])
                        p._previous=last
                        setattr(p,f"_delta_timing_{i}",p.delta_timings[i])
                last_p[p.id]=p
    @staticmethod        
    def propagate_last_ids(all_p):
        last_p={}
        for p in all_p:
            if type(p)==FullPoint:
                last_p[p.id]=p
                p._last_ids=last_p
    
    def _spliced_average(self,wnd,max_avg_value):
        t_len=len(self.timings)
        if not hasattr(self,"timing_averages"):
            self._local_averages(wnd)
        t_avg=self.timing_averages
        s_avg=0
        ls_avg=0
        for i in range(t_len-1,-1,-1):
            if t_avg[i]<max_avg_value:
                s_avg+=t_avg[i]
                ls_avg=t_avg[i]
                break
            else:
                s_avg+=max_avg_value
        self.set_copiable("_spliced_avg",s_avg)
        self.set_copiable("_legal_avg",ls_avg)


    def _local_averages(self,wnd,last_res=None):
        if not hasattr(self,"timing_averages"):
            t_len=len(self.timings)
            t_avg=None
            if last_res==None:
                wnd_t=np.array([p.ftimings 
                                for p in wnd if p.id==self.id])
                t_avg=np.average(wnd_t,0)
            else:
                pass
            self.set_copiable("timing_averages",t_avg)
            for i in range(t_len):
                self.__set_auto_attr__(f"_timing_avg_{i}",
                    lambda self: self.timing_averages[i])

    def _local_means(self,wnd):
        if not hasattr(self,"timing_means"):
            t_len=len(self.timings)
            def avg(l):
                return sum(l)/len(l)
            self.timing_means=[0.0]*t_len
            for i in range(t_len):
                mea=mean([p.timings[i] for p in wnd if p.id==self.id])
                self.timing_means[i]=mea
                self.set_copiable(f"_timing_mean_{i}",mea)
             
    def abnormal_delta(self):
        abnormal=0
        abnormal_value=0
        if type(FullPoint.ABNORMAL_DELTA)==tuple:
            abnormal=FullPoint.ABNORMAL_DELTA[0]
            abnormal_value=FullPoint.ABNORMAL_DELTA[1]
        else:
            abnormal=FullPoint.ABNORMAL_DELTA
            abnormal_value=FullPoint.ABNORMAL_DELTA
        return abnormal,abnormal_value
    def delta(self,i):
        if i>1:
            before=self.timings[i-1]
            after=self.timings[i]
            abnormal,abnormal_value=self.abnormal_delta()
            if before>0 and after>before:
                if (after-before)>abnormal:
                    return abnormal_value
                return (after-before)
            else:
                return 0
        else:
            return 0
    def average(self,i,dir=False):
        abnormal=FullPoint.ABNORMAL_AVERAGE
        if i>1 and i<len(self.timings):
            wnd=[]
            if dir:
                wnd=[t for t in self.timings[0:i] if t<abnormal]
            else:
                wnd=[t for t in self.timings[i:] if t<abnormal]
            return 0 if len(wnd)==0 else sum(wnd,0)/len(wnd)
        else:
            return 0
    TRANSITION_THRESHOLD=100
    def transition(self):
        ts=self.timings
        abnormal,abnormal_value=self.abnormal_delta()
        last=0
        for i in range(len(ts)-1):
            after=ts[i+1]
            before=ts[i]
            curr=after-before
            if curr < abnormal:
                if curr>FullPoint.TRANSITION_THRESHOLD:
                    return curr
                last=curr
        return last
    def value(self):
        if hasattr(self,"_value"):
            return self._value
        thre=self.thre()

            
        if FullPoint.POINT_MODE=="delta":
            self._value=self.delta(thre)
        elif FullPoint.POINT_MODE=="average":
            self._value=self.average(thre,FullPoint.AVERAGE_DIR)
        elif FullPoint.POINT_MODE=="transition":
            self._value=self.transition()
        elif FullPoint.POINT_MODE=="timing_avg":
            self._value=self._timing_avg
        else:
            if FullPoint.ABNORMAL_TIMING>self.timings[thre]:
                self._value=self.timings[thre]
            else:
                self._value=0
        return  self._value
    
    def __getattr__(self,name):
            if name=='x':
                return self.t
            elif name=='y':
                return  FullPoint.Y_FUNCTION(self)
            elif self.__has_auto_attr__(name):
                return self.__get_auto_attr__(name)
            else:
                raise AttributeError("FullPoint don't have " + name + " attribute")
    def __eq__(self, other):
            return False
    def __le__(self, other):
            return False
    def __ge__(self, other):
            return False
    def __ne__(self, other):
            return True
    def __bool__(self):
        return True