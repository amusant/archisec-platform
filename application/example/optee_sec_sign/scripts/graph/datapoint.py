import numpy as np
import math
import re
import json


class Point:
    def name(self):
        return self._name
    #t
    COMPARISON_MEMBER='t'
    def comparee(self):
        return getattr(self,Point.COMPARISON_MEMBER)
    def __lt__(self, other):
            return self.comparee()<other.comparee()
    def __gt__(self, other):
            return self.comparee()>other.comparee()
    def __getattr__(self,name):
            if name=='x':
                return self.t
            else:
                raise AttributeError("Point don't have " + name + " attribute")
    def isAddr(self):
            return False
    def isData(self):
            return False
    def isLabel(self):
            return False
    def toJSON(self):
         return (type(self),json.dumps(self, default=lambda o: o.__dict__, 
            sort_keys=True, indent=4))
    def fromJSON(self,json):
                pass
        
class LabelPoint(Point):
    def __init__(self,name,t):
        self._name=name
        self.t=int(t)
        self.special=False
        self.zone_bound=False
        self.prop_dict={}
        #Special is used to ignore label that only contains info about progress of the algorithm
    def setSpecial(self,val=True):
        self.special=val
    def isSpecial(self):
        return self.special
    def isZoneBound(self):
            return self.zone_bound
    def isLabel(self):
            return True
    @staticmethod
    def match(l):
        m=re.search("(>|#|§)(.+)@(\d+)",l)
        if m:
            lab=LabelPoint(m.group(2),m.group(3))
            if m.group(1)=="#":
                lab.setSpecial(True)
            elif m.group(1)=="§":#ZoneBound
                lab.setSpecial(True)  
                lab.zone_bound=True
            return lab
        else:
            return None      
    def matchInfo(self,l):
        m=re.search("\t-(.+)=(.+)",l)
        if m:
                self.prop_dict[m.group(1)]=m.group(2)
            
class DataPoint(Point):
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
        
        match=DataPoint.regex.match(line)
        if match:
            addr=match.group(2)
            i=int(match.group(1))
            t=int(match.group(3))
            ma=int(match.group(5))
            av=int(match.group(6))
            sec=int(match.group(7))
            if av>500:
                return False
            return DataPoint(None,addr,i,t,ma,av,sec)
        match=DataPoint.regex_v2.match(line)
        if match:
            addr=match.group(2)
            i=int(match.group(1))
            t=int(match.group(3))
            ma=int(match.group(5))
            av=int(match.group(6))
            if av>1000:
                    return False
            return DataPoint(None,addr,i,t,ma,av,0)
        return False
    def copy(self):
            p=DataPoint(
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
    def isAddr(self):
            return True
    def isData(self):
            return True
    def __getattr__(self,name):
            if name=='x':
                return self.t
            elif name=='y':
                return  getattr(self,DataPoint.Y_MODE)
            else:
                raise AttributeError("DataPoint don't have " + name + " attribute")
    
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