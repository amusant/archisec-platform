import re
from .point import Point
        

            
class DataPoint(Point):
    def __init__(self,):
        self.special=False
        self.x=0
    def value(self):
        return 0
    @staticmethod
    def match(line):
        return False
    def copy(self):
        return False
    def isTiming(self):
            return True
    def isData(self):
            return True
    def __bool__(self):
        return True