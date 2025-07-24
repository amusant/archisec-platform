import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
from m5.util.fdthelper import *
import m5.debug
from common.Caches import *



class MemBus(SystemXBar):
    width=64
    frontend_latency = 10
    forward_latency = 4
    response_latency = 5
    snoop_response_latency = 4

    # Use a snoop-filter by default
    snoop_filter = SnoopFilter(lookup_latency=1)

    # This specialisation of the coherent crossbar is to be considered
    # the point of coherency, as there are no (coherent) downstream
    # caches.
    point_of_coherency = True

    # This specialisation of the coherent crossbar is to be considered
    # the point of unification, it connects the dcache and the icache
    # to the first level of unified cache. This is needed for systems
    # without caches where the SystemXBar is also the point of
    # unification.
    point_of_unification = True
    
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio

class RK3399_Main_Interconnect(NoncoherentXBar):
    width=128
    frontend_latency = 0
    forward_latency = 0
    response_latency = 0
    #snoop_response_latency = 4
    clk_domain=SrcClockDomain(clock="1400MHz")

    
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
    
class RK3399_CCI_Interconnect(SystemXBar):
    width=128
    frontend_latency = 0
    forward_latency = 0
    response_latency = 0
    snoop_response_latency = 1
    clk_domain=SrcClockDomain(clock="1600MHz")
    # Use a snoop-filter by default
    snoop_filter = SnoopFilter(lookup_latency=0)

    # This specialisation of the coherent crossbar is to be considered
    # the point of coherency, as there are no (coherent) downstream
    # caches.
    point_of_coherency = True

    # This specialisation of the coherent crossbar is to be considered
    # the point of unification, it connects the dcache and the icache
    # to the first level of unified cache. This is needed for systems
    # without caches where the SystemXBar is also the point of
    # unification.
    point_of_unification = True
    
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
   
class RK3399_PeriSlave_Interconnect(NoncoherentXBar):
    width=128
    frontend_latency = 0
    forward_latency = 0
    response_latency = 0
    #snoop_response_latency = 4
    clk_domain=SrcClockDomain(clock="1200MHz")
    # Use a snoop-filter by default
    #snoop_filter = SnoopFilter(lookup_latency=1)
#
    ## This specialisation of the coherent crossbar is to be considered
    ## the point of coherency, as there are no (coherent) downstream
    ## caches.
    #point_of_coherency = True
#
    ## This specialisation of the coherent crossbar is to be considered
    ## the point of unification, it connects the dcache and the icache
    ## to the first level of unified cache. This is needed for systems
    ## without caches where the SystemXBar is also the point of
    ## unification.
    #point_of_unification = True
    
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio 
    
class RK3399_PeriHP_Interconnect(NoncoherentXBar):
    width=32
    frontend_latency = 0
    forward_latency = 0
    response_latency = 0
    #snoop_response_latency = 4
    clk_domain=SrcClockDomain(clock="500MHz")
    # Use a snoop-filter by default
    #snoop_filter = SnoopFilter(lookup_latency=1)
#
    ## This specialisation of the coherent crossbar is to be considered
    ## the point of coherency, as there are no (coherent) downstream
    ## caches.
    #point_of_coherency = True
#
    ## This specialisation of the coherent crossbar is to be considered
    ## the point of unification, it connects the dcache and the icache
    ## to the first level of unified cache. This is needed for systems
    ## without caches where the SystemXBar is also the point of
    ## unification.
    #point_of_unification = True
    
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
    
class RK3399_PeriLP_Interconnect(NoncoherentXBar):
    width=32
    frontend_latency = 0
    forward_latency = 0
    response_latency = 0
    #snoop_response_latency = 4
    clk_domain=SrcClockDomain(clock="500MHz")
    # Use a snoop-filter by default
    #snoop_filter = SnoopFilter(lookup_latency=1)
#
    ## This specialisation of the coherent crossbar is to be considered
    ## the point of coherency, as there are no (coherent) downstream
    ## caches.
    #point_of_coherency = True
