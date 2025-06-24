import traceback
import code
import pdb
 
from m5.objects.RealView import RealView
from m5.params import *
        
class RkPlatform(RealView):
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

    def _attach_device(self, device, bus, dmabus,dma_ports=None):
        if hasattr(device, "connect"):
                device.connect(bus) 
        pio,dma=self._get_device_ports(device)
        if pio is not None:
            print("connect:",pio,"->",bus)
            bus.mem_side_ports=pio
        if dma is not None:
            if dma_ports is None:
               dmabus.cpu_side_ports=dma
            else:
                dma_ports.append(dma)
    
    def _get_list_addr_range(self,devices_mem):
        A=[]
        for d in devices_mem:
            if hasattr(d, "pio"):
                if hasattr(d,"getAddrRanges"):
                    A+=d.getAddrRanges()
                else:
                    A.append(AddrRange(d.pio_addr,size=d.pio_size))
                
            if hasattr(d,"port"):#memory
               A.append(d.range)
        return A
    def _get_device_ports(self,device):
        pio,dma=None,None
        if hasattr(device, "pio"):
            pio=device.pio
        if hasattr(device, "dma"):
                dma=device.dma
        if hasattr(device, "ma"):
                dma=device.ma
        return pio,dma
    def silence_devices(self,output=["file","gem5","gdb"]):
        self._slienced_output=output
    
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


