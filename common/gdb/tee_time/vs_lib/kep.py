"""
This file contains the logic for parsing the label CSV
This the file that centralizes the key point in the algorithm
KEP: Key Execution Point
"""
import re
import traceback
import sys
import random
def nested_split(string):
    temp=""
    nested=0
    out=[]
    for c in string:
       if c=="(":
            nested+=1
       if nested>0:
           if c==")":
               nested-=1
           temp+=c 
       elif c==",":
          out.append(temp)
          temp=""
       else:
        temp+=c
    if temp!="":
        out.append(temp)
    #remove leading and trailing spaces
    return [t.strip() for t in out]
class KEP:
    _TYPE_NAME={
        0:"Ponctual",
        1:"Info",
        2:"Global",
        3:"Special",
        4:"ZoneEntry",
        5:"ZoneExit",
        6:"Scoped",
        7:"Restricted",
        8:"PonctualFlush",
        9:"DelayedKEP",
        10:"Random",
        11:"SegmentEntry",
        12:"SegmentExit",
        13:"ScopedTracker",
        14:"TrackerEntry",
        15:"TrackerExit",
        16:"TrackerRotate",
        17:"TrackerCancel",
        18:"TrackerUnknown",
        19:"TrackerRelabel",
        20:"Flush",
        21:"Message",
        22:"Debug",
        23:"ScopeExitGlobal",
        24:"TrackerAddLabel",
        25:"SampleZoneEntry",
        26:"SampleZoneExit"
    }
    """
    type:
        0-> Ponctual KEP
        1-> information KEP (label is the var you want to display)
        2-> global KEP: will be treeted specially acording to its label
        3-> Special 'KEP' (will be saved on traces)
        4-> Zone KEP entry (add its name to other KEPs' label)
        5-> Zone KEP exit ()
        6-> Scope KEP (differential between start and end of a scope)
        7-> Restricted (differential inside a delay after the KEP)
        8-> PonctualFlush (normal KEP but necessarly flush cache on it)
        9-> Delayed KEP (Cumulative with a delay)
        10-> Random
        11-> Segment entry
        12-> Segment Exit
        13-> ScopedTracker
        14-> TrackerEntry
        15-> TrackerExit
        16-> TrackerRotate (like tracker unknown but also finishing the last tracker)
        17->Tracker Cancel
        18->TrackerUknown
        
    """
    type:int
    info :list
    pos:str
    length:int
    parameters:list
    
    _activeZone=set()
    _activeSegment=set()
    @staticmethod
    def zoneReset():
        KEP._activeZone.clear()
    @staticmethod
    def zoneList():
        return KEP._activeZone
    @staticmethod
    def taintName(name):
        out=str(name)
        for z in KEP._activeZone:
            out+=f"<{z}>"
        return out
    @staticmethod
    def match(l):
        g=l.split(";")
        try:
                return KEP(g)
        except:
            if not l in ["\n",""]:
                print("error on ",l)
        return None
    def __init__(self,m:list):
        self.type=int(m[0])
        self._name=str(m[1])
        self.pos=str(m[2])
        self.length=int(m[3])
        self.info=m[4].split(',')
        self.parameters=nested_split(m[5])

        if len(m)>6:
            if "," in m[6]:
                self._multinames=m[6].split(',')
            elif len(m[6].strip())!=0:
                self._multinames=[m[6].strip()]#single name is extra field
    #Special name: %gdb_var:frame%
    def resolve_gdb_var(self,coded_var:str):
        gdb_var,frame=coded_var.split(":")
        import gdb
        for i in range(int(frame)):
            gdb.selected_frame().older()
        val=gdb.parse_and_eval(gdb_var)
        for i in range(int(frame)):
            gdb.selected_frame().newer()
        return str(val)
    def resolve_name(self,_name):
        import gdb
        try:
            resolved_n=""
            c=0
            in_percent=False
            for i in range(len(_name)):
                if _name[i]=="%":
                    if in_percent:
                        coded_var=_name[c:i]
                        resolved_n+=self.resolve_gdb_var(coded_var)
                        c=i+1#skiping percent
                        in_percent=False
                    else:
                        resolved_n+=_name[c:i]
                        c=i+1
                        in_percent=True
            if in_percent:#error
                raise Exception("Never closed percent")
            resolved_n+=_name[c:]  
            return resolved_n
        except gdb.MemoryError as e:
            print("GdbMemoryError:",str(e))
        except gdb.GdbError as e:
            print("GdbError:",str(e))
        except gdb.error as e:
            print("gdb error:",str(e))
        except BaseException as e:
            print(type(self),e)
            traceback.print_exc(file=sys.stdout)
        except:
            traceback.print_exc(file=sys.stdout)
            
        return _name
    def _kep_name_resolver(self,_name)->str:
        out=_name
        if "%" in out:
           out=self.resolve_name(out)
        if self.isZoneEntry():
            return f"entry[{out}]"
        elif self.isZoneExit():
            return f"exit[{out}]"
        else:
            out=KEP.taintName(out)
        return out
    def name(self):
        return self._kep_name_resolver(self._name)
    def trigger_msg(self,tick):
        id_str=""
        if  self.isGlobalStart() or self.isGlobalEnd():
            id_str+="£"
        elif self.isSpecial():
            id_str+="#"
        elif self.isMessage():
            id_str+="?"
        elif self.isZone():
            id_str+="§"
        elif self.isClassic():
            id_str+=">"
        else:
            id_str+="$"
        id_str+=f"{tick}:{self.name()}"
        return id_str
    def isType_(self,t):
        if t not in self._TYPE_NAME:
            raise BaseException(f"Unknown KEP type:{t}")
        return self.getTypeName()==t
    def isPseudoClassic(self):
        """
        KEP that are used to help study correlation but that shouldn't be monitored
        by attack monitor.
        They deploy breakpoint only in VictimScan not Attack monitor.
        """
        
        return (self.isTrackerExit() or self.isTrackerCancel() or self.isTrackerUnknown() or
                self.isFlush() or self.isDebug() or self.isSampleZoneEntry() or
                self.isSampleZoneExit())
    def isClassic(self):
        """Classic KEP label are label which we are expected to study correlation with
        Returns:
        """
        return (self.isZoneEntry() or self.isZoneExit() or 
            self.isPonctualFlush() or self.isPonctual() or self.isDelayed()
             or self.isRestricted()  or self.isScoped()or self.isSegmentEntry()
             or self.isSegmentExit() or self.isScopedTracker() or self.isTrackerEntry()
             or self.isTrackerRotate() or self.isTrackerRelabel() or self.isTrackerAddLabel())

    def isPonctual(self):#assess all correlation before the label
        return self.type==0
    def isInfo(self):
        return self.type==1
    def isGlobal(self):
        return self.type==2
    def isScopeExitGlobal(self):
        return self.type==23
    def isGlobalStart(self):
        return (self.isGlobal() or self.isScopeExitGlobal())and self.name()=="start"
    def isGlobalEnd(self):
        return (self.isGlobal() or self.isScopeExitGlobal())and self.name()=="end"
    def isSpecial(self):
        return self.type==3
    def isZone(self):
        return self.isZoneEntry() or self.isZoneExit()
    def isZoneEntry(self):
        return self.type==4
    def isSegmentExit(self):
        return self.type==12
    def isSegmentEntry(self):
        return self.type==11
    def isZoneExit(self):
        return self.type==5
    def isScoped(self):
        """assess state in scope (contains finish)"""
        return self.type==6
    def isRestricted(self):
        """Only assess correlation around the label (using delay)"""
        return self.type==7
    def isPonctualFlush(self):
        """
            does not contains any delay
        """
        return self.type==8
    def isDelayed(self):#this label is delayed (param=delay)
        return self.type==9
    def isRandom(self):
        return self.type==10#instantiate a random label
    def isScopedTracker(self):
        return self.type==13
    def isTrackerEntry(self):
        return self.type==14
    def isTrackerExit(self):
        return self.type==15
    def isTrackerRotate(self):
        return self.type==16
    def isTrackerCancel(self):
        return self.type==17
    def isTrackerUnknown(self):
        return self.type==18
    def isTrackerRelabel(self):
        return self.type==19
    def isFlush(self):
        return self.type==20
    def isMessage(self):
        return self.type==21
    def isDebug(self):
        return self.type==22
    def isTrackerAddLabel(self):
        return self.type==24
    def isSampleZoneEntry(self):
        return self.type==25
    def isSampleZoneExit(self):
        return self.type==26
    def isTracker(self):
        return (self.isTrackerEntry() or self.isTrackerExit() or 
                self.isTrackerRotate() or self.isTrackerCancel()
                or self.isTrackerRelabel or self.isTrackerUnknown()
                or self.isTrackerAddLabel())
    #has**** are parameters
    def hasNoflush(self):
        return "noflush" in self.parameters
    def hasDebug(self):
        return "debug" in self.parameters
    def hasFlush(self):
        return "flush" in self.parameters
    def hasKEP(self):
        #check for the kep word in parameters
        return "kep" in  self.parameters
    def getDelay(self):
        """
        return delay if defined for current BreakPoint
        """
        if self.isRestricted() or self.isDelayed() or self.isScoped() or self.isScopedTracker():
            return int(self.parameters[0])
        else:
            return 0
    def getTimeLength(self):
        return self.length
    def getLength(self):
        if (self.isPonctualFlush() or self.isPonctual() 
            or self.isTrackerEntry() or self.isTrackerEntry()):
            return int(self.length)
        elif self.isRestricted() or self.isDelayed():
            return max(int(self.parameters[0]),int(self.length))
        return 0
    def triggerZone(self):
        if self.isZoneEntry():
            KEP._activeZone.add(self.resolve_name(self._name))
        if self.isZoneExit():
            KEP._activeZone.remove(self.resolve_name(self._name))
    def triggerSegment(self):
        if self.isSegmentEntry():
            KEP._activeSegment.add(self.name())
        if self.isSegmentExit():
            KEP._activeSegment.remove(self.name())
    def getRawName(self):
        #Produces a single name untainted (second parameters in CSV)
        return self._name
    def getName(self):
        #Produces a single name (second parameters in CSV)
        return self.name()
    def getNames(self):
        if hasattr(self,"_multinames"):
            return [self._kep_name_resolver(n) for n in self._multinames]
        return [self.name()]
    def genRandomStep(self)->int:
        try:
            if self.parameters[0]=="randint":
                low_bond=int(self.parameters[1])
                high_bond=int(self.parameters[2])
                return random.randint(low_bond,high_bond)
            else:
                return -1
        except:
            pass
        return -1
    def getTypeName(self):
        return self._TYPE_NAME[self.type]
    def __str__(self):
        return self.getTypeName()+":"+self.name()
    def __repr__(self):
        return f"{self.type};{self.name()};{self.pos};{self.length};{self.info};{self.parameters}"
def gen_label_list(csv_file):
    out=[]
    with open(csv_file,"r") as f:
        for l in f.readlines():
            lab=KEP.match(l)
            if lab!=None:
                out.append(lab)
    return out
      
def get_GlobalStart(csv_file):
    with open(csv_file,"r") as f:
        for l in f.readlines():
            lab=KEP.match(l)
            if lab!=None:
                if lab.isGlobalStart():
                    return lab 
def get_GlobalEnd(csv_file):
    with open(csv_file,"r") as f:
        for l in f.readlines():
            lab=KEP.match(l)
            if lab!=None:
                if lab.isGlobalEnd():
                    return lab 

#test
if __name__ == "__main__":
    li=gen_label_list("gdb/label.csv")
    print(li)