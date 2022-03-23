from audioop import add
import numpy as np
import math
import re
import random
import extract
from datapoint import DataPoint
import pydoc
from torch import optim
import torch
from torch import nn 

#mont mul
#window end
#window start
#special
#addr
def dataset_from_raw():
    datasets(extract.all_p)
    
TIME_ORIGIN=0
SAMPLE_PERIOD=100
def ressample(p_list:list[DataPoint]) -> list[DataPoint]:
    out_list=[]
    i=0
    p_list.sort()
    while i<len(p_list):
        p=p_list[i]
        new_p=p.copy()
        new_p.t=((p.t-TIME_ORIGIN)//SAMPLE_PERIOD)*SAMPLE_PERIOD+TIME_ORIGIN
        out_list.append(new_p)
        i+=1#next point

    return out_list
    
#dataset are build using the N possible point that are before an event
#point are number where each bit correpond to the presence of one of the possible adresses
DATASET_S=100
def isHit(p:DataPoint):
    if p.y>190:
        return True
    else:
        return False

NEGATIVE_PROPORTION=0.5
def datasets(all_p:list[DataPoint]):
    global labeled_sets,addr_set
    addr_p=[p for p in all_p if p.isAddr()]
    label_p=[p for p in all_p if not p.isAddr()]
    res_label_p=ressample([p for p in label_p])
    negative_count=int(NEGATIVE_PROPORTION*len(label_p)/(1-NEGATIVE_PROPORTION))
    res_addr_p=ressample([p for p in addr_p])
    #preparing negative labels
    negative_labels=[]
    positive_labels_t=[p.t for p in res_label_p]
    for i in range(negative_count):
        p_i=random.randint(0,len(res_addr_p)-1)
        p=res_addr_p[p_i]
        while p in negative_labels or p.t in positive_labels_t:
            p_i=random.randint(0,len(res_addr_p)-1)
            p=res_addr_p[p_i]
        negative_labels.append(p)
    for p in negative_labels:
        new_p=p.copy()
        new_p.addr="None"
        res_label_p.append(new_p)
    #NOW res_label_p contains both positive labels (real event) and negative labels (no event)
    
    raw_sets=[]
    set_horizon=DATASET_S*SAMPLE_PERIOD
    for lab in res_label_p:
        raw_set=[lab,[]]
        for p in res_addr_p:
            if abs(lab.t-p.t)<set_horizon:
                raw_set[1].append(p)
        raw_sets.append(raw_set)    
    #ressampling sets
    addr_set=list(set([p.addr for p in addr_p]))
    def addrToInt(a):
        return 2**(addr_set.index(a)) if a in addr_set else 0
    labeled_sets=[]
    for s in raw_sets:
        labeled_set=[s[0],[s[0].t-i*SAMPLE_PERIOD for i in range(-DATASET_S//2,DATASET_S//2)],[0]*DATASET_S,[[]]*DATASET_S]
        p_list=s[1]
        for i in range(len(labeled_set[1])):
            t=labeled_set[1][i]
            for p in p_list:
                if p.t==t:
                   labeled_set[3][i].append(p)
                   if isHit(p):
                        labeled_set[2][i]|=addrToInt(p.addr)
        labeled_sets.append(labeled_set)
    random.shuffle(labeled_sets)

def print_labeled_sets():
    global labeled_sets
    text=""
    for s in labeled_sets:
        lab=s[0]
        text +="label: "+str(lab.name)+" t:"+str(lab.t)+"\n"
        text+= str(s[2])+"\n"
    pydoc.pager(text)



class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv1 = nn.Conv2d(3, 6, 5)
        self.pool = nn.MaxPool2d(2, 2)
        self.conv2 = nn.Conv2d(6, 16, 5)
        self.fc1 = nn.Linear(16 * 5 * 5, 120)
        self.fc2 = nn.Linear(120, 84)
        self.fc3 = nn.Linear(84, 10)

    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = torch.flatten(x, 1) # flatten all dimensions except batch
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = self.fc3(x)
        return x
    
def try_ml_on_dataset():
    global labeled_sets,ml_sets,addr_set
    ml_sets=[]
    out_vec_events=list(set([s[0].name for s in labeled_sets]))
    for s in labeled_sets:
        out_vec=[0]*len(out_vec_events)
        out_vec[out_vec_events.index(s[0].name)]=1
        x_vec=[ [int(c) for c in list(bin(n))[2:]] for n in s[2]]
        x_vec=[x+[0]*(len(addr_set)-len(x)) for x in x_vec]
        ml_sets.append([out_vec,x_vec])
    
    #imported from example TODO => modify
    net = Net()
    for epoch in range(2):  # loop over the dataset multiple times

        running_loss = 0.0
        for i, data in enumerate(trainloader, 0):
            # get the inputs; data is a list of [inputs, labels]
            inputs, labels = data

            # zero the parameter gradients
            optimizer.zero_grad()

            # forward + backward + optimize
            outputs = net(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            # print statistics
            running_loss += loss.item()
            if i % 2000 == 1999:    # print every 2000 mini-batches
                print(f'[{epoch + 1}, {i + 1:5d}] loss: {running_loss / 2000:.3f}')
                running_loss = 0.0