#
    ## This specialisation of the coherent crossbar is to be considered
    ## the point of unification, it connects the dcache and the icache
    ## to the first level of unified cache. This is needed for systems
    ## without caches where the SystemXBar is also the point of
    ## unification.
    #point_of_unification = True
    
    badaddr_responder = BadAddr(warn_access="warn")
    default = Self.badaddr_responder.pio
    
    
class RK3399_LP_Bridge(Bridge):

    #mem_side_port = RequestPort(
    #    "This port sends requests and " "receives responses"
    #)
    #master = DeprecatedParam(
    #    mem_side_port, "`master` is now called `mem_side_port`"
    #)
    #cpu_side_port = ResponsePort(
    #    "This port receives requests and " "sends responses"
    #)
    #slave = DeprecatedParam(
    #    cpu_side_port, "`slave` is now called `cpu_side_port`"
    #)
    #clk_domain=SrcClockDomain(clock="400MHz")
    req_size = 1#Param.Unsigned(16, "The number of requests to buffer")
    resp_size = 1# Param.Unsigned(16, "The number of responses to buffer")
    #32bit,100MB/S
    delay ="10ns" # Param.Latency("0ns", "The latency of this bridge")

    
class RK3399_HP_Bridge(Bridge):

    #mem_side_port = RequestPort(
    #    "This port sends requests and " "receives responses"
    #)
    #master = DeprecatedParam(
    #    mem_side_port, "`master` is now called `mem_side_port`"
    #)
    #cpu_side_port = ResponsePort(
    #    "This port receives requests and " "sends responses"
    #)
    #slave = DeprecatedParam(
    #    cpu_side_port, "`slave` is now called `cpu_side_port`"
    #)
    #clk_domain=SrcClockDomain(clock="400MHz")
    req_size = 1#Param.Unsigned(16, "The number of requests to buffer")
    resp_size = 1# Param.Unsigned(16, "The number of responses to buffer")
    #32bit,100MB/S
    delay ="10ns" # Param.Latency("0ns", "The latency of this bridge")
    

class RK3399_CCI_Bridge_M0(Bridge):
    #to Peri_interconnnect
    #mem_side_port = RequestPort(
    #    "This port sends requests and " "receives responses"
    #)
    #master = DeprecatedParam(
    #    mem_side_port, "`master` is now called `mem_side_port`"
    #)
    #cpu_side_port = ResponsePort(
    #    "This port receives requests and " "sends responses"
    #)
    #slave = DeprecatedParam(
    #    cpu_side_port, "`slave` is now called `cpu_side_port`"
    #)
    #clk_domain=SrcClockDomain(clock="400MHz")
    req_size = 4#Param.Unsigned(16, "The number of requests to buffer")
    resp_size = 4# Param.Unsigned(16, "The number of responses to buffer")
    #100MB/s@600Mhz,128bit(16 byte)
    delay ="0ns" # Param.Latency("0ns", "The latency of this bridge")
    
class RK3399_CCI_Bridge_M1(Bridge):
    #to Main_interconnnect
    #mem_side_port = RequestPort(
    #    "This port sends requests and " "receives responses"
    #)
    #master = DeprecatedParam(
    #    mem_side_port, "`master` is now called `mem_side_port`"
    #)
    #cpu_side_port = ResponsePort(
    #    "This port receives requests and " "sends responses"
    #)
    #slave = DeprecatedParam(
    #    cpu_side_port, "`slave` is now called `cpu_side_port`"
    #)
    #clk_domain=SrcClockDomain(clock="400MHz")
    req_size = 1#Param.Unsigned(16, "The number of requests to buffer")
    resp_size = 1# Param.Unsigned(16, "The number of responses to buffer")
    #100MB/s@600Mhz,128bit(16 byte)
    delay ="10ns" # Param.Latency("0ns", "The latency of this bridge")
    
