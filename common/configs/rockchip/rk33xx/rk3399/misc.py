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
