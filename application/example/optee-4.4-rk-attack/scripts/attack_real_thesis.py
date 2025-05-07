#!/usr/bin/env python
# coding: utf-8

# jupyter to python
# 
#     jupyter nbconvert --to script attack_real.ipynb

# In[1]:


import sys
import os
import importlib
def reload_module(module):
    importlib.reload(module)
from victim_graph import extract,raw,correlate,label_relate
print(extract.Point.all_subclasses())


# import

# 

# In[2]:


reload_module(extract)
FOLDER="../m5out_ll/real-fs-ta-3/"
extract.FullPoint.POINT_MODE=""
extract.FullPoint.AVERAGE_DIR=False
extract.FullPoint.SORT_TIMINGS=True
extract.FullPoint.DYNAMIC_THRE="means"
extract.FullPoint.ABNORMAL_TIMING=1000
extract.FullPoint.ABNORMAL_DELTA=300,400
extract.FullPoint.ABNORMAL_AVERAGE=500
data_rec=extract.DataRecord(FOLDER)
data_rec.load("datarec_run.drec")


# In[3]:


extract.FullPoint.Y_FUNCTION=lambda self: sum(self.timing_averages)
#extract.FullPoint.compute_dynamic_thre(data_rec.all_p,0.05e8,200,max_timing=300,max_thre=16)


# 

# In[4]:


#data_rec.save("datarec.json")


# In[5]:


raw.LENGTH_INCH=200
raw.HEIGHT_INCH=4
raw.ROI_FOCUS=False
raw.PT_SIZE=100
#raw.draw(data_rec)


# In[6]:


import mbedtls
reload_module(mbedtls)
delta_avg_factor=32
#extract.FullPoint.Y_FUNCTION=lambda self: sum(self.timings)
def _y(p):
    return sum(p.timing_averages) if "38" in p.name() else -sum(p.timing_averages)
x_vec,y_vecs=mbedtls.sample(data_rec,y=_y,delta_avg_factor=delta_avg_factor)


# In[7]:


import mbedtls
reload_module(mbedtls)
promi={"0x38":1*delta_avg_factor, "0x346":0.5*delta_avg_factor}
peaks=mbedtls.window_detect(x_vec,y_vecs,prominence=promi,min_distance=90*32/delta_avg_factor)
mpoints,ROI,mpoints_y=mbedtls.peaks_to_m_list(x_vec,y_vecs,peaks,"0x38","0x346",proxy_wnd=0.1e7)
print(mpoints[-1])


# In[8]:


import mbedtls
import math
reload_module(mbedtls)
correct=0
_round=round
orginal_SM=mbedtls.SM_from_key(data_rec.path("private.pem"))
Mpoints=mpoints[0:]
deducted_sm,Mlen,Slen=mbedtls.SM_series_deduction(Mpoints,ROI,_round=_round,correct=correct,totalbit=1024,S_size_factor=0.8,M_size_factor=1.0)
print(deducted_sm)
print(orginal_SM)
print("M:",orginal_SM.count("M"),deducted_sm.count("M"))
print("S:",orginal_SM.count("S"),deducted_sm.count("S"))
print("totalbit:",deducted_sm.count("M")*6+deducted_sm.count("S"))
mbedtls.LENGTH_INCH=100
mbedtls.HEIGHT_INCH=12
mbedtls.draw(data_rec,x_vec,y_vecs,peaks,zoom_x=[0.04,0.99],filename="peak.png",
             ROI=ROI,m_points=Mpoints,series_sm=deducted_sm,Slen=Slen,Mlen=Mlen)


# In[9]:


import mbedtls
reload_module(mbedtls)
pem_priv_key=mbedtls.PEM_to_private_key(data_rec.path("private.pem"))


# In[10]:


import mbedtls
reload_module(mbedtls)
keys=mbedtls.SM_series_to_keys(deducted_sm,1024)
for k in keys:
    print(len(k),k)
    print("real","".join(["0"]*((len(k)-len(pem_priv_key))))+pem_priv_key)
print("count:",mbedtls.count_possible_keys(keys))
print(pem_priv_key)
match=mbedtls.check_match(pem_priv_key,keys)
print("match:",match)
print(match)
print("0"*((len(match)-len(pem_priv_key)))+pem_priv_key)
print(mbedtls.total_known_bit(match),"/ 1024")


