import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.Gic import *

class RK_Gics500(Gicv3):
    #Gicv3(dist_addr=0xFEE00000,redist_addr=0xFEF00000,maint_int=ArmPPI(num=25),gicv4=False,it_lines=288,its=Gicv3Its(pio_addr=0xFEE20000))
    
    #    gicd_iidr = Param.UInt32(
    #    0, "Distributor Implementer Identification Register"
    #)
    #gicd_pidr = Param.UInt32(0, "Peripheral Identification Register")
    #gicc_iidr = Param.UInt32(0, "CPU Interface Identification Register")
    #gicv_iidr = Param.UInt32(0, "VM CPU Interface Identification Register")
    #its = Param.Gicv3Its(NULL, "GICv3 Interrupt Translation Service")

    #dist_addr = Param.Addr("Address for distributor")
    dist_pio_delay ="000ns" #Param.Latency("10ns", "Delay for PIO r/w to distributor")
    #redist_addr = Param.Addr("Address for redistributors")
    redist_pio_delay ="000ns" #Param.Latency(
    #    "10ns", "Delay for PIO r/w to redistributors"
    #)
    interrupts_latency="1ns"
    #it_lines = Param.UInt32(
    #    1020, "Number of interrupt lines supported (max = 1020)"
    #)

    #maint_int = Param.ArmInterruptPin(
    #    "HV maintenance interrupt."
    #    "ARM strongly recommends that maintenance interrupts "
    #    "are configured to use INTID 25 (PPI Interrupt)."
    #)

    #cpu_max = Param.Unsigned(
    #    256,
    #    "Maximum number of PE. This is affecting the maximum number of "
    #    "redistributors",
    #)

    #gicv4 = Param.Bool(False, "GIC is GICv4 compatible"
    #def __init__(self, **kwargs):
    #    self.amba_id=0
    #    super(RK_Reserved,self).__init__(**kwargs)
    def getAddrRanges(self):
        redist_base_size=0x40000 if self.gicv4 else 0x20000
        distrange=AddrRange(self.dist_addr,size=0x10000)
        cpu_count=6
        redist_size=redist_base_size*cpu_count
        redistrange=AddrRange(self.redist_addr,size=redist_size)
        return [redistrange,distrange]