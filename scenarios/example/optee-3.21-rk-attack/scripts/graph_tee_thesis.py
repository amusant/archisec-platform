#!/usr/bin/env python
# coding: utf-8

# In[2]:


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


# import

# 

# In[ ]:


reload_module(extract)
FOLDER_LRU_M="../m5out/rk-lru-comp/scan-fs-ta-final-lru-m"
FOLDER_LRU="../m5out/rk-lru-comp/scan-fs-ta-final-lru"
FOLDER_REAL="../m5out/rk-lru-comp/real-fs-ta-lru"
FOLDER_TLRU_M="../m5out/rk-lru-comp/scan-fs-ta-final-tlru-m"
FOLDER_TLRU="../m5out/rk-lru-comp/scan-fs-ta-final-tlru"
lru_rec=None
tlru_rec=None
lru_m_rec=None
extract.FullPoint.POINT_MODE=""
extract.FullPoint.AVERAGE_DIR=False
extract.FullPoint.SORT_TIMINGS=True
extract.FullPoint.DYNAMIC_THRE="means"
extract.FullPoint.ABNORMAL_TIMING=1000
extract.FullPoint.ABNORMAL_DELTA=300,400
extract.FullPoint.ABNORMAL_AVERAGE=500
extract.FullPoint.UNIFIED_NAME=True
lru_rec=extract.do_from(FOLDER_LRU,"extract.res",gdbfile="output.gdb")
lru_m_rec=extract.do_from(FOLDER_LRU_M,"extract.res",gdbfile="output.gdb")
tlru_m_rec=extract.do_from(FOLDER_TLRU_M,"extract.res",gdbfile="output.gdb")
tlru_rec=extract.do_from(FOLDER_TLRU,"extract.res",gdbfile="output.gdb")
real_rec=extract.do_from(FOLDER_REAL,"output.res.10",gdbfile=None)


# In[4]:


#dic={'3a':("_timing_14","_timing_0"), '346':("_timing_14","_timing_0")}

extract.FullPoint.Y_FUNCTION=lambda self: sum(self.ftimings)


# 

# In[5]:


#extract.FullPoint.Y_FUNCTION=lambda self: sum(self.timing_averages)
#for data_rec in [lru_rec,tlru_rec,real_rec,lru_m_rec]:
#    if data_rec!=None:
#        std=data_rec.get_avg_time_sample()
#        horizon=16*std
#        print(std,0.01e7/std,horizon)
#        extract.FullPoint.compute_local_averages(data_rec.all_p,horizon)


# In[ ]:


for data_rec in [lru_rec,tlru_m_rec,tlru_rec,real_rec,lru_m_rec]:
    if data_rec!=None:
        raw.LENGTH_INCH=200
        raw.HEIGHT_INCH=4
        raw.ROI_FOCUS=False
        raw.NO_SPECIAL=True
        raw.PT_SIZE=100
        raw.draw(data_rec,filename="raw.full.png")


# In[ ]:


roi=[0.055,0.09] 
speed_cor=[1.0,1.0,0.98,1.0]
offset_cor=[0,0,-0.004,0.0]
down_sample=[2,2,1,2]
i=0
min_max_y=[
    [None,2200],
    [None,2200],
    [None,2500],
    [None,2200],
]
reload_module(raw)
reload_module(raw.sampling)
reload_module(raw.draw_tools)
for data_rec in [lru_rec,tlru_rec,tlru_m_rec,tlru_rec,real_rec,lru_m_rec]:
    if data_rec!=None:
        raw.LENGTH_INCH=12
        raw.HEIGHT_INCH=2.5
        raw.NO_SPECIAL= True
        raw.PT_SIZE=400
        raw.KEP_VLINE_SIZE=2.0
        raw.ROI_FOCUS=False
        raw.KEP_TICK_SIZE=30
        raw.SMALL_FONT_SIZE=12
        raw.MEDIUM_FONT_SIZE=12
        raw.BIGGER_FONT_SIZE=20
        raw.REVERSE_CURV_ZORDER=True
        roi_t=[data_rec.min_t(),data_rec.max_t()]
        scale=(roi_t[1]-roi_t[0])*speed_cor[i]
        min_t,max_t=scale*(roi[0]+offset_cor[i])+roi_t[0],(scale)*roi[1]+roi_t[0]
        #self._timing_avg
        min_y,max_y=min_max_y[i]
        
        raw.draw(data_rec,filename="zoom.roi.svg",min_t=min_t,max_t=max_t,max_y=max_y,min_y=min_y,down_sample=down_sample[i])
        i+=1


