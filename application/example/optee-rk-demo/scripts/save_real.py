#!/usr/bin/env python
# coding: utf-8

# jupyter to python
# 
#     jupyter nbconvert --to script save_real.ipynb

# In[4]:


import sys
import os
import importlib
import ipynbname
def reload_module(module):
    importlib.reload(module)
#__file__=ipynbname.name()
try:
    __file__=globals()['__vsc_ipynb_file__']
    os.system(f"jupyter nbconvert --to script {__file__}")
except:
    pass
print("FILE:",__file__)
from victim_graph import extract,raw,correlate,label_relate
print(extract.Point.all_subclasses())
SAVE_M5OUT="../m5out/real-fs-ta-4/"
print(SAVE_M5OUT)


# import

# 

# In[4]:


reload_module(extract)
MULTI_RUN="multi-run2/"
#cat *.log *.log.*>> output.fuse 
extract.FullPoint.POINT_MODE=""
extract.FullPoint.AVERAGE_DIR=False
extract.FullPoint.SORT_TIMINGS=True
extract.FullPoint.DYNAMIC_THRE="means"
extract.FullPoint.ABNORMAL_TIMING=1000
extract.FullPoint.ABNORMAL_DELTA=300,400
extract.FullPoint.ABNORMAL_AVERAGE=500
data_rec=extract.do_from(SAVE_M5OUT,MULTI_RUN+"/output.fuse",gdbfile=None)
ref_rec=extract.do_from(SAVE_M5OUT,MULTI_RUN+"/output.res",gdbfile=None)


# In[5]:


dic={'3a':("_timing_14","_timing_0"), '346':("_timing_14","_timing_0")}
extract.FullPoint.Y_FUNCTION=lambda self: sum(self.timing_averages)

#extract.FullPoint.compute_dynamic_thre(data_rec.all_p,0.05e8,200,max_timing=300,max_thre=16)


# 

# In[6]:


avg_smp=ref_rec.get_avg_time_sample()
sample=avg_smp*4
print(avg_smp,sample,0.01e7)
extract.FullPoint.compute_local_averages(data_rec.all_p,sample)#0.01e7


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

