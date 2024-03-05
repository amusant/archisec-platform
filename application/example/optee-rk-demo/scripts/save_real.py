#!/usr/bin/env python
# coding: utf-8

# jupyter to python
# 
#     jupyter nbconvert --to script save_real.ipynb

# In[1]:


import sys
import os
import importlib
def reload_module(module):
    importlib.reload(module)
from victim_graph import extract,raw,correlate,label_relate
print(extract.Point.all_subclasses())
SAVE_M5OUT="../m5out_ll/real-fs-ta-3"
print(SAVE_M5OUT)


# import

# 

# In[ ]:


reload_module(extract)
extract.FullPoint.POINT_MODE=""
extract.FullPoint.AVERAGE_DIR=False
extract.FullPoint.SORT_TIMINGS=True
extract.FullPoint.DYNAMIC_THRE="means"
extract.FullPoint.ABNORMAL_TIMING=1000
extract.FullPoint.ABNORMAL_DELTA=300,400
extract.FullPoint.ABNORMAL_AVERAGE=500
data_rec=extract.do_from(SAVE_M5OUT,"multi-run/output.fuse",gdbfile=None)


# In[ ]:


dic={'3a':("_timing_14","_timing_0"), '346':("_timing_14","_timing_0")}
extract.FullPoint.Y_FUNCTION=lambda self: sum(self.timing_averages)

#extract.FullPoint.compute_dynamic_thre(data_rec.all_p,0.05e8,200,max_timing=300,max_thre=16)


# 

# In[ ]:


extract.FullPoint.compute_local_averages(data_rec.all_p,0.01e7)


# In[ ]:


#extract.FullPoint.Y_FUNCTION=lambda self: sum(self.timings)
raw.LENGTH_INCH=200
raw.HEIGHT_INCH=4
raw.ROI_FOCUS=False
raw.PT_SIZE=100
raw.draw(data_rec)


# In[ ]:


data_rec.save("datarec_run.drec")
#data_rec2=extract.DataRecord("../m5out_ll/real-fs-ta") 
#data_rec2.load("datarec.json")
#data_rec2.save("datarec2.json")

