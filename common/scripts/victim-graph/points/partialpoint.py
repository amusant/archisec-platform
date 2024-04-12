import re
from .datapoint import DataPoint
        

            
class PartialPoint(DataPoint):
    """
    addr=""
    i=0
    t=0
    ma=0
    av=0
    sec=0
    """
    Y_MODE="av"
    def __init__(self,average=None,addr=None,i=None,t=None,ma=None,av=None,sec=None):
        self.special=False
        if average is not None:
            self.i=average[0].i
            self.addr=average[0].addr
            self.t=sum([p.t for p in average])/len(average)
            self.ma=sum([p.ma for p in average])/len(average)
            self.av=sum([p.av for p in average])/len(average)
            self.sec=sum([p.sec for p in average])/len(average)
            py_set=[p.y for p in average if hasattr(p, 'y')]
            if len(py_set)!=0:
                self.y=sum(py_set)/len(py_set)
        else:
            self.addr=addr
            self.i=i if i is not None else -1
            self.t=t
            self.ma=ma
            self.av=av
            self.sec=sec
    regex=re.compile("^\[(\d+)\]([\da-f]+):\[(\d+),(\d+)\]>m=(\d+),av=(\d+),sec=(\d+);")
    regex_v2=re.compile("^\[(\d+)\]([\da-f]+):\[(\d+),(\d+)\]>m=(\d+),av=(\d+);")
    @staticmethod
    def match(line):
        
        match=PartialPoint.regex.match(line)
        if match:
            addr=match.group(2)
            i=int(match.group(1))
            t=int(match.group(3))
            ma=int(match.group(5))
            av=int(match.group(6))
            sec=int(match.group(7))
            if av>500:
                return False
            return PartialPoint(None,addr,i,t,ma,av,sec)
        match=PartialPoint.regex_v2.match(line)
        if match:
            addr=match.group(2)
            i=int(match.group(1))
            t=int(match.group(3))
            ma=int(match.group(5))
            av=int(match.group(6))
            if av>1000:
                    return False
            return PartialPoint(None,addr,i,t,ma,av,0)
        return False
    def copy(self):
            p=PartialPoint(
                    addr=self.addr,
                    i=self.i,
                    t=self.t,
                    ma=self.ma,
                    av=self.av,
                    sec=self.sec
            )
            if hasattr(self,"y"):
                    p.y=self.y
            return p
    def name(self):
        return self.addr
    def isTiming(self):
            return True
    def isData(self):
            return True
    def __getattr__(self,name):
            if name=='x':
                return self.t
            elif name=='y':
                return  getattr(self,PartialPoint.Y_MODE)
            else:
                raise AttributeError("PartialPoint don't have " + name + " attribute")
    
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