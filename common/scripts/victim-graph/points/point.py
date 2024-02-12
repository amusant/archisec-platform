import numpy as np
import math
import re
import json


class Point:
    def __init__(self):
        self.__ignored_attr__=[]
    @classmethod
    def __all_subclasses(cls):
        return set(cls.__subclasses__()).union(
                [s for c in cls.__subclasses__() for s in c.__all_subclasses()])
    @staticmethod
    def all_subclasses():
        return Point.__all_subclasses()
    @classmethod
    def match_subclasses(cls,l):
        for c in Point.all_subclasses():
            m=c.match(l) 
            if m:
                return m
        return False           
    def name(self)->str:
        return self._name
    #t
    @staticmethod
    def match(l):
            return False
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
    def isData(self):
            return False
    def isLabel(self):
            return False
    def __set_auto_attr__(self,_name,_value):
        if not hasattr(self,"__auto_attr__"):
            self.__auto_attr__={}
        self.__auto_attr__[_name]=_value  
    def __has_auto_attr__(self,_name):
        if _name=="__auto_attr__":
            return False
        if hasattr(self,"__auto_attr__"):
            if _name in self.__auto_attr__:
                return True
        return False
    def __get_auto_attr__(self,_name):
        if hasattr(self,"__auto_attr__"):
            if _name in self.__auto_attr__:
                _v=self.__auto_attr__[_name]
                if type(v)==str:
                    return getattr(self,v)
                else:
                    return v(self)
        return None
    def toJSON(self):
        _dict=self.__dict__
        return {"type":type(self).__name__,
                 "dict":{k:_dict[k]for k in _dict if k!="__auto_attr__" and not k in self.__ignored_attr__}}
    def fromJSON(self,json):
        pass
    def __bool__(self):
        return False