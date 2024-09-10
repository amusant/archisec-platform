import os
import m5
import _m5
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
from m5.util.fdthelper import *
import m5.debug
from common.Caches import *
from rk_cluster import *




class RkSystemBase():
    _cache_line_size = 64
    def clidr(self,cpu):
        clidr=0x0
        #Ctype<n>, bits [3(n-1)+2:3(n-1)], for n = 7 to 1
        #0b000 : no cache
        #0b001 : instruction
        #0b010 : data
        #0b011: separate instruction and data
        #0b100: Unified cache.
        dcache=hasattr(cpu,"dcache")
        icache=hasattr(cpu,"icache")
        if dcache:
            clidr|=(0b010)<<(0*3)
        if icache:
            clidr|=(0b001)<<(0*3)
        if hasattr(cpu._cluster,"l2"):
            clidr|=(0b100)<<(1*3)
        #ICB, bits [32:30]
        #0b000 -> 0b111 (number of the Inner cache boundary)
        clidr|=(0)<<30
        #LoC, bits [26:24]
        clidr|=(2)<<24
        #LoUIS, bits [23:21]
        #Level of Unification Inner Shareable for the cache hierarchy.
        clidr|=(1)<<21#LoUIS field of 0b001 to match current ARM implementations
        #LoUU, bits [29:27]
        #Level of Unification Uniprocessor for the cache hierarchy.
        clidr|=(1)<<27
        return clidr
    def ccsidr_map(self,cpu):
        #CSSELR_EL1, Cache Size Selection Register
        #Level, bits [3:1]
        #InD, bit [0]
        #   0b0 Data or unified cache
        #   0b1 Instruction
        
        ccsidr_map={}
        if hasattr(cpu,"dcache"):
            ccsidr_map[0]=cpu.dcache.ccsidr()
        if hasattr(cpu,"icache"):
            ccsidr_map[1]=cpu.icache.ccsidr()
        if hasattr(cpu._cluster,"l2"):
            ccsidr_map[2]=cpu._cluster.l2.ccsidr()
        return ccsidr_map


            
    def init_isa_for_cpu(self,cpu,isa):
        #cpu is the main CPU (secondary is provided
        # as an atttribute "_peer_cpu")
        isa.midr=cpu.midr()
        isa.clidr=self.clidr(cpu)
        isa.ccsidr=self.ccsidr_map(cpu)
        if hasattr(cpu,"_peer_cpu"):
            cpu._peer_cpu.isa[0].midr=isa.midr
            cpu._peer_cpu.isa[0].clidr=isa.clidr
            cpu._peer_cpu.isa[0].ccsidr=isa.ccsidr
        