# In[ ]:


import separability
reload_module(separability)
for data_rec in [lru_rec,tlru_rec]:
    if data_rec!=None:
        separability.HORIZON_FACTOR=50
        separability.HEIGHT_INCH=14
        separability.LENGTH_INCH=12
        separability.PT_SIZE=800
        separability.SMALL_FONT_SIZE=12
        separability.MEDIUM_FONT_SIZE=12
        separability.BIGGER_FONT_SIZE=20
        separability.REVERSE_CURV_ZORDER=True
        separability.draw(data_rec.all_p,path=data_rec.path(),double_sided=True,filename="sep.wnd.svg")
        


# In[ ]:


reload_module(correlate)
for data_rec in [lru_rec]:
    if data_rec!=None:
        correlate.HORIZON_FACTOR=500
        correlate.HEIGHT_INCH=4
        correlate.LENGTH_INCH=12
        correlate.PT_SIZE=800
        correlate.WSPACE=0.1
        correlate.HSPACE=1
        correlate.SMALL_FONT_SIZE=12
        correlate.MEDIUM_FONT_SIZE=12
        correlate.BIGGER_FONT_SIZE=20
        correlate.TICK_PER_INCH=0.5
        correlate.REVERSE_CURV_ZORDER=True
        correlate.window_draw(data_rec.all_p,no_control_group=True,path=data_rec.path(),filename="corr.wnd.svg")


# In[ ]:


#ZOOM ON LRU M for window measurement démo

#lru_m_rec (M point are placed at the start of window, instead of inside them)

roi=[0.06,0.09] 
speed_cor=[1.0,1.0,0.98]
offset_cor=[0,0,-0.004]
down_sample=[2,2,1]
i=0

reload_module(raw)
reload_module(raw.sampling)
for data_rec in [lru_m_rec]:
    if data_rec!=None:
        raw.LENGTH_INCH=12
        raw.HEIGHT_INCH=2.5
        raw.NO_SPECIAL= True
        raw.PT_SIZE=400
        raw.ROI_FOCUS=False
        raw.KEP_TICK_SIZE=3.0
        raw.SMALL_FONT_SIZE=12
        raw.MEDIUM_FONT_SIZE=12
        raw.BIGGER_FONT_SIZE=20
        raw.REVERSE_CURV_ZORDER=True
        raw.NO_LEGEND=True
        roi_t=[data_rec.min_t(),data_rec.max_t()]
        scale=(roi_t[1]-roi_t[0])*speed_cor[i]
        min_t,max_t=scale*(roi[0]+offset_cor[i])+roi_t[0],(scale)*roi[1]+roi_t[0]
        #self._timing_avg
        raw.draw(data_rec,filename="zoom.measure.svg",min_t=min_t,max_t=max_t,down_sample=down_sample[i])
        i+=1


# In[ ]:


import mbedtls
reload_module(mbedtls)
for data_rec in [lru_rec]:
    delta_avg_factor=32
    #extract.FullPoint.Y_FUNCTION=lambda self: sum(self.timings)
    def _y(p):
        return sum(p.timing_averages) if "38" in p.name() else -sum(p.timing_averages)
    promi={"0x38":1*delta_avg_factor, "0x346":0.5*delta_avg_factor}
    x_vec,y_vecs=mbedtls.sample(data_rec,y=_y,delta_avg_factor=delta_avg_factor)
    peaks=mbedtls.window_detect(x_vec,y_vecs,prominence=promi,min_distance=90*32/delta_avg_factor)
    mpoints,ROI,mpoints_y=mbedtls.peaks_to_m_list(x_vec,y_vecs,peaks,"0x38","0x346",proxy_wnd=0.1e7)
    mbedtls.LENGTH_INCH=100
    mbedtls.HEIGHT_INCH=12
    mbedtls.draw(data_rec,x_vec,y_vecs,peaks,zoom_x=[0.04,0.99],filename="peak.test.png",)

