"""
This file contains the logic for parsing the label CSV
This the file that centralizes the key point in the algorithm
"""
import re
class Label:
    """
    type:
        0-> main label
        1-> information label (label is the var you want to display)
        2-> global starting point
        3-> Special Label (will be saved on traces)
        4-> Zone label entry (add its name to other label)
        5-> Zone label exit ()
        6-> Scope label (differential between start and end of a scope)
        7-> Restricted (differential inside a delay after the label)
        8-> Ponctual (normal label)
        9->Delayed Cumulative with a delay
    """
    _activeZone=set()
    @staticmethod
    def zoneReset():
        Label._activeZone.clear()
    @staticmethod
    def zoneList():
        return Label._activeZone
    @staticmethod
    def taintName(name):
        out=str(name)
        for z in Label._activeZone:
            out+=f"<{z}>"
        return out
    @staticmethod
    def match(l):
        g=l.split(";")
        try:
                return Label(g)
        except:
                print("error on ",l)
        return None
    def __init__(self,m:list):
        self.type=int(m[0])
        self.name=str(m[1])
        self.pos=str(m[2])
        self.length=int(m[3])
        self.info=m[4].split(',')
        self.parameters=m[5]
    def isClassicLabel(self):
        return self.isDefaultLabel() or self.isPonctualLabel() or self.isDelayedLabel() or self.isRestrictedLabel()
    def isDefaultLabel(self):#assess all correlation before the label
        return self.type==0
    def isInfo(self):
        return self.type==1
    def isGlobalStart(self):
        return self.type==2 and self.name=="start"
    def isGlobalEnd(self):
        return self.type==2 and self.name=="end"
    def isSpecial(self):
        return self.type==3
    def isZone(self):
        return self.isZoneEntry() or self.isZoneExit()
    def isZoneEntry(self):
        return self.type==4
    def isZoneExit(self):
        return self.type==5
    def isScopeLabel(self):#assess state in scope
        return self.type==6
    def isRestrictedLabel(self):#Only assess correlation around the label (use delay)
        return self.type==7
    def isPonctualLabel(self):#does not contains any delay
        return self.type==8
    def isDelayedLabel(self):#this label is delayed (param=delay)
        return self.type==9
    def isRandomLabel(self):
        return self.type==10#instantiate a random label
    def getDelay(self):
        if self.isRestrictedLabel() or self.isDelayedLabel():
            return int(self.parameters)
        else:
            return 0
    def triggerZone(self):
        if self.isZoneEntry():
            Label._activeZone.add(self.name)
        if self.isZoneExit():
            Label._activeZone.remove(self.name)
    def getName(self):
        if self.isZoneEntry():
            return f"entry[{self.name}]"
        elif self.isZoneExit():
            return f"exit[{self.name}]"
        else:
            return self.name
    def __str__(self):
        return self.name
    def __repr__(self):
        return f"{self.type};{self.name};{self.pos};{self.length};{self.info};{self.parameters}"
    
def gen_label_list(csv_file):
    out=[]
    with open(csv_file,"r") as f:
        for l in f.readlines():
            lab=Label.match(l)
            if lab!=None:
                out.append(lab)
    return out
      
def get_GlobalStart(csv_file):
    with open(csv_file,"r") as f:
        for l in f.readlines():
            lab=Label.match(l)
            if lab!=None:
                if lab.isGlobalStart():
                    return lab 
def get_GlobalEnd(csv_file):
    with open(csv_file,"r") as f:
        for l in f.readlines():
            lab=Label.match(l)
            if lab!=None:
                if lab.isGlobalEnd():
                    return lab 
if __name__ == "__main__":
    li=label_list("gdb/label.csv")
    print(li)