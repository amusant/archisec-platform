
import importlib
def reload_module(module):
    importlib.reload(module)
from datarecord import DataRecord,FullPoint,KeyExecutionPoint
import scipy
import scipy.signal
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import sampling
import math
import tools
import sys
import cryptography
import cryptography.x509
import cryptography.hazmat.primitives.serialization
def binary_from_key(filename,d):
    with open(filename,"rb") as f:
        pem=cryptography.hazmat.primitives.serialization.load_pem_private_key(f.read(),password=None)
    if(d=="d"):
        d=pem.private_numbers().d
    elif(d=="dp"):
        d=pem.private_numbers().dmp1
    elif(d=="dq"):
        d=pem.private_numbers().dmq1
    p=pem.private_numbers().p
    q=pem.private_numbers().q
    bits=f"{d:b}"
    return bits
def kfactor_from_key(filename):
    pem=None
    with open(filename,"rb") as f:
        pem=cryptography.hazmat.primitives.serialization.load_pem_private_key(f.read(),password=None)
    p=pem.private_numbers().p
    q=pem.private_numbers().q
    d=pem.private_numbers().d
    e=pem.public_key().public_numbers().e
    n=pem.public_key().public_numbers().n
    k=(e*d-1)/(n-p-q+1)
    return k
    
def SM_from_key(filename,d,wnd_len=6):
    _wnd_len=wnd_len
    pem=None
    with open(filename,"rb") as f:
        pem=cryptography.hazmat.primitives.serialization.load_pem_private_key(f.read(),password=None)
    if(d=="d"):
        d=pem.private_numbers().d
    elif(d=="dp"):
        d=pem.private_numbers().dmp1
    elif(d=="dq"):
        d=pem.private_numbers().dmq1
    p=pem.private_numbers().p
    q=pem.private_numbers().q
    bits=f"{d:b}"
    i=0
    SM=""
    #bit skip
    while i<len(bits):
        b=int(bits[i])
        if b!=0:
            break
        i+=1
    while i<len(bits):
        b=int(bits[i])
        if b!=0:
            if i+_wnd_len>len(bits):
                while i<len(bits):
                    SM+="X"
                    i+=1
            else:
                i+=_wnd_len
                SM+="M"
        else:
             i+=1  
             SM+="S"
    return SM