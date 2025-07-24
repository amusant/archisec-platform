import math
import m5
from m5.objects import *
from m5.options import *
class CpuClusterTools:
    def ccsidr(self,cache):
        ccsidr=0x0
        #CCSIDR
        #NumSets, bits [27:13]
        #   (Number of sets in cache) - 1,  
        #   therefore a value of 0 indicates 1 set in the cache.
        #   The number of sets does not have to be a power of 2.
        ccsidr|=((int(cache.size)//int(cache.assoc)//64)-1)<<13
        #Associativity, bits [12:3]
        #   (Associativity of cache) - 1, 
        #   therefore a value of 0 indicates an associativity of 1. 
        #   The associativity does not have to be a power of 2.
        ccsidr|=(int(cache.assoc-1))<<3
        #LineSize, bits [2:0]
        #   (Log2(Number of bytes in cache line)) - 4. For example:
        #   
        #   For a line length of 16 bytes: Log2(16) = 4, LineSize entry = 0. This is the minimum line length.
        #   For a line length of 32 bytes: Log2(32) = 5, LineSize entry = 1.
        #64 byte line
        ccsidr|=(int(math.log2(64))-4)<<(0)
        return ccsidr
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
        if hasattr(self,"l2"):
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
            ccsidr_map[0]=self.ccsidr(cpu.dcache)
        if hasattr(cpu,"icache"):
            ccsidr_map[1]=self.ccsidr(cpu.icache)
        if hasattr(self,"l2"):
            ccsidr_map[2]=self.ccsidr(self.l2)
        return ccsidr_map
    def _add_tag_tracker(self,cache):
        if type(cache.tags)!=TagTracker:
                cache.tags=TagTracker(tags=cache.tags)