import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import tikz

class CacheCell:
    def __init__(self,way,index):
        self.way=way
        self.index=index
        self._state=None
    def state(self,state):
        self._state=state
    def draw(self):
        if self._state is not None:
            pass
class CacheFrame:
    def __init__(self,index_count,assoc,name=None):
        self.name=name
        self.assoc=assoc
        self.index_count=index_count
    def process_dump_line(self,l):
        pass
    def draw_frame(self):
        pic=tikz.Picture()
        
        
class CacheVideoGen():
    """
        1 0x9f...
        2 0x8...
        3 0x6...
        4+a from prime set [were is the set it from]
        -4-a from victims  [were a is the victims id]
    """
    def __init__(self,assoc,index_size,victims):
        self.assoc=assoc
        self.index_size = index_size
        self.victims_addr=victims
        self.frame=[]
        
    def add_frame_from_source(self,file):
        """Proces a file to add its frame to the frame set

        Args:
            file (_type_): _description_
        """