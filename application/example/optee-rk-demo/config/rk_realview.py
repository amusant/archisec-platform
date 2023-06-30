import traceback
import code
from m5.defines import buildEnv
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.ArmSystem import ArmExtension
from m5.objects.ClockDomain import ClockDomain, SrcClockDomain
from m5.objects.VoltageDomain import VoltageDomain
from m5.objects.Device import (
    BasicPioDevice,
    PioDevice,
    IsaFake,
    BadAddr,
    DmaDevice,
)
from m5.objects.PciHost import *
from m5.objects.Ethernet import NSGigE, IGbE_igb, IGbE_e1000
from m5.objects.Ide import *
from m5.objects.Platform import Platform
from m5.objects.Terminal import Terminal
from m5.objects.Uart import Uart
from m5.objects.SimpleMemory import SimpleMemory
from m5.objects.GenericTimer import *
from m5.objects.Gic import *
from m5.objects.MHU import MHU, Scp2ApDoorbell, Ap2ScpDoorbell
from m5.objects.EnergyCtrl import EnergyCtrl
from m5.objects.ClockedObject import ClockedObject
from m5.objects.SubSystem import SubSystem
from m5.objects.Graphics import ImageFormat
from m5.objects.ClockedObject import ClockedObject
from m5.objects.PS2 import *
from m5.objects.VirtIOMMIO import MmioVirtIO
from m5.objects.Display import Display, Display1080p
from m5.objects.Scmi import *
from m5.objects.SMMUv3 import SMMUv3
from m5.objects.PciDevice import PciLegacyIoBar, PciIoBar

from m5.objects.CfiMemory import CfiMemory
#realview objects
from m5.objects.RealView import A9SCU,GenericArmPciHost,RealView
from m5.objects.RealView import RealViewCtrl,RealViewOsc,RealViewTemperatureSensor
from m5.objects.RealView import AmbaFake

#uart 
from m5.objects.RealView import Pl011

#timer and watchdog 
from m5.objects.RealView import CpuLocalTimer,Sp804,Sp805,GenericWatchdog
#RTC 
from m5.objects.RealView import PL031
#PS/2
from m5.objects.RealView import Pl050
#Display
from m5.objects.RealView import Pl111,HDLcd
#MEM tools
from m5.objects.RealView import ParentMem
#FVP?
from m5.objects.RealView import FVPBasePwrCtrl,GenericMHU

from m5.objects.TestPio import *
import pdb

class fakePioDevice(TestPioDevice):
    class Packet:
        def __init__(self,addr,data,size,write):
            self.daddr=addr
            self.data=data
            self.size=size
            self.write=write
        def isRead(self):
            return not self.write
        def isWrite(self):
            return self.write
        def RorW(self):
            return 'W'if self.write else 'R'
        def to_int(self):
            """return int"""
            out=0
            for j in range(self.size):
                out+=self.data[j]*1<<(j*8)
            return out
        def to_list(self):
            return [self.data[i] for i in range(self.size)]
        def set_int(self,i):
            """set data to int"""
            m_i=i&((1<<(self.size*8))-1)
            by=m_i.to_bytes(self.size,"little")
            for j in range(self.size):
                self.data[j]=by[j]
        def __str__(self):
            return f" {'W'if self.write else 'R'}@:{hex(self.daddr)}, d:{[hex(d) for d in self.to_list()]}, s:{hex(self.size)}"
    @staticmethod
    def _defaut_function(dev,p:Packet):
        print(str(dev),str(p))
    def __init__(self,function=_defaut_function.__func__, **kwargs):
        self._function=function
        super(fakePioDevice,self).__init__(**kwargs)
        


    def handlePacket(self,p):
        p2=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        #while True:
        #    try:
        #        code.interact(local=locals())
        #    except SystemExit:
        #        break
        #    except:
        #        print(traceback.format_exc())
        #pdb.run("self._function(self,p2)",globals=globals(),locals=locals())
        self._function(self,p2)
        
        

        
class Rk_RealView(RealView):
    _mem_regions = [AddrRange(0, size="256MiB")]
    _num_pci_dev = 0

    def _on_chip_devices(self):
        return []


    def _on_chip_memory(self):
        return []


    _off_chip_ranges = []

    def _attach_memory(self, mem, bus, mem_ports=None):
        if hasattr(mem, "port"):
            if mem_ports is None:
                mem.port = bus.mem_side_ports
            else:
                mem_ports.append(mem.port)

    def _attach_device(self, device, bus, dma_ports=None):
        if hasattr(device, "pio"):
            device.pio = bus.mem_side_ports
        if hasattr(device, "dma"):
            if dma_ports is None:
                device.dma = bus.cpu_side_ports
            else:
                dma_ports.append(device.dma)
        if hasattr(device, "ma"):
            if dma_ports is None:
                device.ma = bus.cpu_side_ports
            else:
                dma_ports.append(device.ma)

    def _attach_io(self, devices, *args, **kwargs):
        for d in devices:
            self._attach_device(d, *args, **kwargs)

    def _attach_mem(self, memories, *args, **kwargs):
        for mem in memories:
            self._attach_memory(mem, *args, **kwargs)

    def _attach_clk(self, devices, clkdomain):
        for d in devices:
            if hasattr(d, "clk_domain"):
                d.clk_domain = clkdomain

    def attachPciDevices(self):
        pass

    def enableMSIX(self):
        pass

    def onChipIOClkDomain(self, clkdomain):
        self._attach_clk(self._on_chip_devices(), clkdomain)

    def attachOnChipIO(self, bus, bridge=None, dma_ports=None, mem_ports=None):
        self._attach_mem(self._on_chip_memory(), bus, mem_ports)
        self._attach_io(self._on_chip_devices(), bus, dma_ports)
        if bridge:
            bridge.ranges = self._off_chip_ranges

    def setupBootLoader(self, cur_sys, boot_loader, dtb_addr, load_offset):
        cur_sys.workload.boot_loader = boot_loader
        cur_sys.workload.load_addr_offset = load_offset
        cur_sys.workload.dtb_addr = load_offset + dtb_addr
        # Use 0x200000 as this is the maximum size allowed for a DTB
        cur_sys.workload.initrd_addr = cur_sys.workload.dtb_addr + 0x200000
        cur_sys.workload.cpu_release_addr = cur_sys.workload.dtb_addr - 8

    def generateDeviceTree(self, state):
        node = FdtNode("/")  # Things in this module need to end up in the root
        node.append(
            FdtPropertyWords("interrupt-parent", state.phandle(self.gic))
        )

        for subnode in self.recurseDeviceTree(state):
            node.append(subnode)

        yield node

    def annotateCpuDeviceNode(self, cpu, state):
        system = self.system.unproxy(self)
        if system._have_psci:
            cpu.append(FdtPropertyStrings("enable-method", "psci"))
        else:
            cpu.append(FdtPropertyStrings("enable-method", "spin-table"))
            # The kernel writes the entry addres of secondary CPUs to this
            # address before waking up secondary CPUs.
            # The gem5 bootloader then makes secondary CPUs jump to it.
            cpu.append(
                FdtPropertyWords(
                    "cpu-release-addr",
                    state.addrCells(system.workload.cpu_release_addr),
                )
            )