# In[11]:


import mbedtls
reload_module(mbedtls)
#keys=["001XXXXX001XXXXX1XXXXX01XXXXX001XXXXX1XXXXX01XXXXX001XXXXX1XXXXX001XXXXX1XXXXX00001XXXXX001XXXXX0001XXXXX1XXXXX1XXXXX001XXXXX1XXXXX01XXXXX001XXXXX1XXXXX1XXXXX001XXXXX000001XXXXX00001XXXXX1XXXXX01XXXXX01XXXXX01XXXXX01XXXXX0001XXXXX01XXXXX1XXXXX1XXXXX1XXXXX01XXXXX1XXXXX00001XXXXX1XXXXX1XXXXX001XXXXX01XXXXX1XXXXX1XXXXX01XXXXX01XXXXX1XXXXX01XXXXX0001XXXXX1XXXXX01XXXXX01XXXXX1XXXXX001XXXXX01XXXXX01XXXXX1XXXXX1XXXXX001XXXXX1XXXXX1XXXXX1XXXXX01XXXXX1XXXXX0000001XXXXX0001XXXXX01XXXXX1XXXXX01XXXXX0001XXXXX1XXXXX1XXXXX001XXXXX001XXXXX001XXXXX01XXXXX01XXXXX01XXXXX1XXXXX1XXXXX1XXXXX01XXXXX0001XXXXX000001XXXXX01XXXXX001XXXXX1XXXXX001XXXXX1XXXXX1XXXXX1XXXXX1XXXXX1XXXXX01XXXXX01XXXXX01XXXXX01XXXXX01XXXXX1XXXXX1XXXXX1XXXXX1XXXXX001XXXXX1XXXXX1XXXXX1XXXXX1XXXXX1XXXXX01XXXXX0001XXXXX001XXXXX1XXXXX1XXXXX1XXXXX0001XXXXX1XXXXX0001XXXXX1XXXXX1XXXXX01XXXXX1XXXXX1XXXXX000001XXXXX1XXXXX1XXXXX1XXXXX1XXXXX1XXXXX00000001XXXXX01XXXXX01XXXXX1XXXXX1XXXXX1XXXXX1XXXXX001XXXXX1XXXXX1XXXXX1XXXXX1XXXXX1XXXXX1XXXXX1XXXXX001XXXXX01XXXXX1XXXXX0001"]
for p in keys:
    print(mbedtls.total_known_bit(p),"/ 1024")
mbedtls.public_numbers(data_rec.path("public.pem"))


# In[12]:


import mbedtls
reload_module(mbedtls)
line_count=5
mbedtls.HEIGHT_INCH=2*line_count
mbedtls.LENGTH_INCH=100//line_count
z_x=[0.04,0.99]
zoom_x=[[z_x]]
zoom_x=[[z_x[0]+(z_x[1]-z_x[0])*(i/line_count),z_x[0]+(z_x[1]-z_x[0])*((i+1)/line_count)] for i in range(0,line_count)]
mbedtls.draw_sm_window(data_rec,zoom_x=zoom_x,
             m_points=Mpoints,m_points_label="0x346",
             series_sm=deducted_sm,Slen=Slen,Mlen=Mlen,filename="sm_decode_z.svg",
             down_sample=128)


# In[13]:


reload_module(raw)
roi=[0.05,0.16] 
speed_cor=[1.0,1.0,0.98]
offset_cor=[0,0,-0.004]
down_sample=[2,2,1]
i=0

reload_module(raw)
reload_module(raw.sampling)
if data_rec!=None:
    raw.LENGTH_INCH=18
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
    raw.draw(data_rec,filename="zoom.illus.svg",min_t=min_t,max_t=max_t,down_sample=down_sample[i])
    i+=1


# In[1]:


#Render Peaks vs traces
reload_module(mbedtls)
mbedtls.LENGTH_INCH=18
mbedtls.HEIGHT_INCH=4

mbedtls.draw_synthetic_peaks(data_rec,x_vec,y_vecs,peaks,zoom_x=[0.04,0.16],filename="peaks.svg",
             ROI=ROI,star_size=30,down_sample=4)

