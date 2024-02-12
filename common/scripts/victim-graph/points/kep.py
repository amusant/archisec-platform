import re
from .point import Point
class KeyExecutionPoint(Point):
    def __init__(self,name,t):
        self._name=name
        self.t=int(t)
        self.special=False
        self.zone_bound=False
        self.unique_property=False
        self.prop_dict={}
        self.produced=False
        #Special is used to ignore label that only contains info about progress of the algorithm
    def setSpecial(self,val=True):
        self.special=val
    def isSpecial(self):
        return self.special
    def isZoneBound(self):
            return self.zone_bound
    def isLabel(self):
            return True
    def copy(self):
        new_p=KeyExecutionPoint(self.name(),self.t)
        return new_p
    @staticmethod
    def match(l):
        m=re.search("(>|#|§|£)(.+)@(\d+)",l)
        if m:
            lab=KeyExecutionPoint(m.group(2),m.group(3))
            if m.group(1)=="#":
                lab.setSpecial(True)
            elif m.group(1)=="§":#ZoneBound
                lab.setSpecial(True)  
                lab.zone_bound=True
            elif m.group(1)=="£":#SpecialProperties
                lab.setSpecial(True)
                lab.unique_property=True
            elif lab.name()=="None":
                lab.setSpecial(True)
            return lab
        else:
            return None      
    def matchInfo(self,l):
        m=re.search("\t-(.+)=(.+)",l)
        if m:
                self.prop_dict[m.group(1)]=m.group(2)