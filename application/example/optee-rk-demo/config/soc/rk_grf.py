from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.TestPio import *
from m5.objects.TestAmba import *#TestAmbaPioDevice,TestAmbaDevice,TestAmbaIntDevice
from rk_realview import fakePioDevice
class RK_GRF(TestAmbaPioDevice):
    
    _REG_NAMES={
       0x02000:"GRF_USB3_PERF_CON0", # usb3 performancemonitor control register, defaut: 0x00000000
        0x02004:"GRF_USB3_PERF_CON1", # usb3 performancemonitor control register, defaut: 0x00000000
        0x02008:"GRF_USB3_PERF_CON2", # usb3 performancemonitor control register, defaut: 0x00000000
        0x0200c:"GRF_USB3_PERF_RD_MAX_LATENCY_NUM", # usb3 performancemonitor status register, defaut: 0x00000000
        0x02010:"GRF_USB3_PERF_RD_LATENCY_SAMP_NUM", # usb3 performancemonitor status register, defaut: 0x00000000
        0x02014:"GRF_USB3_PERF_RD_LATENCY_ACC_NUM", # usb3 performancemonitor status register, defaut: 0x00000000
        0x02018:"GRF_USB3_PERF_RD_AXI_TOTAL_BYTE", # usb3 performancemonitor status register, defaut: 0x00000000
        0x0201c:"GRF_USB3_PERF_WR_AXI_TOTAL_BYTE", # usb3 performancemonitor status register, defaut: 0x00000000
        0x02020:"GRF_USB3_PERF_WORKING_CNT", # usb3 performancemonitor status register, defaut: 0x00000000
        0x02430:"GRF_USB3OTG0_CON0", # USB3 OTG0 GRFRegister0, defaut: 0x00002000
        0x02434:"GRF_USB3OTG0_CON1", # USB3 OTG0 GRFRegister1, defaut: 0x00001100
        0x02440:"GRF_USB3OTG1_CON0", # USB3 OTG1 GRFRegister0, defaut: 0x00002000
        0x02444:"GRF_USB3OTG1_CON1", # USB3 OTG1 GRFRegister1, defaut: 0x00001100
        0x02450:"GRF_USB3OTG0_STATUS_LAT0", # USB3 OTG0 statusregister, defaut: 0x00000000
        0x02454:"GRF_USB3OTG0_STATUS_LAT1", # USB3 OTG1 statusregister, defaut: 0x00000000
        0x02458:"GRF_USB3OTG0_STATUS_CB", # USB3 OTG0 statusregister, defaut: 0x00000000
        0x02460:"GRF_USB3OTG1_STATUS_LAT0", # USB3 OTG1 statusregister, defaut: 0x00000000
        0x02464:"GRF_USB3OTG1_STATUS_LAT1", # USB3 OTG1 statusregister, defaut: 0x00000000
        0x02468:"GRF_USB3OTG1_STATUS_CB", # USB3 OTG1 statusregister, defaut: 0x00000000
        0x04000:"GRF_PCIE_PERF_CON0", # pcie performance monitorcontrol register, defaut: 0x00000000
        0x04004:"GRF_PCIE_PERF_CON1", # pcie performance monitorcontrol register, defaut: 0x00000000
        0x04008:"GRF_PCIE_PERF_CON2", # pcie performance monitorcontrol register, defaut: 0x00000000
        0x0400c:"GRF_PCIE_PERF_RD_MAX_LATENCY_NUM", # pcieperformance monitorstatus register, defaut: 0x00000000
        0x04010:"GRF_PCIE_PERF_RD_LATENCY_SAMP_NUM", # pcie performance monitorstatus register, defaut: 0x00000000
        0x04014:"GRF_PCIE_PERF_RD_LATENCY_ACC_NUM", # pcie performance monitorstatus register, defaut: 0x00000000
        0x04018:"GRF_PCIE_PERF_RD_AXI_TOTAL_BYTE", # pcie performance monitorstatus register, defaut: 0x00000000
        0x0401c:"GRF_PCIE_PERF_WR_AXI_TOTAL_BYTE", # pcie performance monitorstatus register, defaut: 0x00000000
        0x04020:"GRF_PCIE_PERF_WORKING_CNT", # pcie performance monitorstatus register, defaut: 0x00000000
        0x04100:"GRF_USB20_HOST0_CON0", # USB20 Host0 GRFregister0, defaut: 0x000023e0
        0x04104:"GRF_USB20_HOST0_CON1", # USB20 Host0 GRFregister1, defaut: 0x00000820
        0x04110:"GRF_USB20_HOST1_CON0", # USB20 Host1 GRFregister0, defaut: 0x000023e0
        0x04114:"GRF_USB20_HOST1_CON1", # USB20 Host1 GRFregister1, defaut: 0x00000820
        0x04120:"GRF_HSIC_CON0", # HSIC controller GRFregister 0, defaut: 0x000002f0
        0x04124:"GRF_HSIC_CON1", # HSIC controller GRFregister1, defaut: 0x00000820
        0x04140:"GRF_GRF_USBHOST 0_STATUS", # usb host0 controllerstatus register, defaut: 0x00000000
        0x04144:"GRF_GRF_USBHOST 1_STATUS", # usb host1 controllerstatus register, defaut: 0x00000000
        0x04148:"GRF_GRF_HSIC_STATUS", # hsic controller statusregister, defaut: 0x00000000
        0x04470:"GRF_HSICPHY_CON0", # HSICPHY GRF controlregister, defaut: 0x0000004f
        0x04480:"GRF_usbphy0_ctrl0", # usbphy0_ctrl0, defaut: 0x0000850f
        0x04484:"GRF_usbphy0_ctrl1", # usbphy0_ctrl1, defaut: 0x0000e007
        0x04488:"GRF_usbphy0_ctrl2", # usbphy0_ctrl2, defaut: 0x000082e7
        0x0448c:"GRF_usbphy0_ctrl3", # usbphy0_ctrl3, defaut: 0x000002a2
        0x04490:"GRF_usbphy0_ctrl4", # usbphy0_ctrl4, defaut: 0x00005554
        0x04494:"GRF_usbphy0_ctrl5", # usbphy0_ctrl5, defaut: 0x00004555
        0x04498:"GRF_usbphy0_ctrl6", # usbphy0_ctrl6, defaut: 0x00000005
        0x0449c:"GRF_usbphy0_ctrl7", # usbphy0_ctrl7, defaut: 0x000068c8
        0x044a0:"GRF_usbphy0_ctrl8", # usbphy0_ctrl8, defaut: 0x00000000
        0x044a4:"GRF_usbphy0_ctrl9", # usbphy0_ctrl9, defaut: 0x00000000
        0x044a8:"GRF_usbphy0_ctrl10", # usbphy0_ctrl10, defaut: 0x00000000
        0x044ac:"GRF_usbphy0_ctrl11", # usbphy0_ctrl11, defaut: 0x00000000
        0x044b0:"GRF_usbphy0_ctrl12", # usbphy0_ctrl12, defaut: 0x000000a1
        0x044b4:"GRF_usbphy0_ctrl13", # usbphy0_ctrl13, defaut: 0x0000850f
        0x044b8:"GRF_usbphy0_ctrl14", # usbphy0_ctrl14, defaut: 0x0000e007
        0x044bc:"GRF_usbphy0_ctrl15", # usbphy0_ctrl15, defaut: 0x000002e7
        0x044c0:"GRF_usbphy0_ctrl16", # usbphy0_ctrl16, defaut: 0x00000200
        0x044c4:"GRF_usbphy0_ctrl17", # usbphy0_ctrl17, defaut: 0x00005554
        0x044c8:"GRF_usbphy0_ctrl18", # usbphy0_ctrl18, defaut: 0x00004555
        0x044cc:"GRF_usbphy0_ctrl19", # usbphy0_ctrl19, defaut: 0x00000005
        0x044d0:"GRF_usbphy0_ctrl20", # usbphy0_ctrl20, defaut: 0x000068c8
        0x044d4:"GRF_usbphy0_ctrl21", # usbphy0_ctrl21, defaut: 0x00000000
        0x044d8:"GRF_usbphy0_ctrl22", # usbphy0_ctrl22, defaut: 0x00000000
        0x044dc:"GRF_usbphy0_ctrl23", # usbphy0_ctrl23, defaut: 0x00000000
        0x044e0:"GRF_usbphy0_ctrl24", # usbphy0_ctrl24, defaut: 0x00000000
        0x044e4:"GRF_usbphy0_ctrl25", # usbphy0_ctrl25, defaut: 0x00000021
        0x04500:"GRF_usbphy1_ctrl0", # usbphy1_ctrl0, defaut: 0x0000850f
        0x04504:"GRF_usbphy1_ctrl1", # usbphy1_ctrl1, defaut: 0x0000e007
        0x04508:"GRF_usbphy1_ctrl2", # usbphy1_ctrl2, defaut: 0x000082e7
        0x0450c:"GRF_usbphy1_ctrl3", # usbphy1_ctrl3, defaut: 0x000002a2
        0x04510:"GRF_usbphy1_ctrl4", # usbphy1_ctrl4, defaut: 0x00005554
        0x04514:"GRF_usbphy1_ctrl5", # usbphy1_ctrl5, defaut: 0x00004555
        0x04518:"GRF_usbphy1_ctrl6", # usbphy1_ctrl6, defaut: 0x00000005
        0x0451c:"GRF_usbphy1_ctrl7", # usbphy1_ctrl7, defaut: 0x000068c8
        0x04520:"GRF_usbphy1_ctrl8", # usbphy1_ctrl8, defaut: 0x00000000
        0x04524:"GRF_usbphy1_ctrl9", # usbphy1_ctrl9, defaut: 0x00000000
        0x04528:"GRF_usbphy1_ctrl10", # usbphy1_ctrl10, defaut: 0x00000000
        0x0452c:"GRF_usbphy1_ctrl11", # usbphy1_ctrl11, defaut: 0x00000000
        0x04530:"GRF_usbphy1_ctrl12", # usbphy1_ctrl12, defaut: 0x000000a1
        0x04534:"GRF_usbphy1_ctrl13", # usbphy1_ctrl13, defaut: 0x0000850f
        0x04538:"GRF_usbphy1_ctrl14", # usbphy1_ctrl14, defaut: 0x0000e007
        0x0453c:"GRF_usbphy1_ctrl15", # usbphy1_ctrl15, defaut: 0x000002e7
        0x04540:"GRF_usbphy1_ctrl16", # usbphy1_ctrl16, defaut: 0x00000200
        0x04544:"GRF_usbphy1_ctrl17", # usbphy1_ctrl17, defaut: 0x00005554
        0x04548:"GRF_usbphy1_ctrl18", # usbphy1_ctrl18, defaut: 0x00004555
        0x0454c:"GRF_usbphy1_ctrl19", # usbphy1_ctrl19, defaut: 0x00000005
        0x04550:"GRF_usbphy1_ctrl20", # usbphy1_ctrl20, defaut: 0x000068c8
        0x04554:"GRF_usbphy1_ctrl21", # usbphy1_ctrl21, defaut: 0x00000000
        0x04558:"GRF_usbphy1_ctrl22", # usbphy1_ctrl22, defaut: 0x00000000
        0x0455c:"GRF_usbphy1_ctrl23", # usbphy1_ctrl23, defaut: 0x00000000
        0x04560:"GRF_usbphy1_ctrl24", # usbphy1_ctrl24, defaut: 0x00000000
        0x04564:"GRF_usbphy1_ctrl25", # usbphy1_ctrl25, defaut: 0x00000021
        0x06000:"GRF_HDCP22_PERF_CON0", # hdcp performancemonitor control register, defaut: 0x00000000
        0x06004:"GRF_HDCP22_PERF_CON1", # hdcp performancemonitor control register, defaut: 0x00000000
        0x06008:"GRF_HDCP22_PERF_CON2", # hdcp performancemonitor control register, defaut: 0x00000000
        0x0600c:"GRF_HDCP22_PERF_RD_MAX_LATENCY_NUM", # hdcp performancemonitor status register, defaut: 0x00000000
        0x06010:"GRF_HDCP22_PERF_RD_LATENCY_SAMP_NUM", # hdcp performancemonitor status register, defaut: 0x00000000
        0x06014:"GRF_HDCP22_PERF_RD_LATENCY_ACC_NUM", # hdcp performancemonitor status register, defaut: 0x00000000
        0x06018:"GRF_HDCP22_PERF_RD_AXI_TOTAL_BYTE", # hdcp performancemonitor status register, defaut: 0x00000000
        0x0601c:"GRF_HDCP22_PERF_WR_AXI_TOTAL_BYTE", # hdcp performancemonitor status register, defaut: 0x00000000
        0x06020:"GRF_HDCP22_PERF_WORKING_CNT", # hdcp performancemonitor status register, defaut: 0x00000000
        0x06224:"GRF_SOC_CON9", # SoC control register 9, defaut: 0x00000000
        0x06250:"GRF_SOC_CON20", # SoC control register 20, defaut: 0x00000249
        0x06254:"GRF_SOC_CON21", # SoC control register 21, defaut: 0x000002cb
        0x06258:"GRF_SOC_CON22", # SoC control register 22, defaut: 0x000010cb
        0x0625c:"GRF_SOC_CON23", # SoC control register 23, defaut: 0x00000021
        0x06260:"GRF_SOC_CON24", # SoC control register 24, defaut: 0x000039f0
        0x06264:"GRF_SOC_CON25", # SoC control register 25, defaut: 0x0000d45b
        0x06268:"GRF_SOC_CON26", # SoC control register 26, defaut: 0x00000110
        0x08000:"GRF_GPU_PERF_CON0", # gpu performance monitorcontrol register, defaut: 0x00000000
        0x08004:"GRF_GPU_PERF_CON1", # gpu performance monitorcontrol register, defaut: 0x00000000
        0x08008:"GRF_GPU_PERF_CON2", # gpu performance monitorcontrol register, defaut: 0x00000000
        0x0800c:"GRF_GPU_PERF_RD_MAX_LATENCY_NUM", # gpu performance monitorstatus register, defaut: 0x00000000
        0x08010:"GRF_GPU_PERF_RD_LATENCY_SAMP_NUM", # gpu performance monitorstatus register, defaut: 0x00000000
        0x08014:"GRF_GPU_PERF_RD_LATENCY_ACC_NUM", # gpu performance monitorstatus register, defaut: 0x00000000
        0x08018:"GRF_GPU_PERF_RD_AXI_TOTAL_BYTE", # gpu performance monitorstatus register, defaut: 0x00000000
        0x0801c:"GRF_GPU_PERF_WR_AXI_TOTAL_BYTE", # gpu performance monitorstatus register, defaut: 0x00000000
        0x08020:"GRF_GPU_PERF_WORKING_CNT", # gpu performance monitorstatus register, defaut: 0x00000000
        0x0a000:"GRF_CPU_CON0", # cpu control register 0, defaut: 0x0000000b
        0x0a004:"GRF_CPU_CON1", # cpu control register 1, defaut: 0x0000f000
        0x0a008:"GRF_CPU_CON2", # cpu control register 2, defaut: 0x0000000b
        0x0a00c:"GRF_CPU_CON3", # cpu control register 3, defaut: 0x00003110
        0x0a080:"GRF_CPU_STATUS0", # cpu status register 0, defaut: 0x00000000
        0x0a084:"GRF_CPU_STATUS1", # cpu status register 1, defaut: 0x00000000
        0x0a088:"GRF_CPU_STATUS2", # cpu status register 2, defaut: 0x00000000
        0x0a08c:"GRF_CPU_STATUS3", # cpu status register 3, defaut: 0x00000000
        0x0a090:"GRF_CPU_STATUS4", # cpu status register 4, defaut: 0x00000000
        0x0a094:"GRF_CPU_STATUS5", # cpu status register 5, defaut: 0x00000000
        0x0a100:"GRF_A53_PERF_CON 0", # a53 performance monitorcontrol register, defaut: 0x00000000
        0x0a104:"GRF_A53_PERF_CON 1", # a53 performance monitorcontrol register, defaut: 0x00000000
        0x0a108:"GRF_A53_PERF_CON 2", # a53 performance monitorcontrol register, defaut: 0x00000000
        0x0a10c:"GRF_A53_PERF_CON 3", # a53 performance monitorcontrol register, defaut: 0x00000000
        0x0a110:"GRF_A53_PERF_RD_MON_ST", # performance monitorread start address, defaut: 0x00000000
        0x0a114:"GRF_A53_PERF_RD_MON_END", # performance monitor endaddress, defaut: 0x00000000
        0x0a118:"GRF_A53_PERF_WR_MON_ST", # performance writemonitor start address, defaut: 0x00000000
        0x0a11c:"GRF_A53_PERF_WR_MON_END", # performance monitorwrite end address, defaut: 0x00000000
        0x0a120:"GRF_A53_PERF_RD_MAX_LATENCY_NUM", # a53 performance monitorstatus register, defaut: 0x00000000
        0x0a124:"GRF_A53_PERF_RD_LATENCY_SAMP_NUM", # a53 performance monitorstatus register, defaut: 0x00000000
        0x0a128:"GRF_A53_PERF_RD_LATENCY_ACC_NUM", # a53 performance monitorstatus register, defaut: 0x00000000
        0x0a12c:"GRF_A53_PERF_RD_AXI_TOTAL_BYTE", # a53 performance monitorstatus register, defaut: 0x00000000
        0x0a130:"GRF_A53_PERF_WR_AXI_TOTAL_BYTE", # a53 performance monitorstatus register, defaut: 0x00000000
        0x0a134:"GRF_A53_PERF_WORKING_CNT", # a53 performance monitorstatus register, defaut: 0x00000000
        0x0a138:"GRF_A53_PERF_INT_STATUS", # a53 performance monitorstatus register, defaut: 0x00000000
        0x0a200:"GRF_A72_PERF_CON 0", # a72 performance monitorcontrol register, defaut: 0x00000000
        0x0a204:"GRF_A72_PERF_CON 1", # a72 performance monitorcontrol register, defaut: 0x00000000
        0x0a208:"GRF_A72_PERF_CON 2", # a72 performance monitorcontrol register, defaut: 0x00000000
        0x0a20c:"GRF_A72_PERF_CON 3", # a72 performance monitorcontrol register, defaut: 0x00000000
        0x0a210:"GRF_A72_PERF_RD_MON_ST", # performance monitorread start address, defaut: 0x00000000
        0x0a214:"GRF_A72_PERF_RD_MON_END", # performance monitor endaddress, defaut: 0x00000000
        0x0a218:"GRF_A72_PERF_WR_MON_ST", # performance writemonitor start address, defaut: 0x00000000
        0x0a21c:"GRF_A72_PERF_WR_MON_END", # performance monitorwrite end address, defaut: 0x00000000
        0x0a220:"GRF_A72_PERF_RD_MAX_LATENCY_NUM", # a72 performance monitorstatus register, defaut: 0x00000000
        0x0a224:"GRF_A72_PERF_RD_LATENCY_SAMP_NUM", # a72 performance monitorstatus register, defaut: 0x00000000
        0x0a228:"GRF_A72_PERF_RD_LATENCY_ACC_NUM", # a72 performance monitorstatus register, defaut: 0x00000000
        0x0a22c:"GRF_A72_PERF_RD_AXI_TOTAL_BYTE", # a72 performance monitorstatus register, defaut: 0x00000000
        0x0a230:"GRF_A72_PERF_WR_AXI_TOTAL_BYTE", # a72 performance monitorstatus register, defaut: 0x00000000
        0x0a234:"GRF_A72_PERF_WORKING_CNT", # a72 performance monitorstatus register, defaut: 0x00000000
        0x0a238:"GRF_A72_PERF_INT_STATUS", # a72 performance monitorstatus register, defaut: 0x00000000
        0x0c000:"GRF_GMAC_PERF_CON0", # gmac performancemonitor control register, defaut: 0x00000000
        0x0c004:"GRF_GMAC_PERF_CON1", # gmac performancemonitor control register, defaut: 0x00000000
        0x0c008:"GRF_GMAC_PERF_CON2", # gmac performancemonitor control register, defaut: 0x00000000
        0x0c00c:"GRF_GMAC_PERF_RD_MAX_LATENCY_NUM", # gmac performancemonitor status register, defaut: 0x00000000
        0x0c010:"GRF_GMAC_PERF_RD_LATENCY_SAMP_NUM", # gmac performancemonitor status register, defaut: 0x00000000
        0x0c014:"GRF_GMAC_PERF_RD_LATENCY_ACC_NUM", # gmac performancemonitor status register, defaut: 0x00000000
        0x0c018:"GRF_GMAC_PERF_RD_AXI_TOTAL_BYTE", # gmac performancemonitor status register, defaut: 0x00000000
        0x0c01c:"GRF_GMAC_PERF_WR_AXI_TOTAL_BYTE", # gmac performancemonitor status register, defaut: 0x00000000
        0x0c020:"GRF_GMAC_PERF_WORKING_CNT", # gmac performancemonitor status register, defaut: 0x00000000
        0x0c214:"GRF_SOC_CON5", # SoC control register 5, defaut: 0x00000008
        0x0c218:"GRF_SOC_CON6", # SoC control register 6, defaut: 0x00000000
        0x0e000:"GRF_GPIO2A_IOMUX", # GPIO2A iomux control, defaut: 0x00000000
        0x0e004:"GRF_GPIO2B_IOMUX", # GPIO2B iomux control, defaut: 0x00000000
        0x0e008:"GRF_GPIO2C_IOMUX", # GPIO2C iomux control, defaut: 0x00000000
        0x0e00c:"GRF_GPIO2D_IOMUX", # GPIO2D iomux control, defaut: 0x00000000
        0x0e010:"GRF_GPIO3A_IOMUX", # GPIO3A iomux control, defaut: 0x00000000
        0x0e014:"GRF_GPIO3B_IOMUX", # GPIO3B iomux control, defaut: 0x00000000
        0x0e018:"GRF_GPIO3C_IOMUX", # GPIO3C iomux control, defaut: 0x00000000
        0x0e01c:"GRF_GPIO3D_IOMUX", # GPIO3D iomux control, defaut: 0x00000000
        0x0e020:"GRF_GPIO4A_IOMUX", # GPIO4A iomux control, defaut: 0x00000000
        0x0e024:"GRF_GPIO4B_IOMUX", # GPIO4B iomux control, defaut: 0x00000000
        0x0e028:"GRF_GPIO4C_IOMUX", # GPIO4C iomux control, defaut: 0x00000000
        0x0e02c:"GRF_GPIO4D_IOMUX", # GPIO4D iomux control, defaut: 0x00000000
        0x0e040:"GRF_GPIO2A_P", # GPIO2A PU/PD control, defaut: 0x00006aa5
        0x0e044:"GRF_GPIO2B_P", # GPIO2B PU/PD control, defaut: 0x00000155
        0x0e048:"GRF_GPIO2C_P", # GPIO2C PU/PD control, defaut: 0x0000ffff
        0x0e04c:"GRF_GPIO2D_P", # GPIO2D PU/PD control, defaut: 0x0000007f
        0x0e050:"GRF_GPIO3A_P", # GPIO3A PU/PD control, defaut: 0x00005a5a
        0x0e054:"GRF_GPIO3B_P", # GPIO3B PU/PD control, defaut: 0x00005559
        0x0e058:"GRF_GPIO3C_P", # GPIO3C PU/PD control, defaut: 0x00000005
        0x0e05c:"GRF_GPIO3D_P", # GPIO3D PU/PD control, defaut: 0x0000aaaa
        0x0e060:"GRF_GPIO4A_P", # GPIO4A PU/PD control, defaut: 0x0000aa96
        0x0e064:"GRF_GPIO4B_P", # GPIO4B PU/PD control, defaut: 0x00000655
        0x0e068:"GRF_GPIO4C_P", # GPIO4C PU/PD control, defaut: 0x00006965
        0x0e06c:"GRF_GPIO4D_P", # GPIO4D PU/PD control, defaut: 0x00002aa9
        0x0e080:"GRF_GPIO2A_SR", # GPIO2A slew rate control, defaut: 0x00000000
        0x0e084:"GRF_GPIO2B_SR", # GPIO2B slew ratecontrol, defaut: 0x00000000
        0x0e088:"GRF_GPIO2C_SR", # GPIO2C slew ratecontrol, defaut: 0x00000000
        0x0e08c:"GRF_GPIO2D_SR", # GPIO2D slew ratecontrol, defaut: 0x00000000
        0x0e09c:"GRF_GPIO3D_SR", # GPIO3D slew rate control, defaut: 0x00000000
        0x0e0a0:"GRF_GPIO4A_SR", # GPIO4A slew ratecontrol, defaut: 0x00000000
        0x0e0a4:"GRF_GPIO4B_SR", # GPIO4B slew ratecontrol, defaut: 0x0000003f
        0x0e0a8:"GRF_GPIO4C_SR", # GPIO4C slew ratecontrol, defaut: 0x00000000
        0x0e0ac:"GRF_GPIO4D_SR", # GPIO4D slew ratecontrol, defaut: 0x00000000
        0x0e0c0:"GRF_GPIO2A_SMT", # GPIO2A smitter controlregister, defaut: 0x00000000
        0x0e0c4:"GRF_GPIO2B_SMT", # GPIO2B smitter controlregister, defaut: 0x00000000
        0x0e0c8:"GRF_GPIO2C_SMT", # GPIO2C smitter controlregister, defaut: 0x00000000
        0x0e0cc:"GRF_GPIO2D_SMT", # GPIO2D smitter controlregister, defaut: 0x00000000
        0x0e0d0:"GRF_GPIO3A_SMT", # GPIO3A smitter controlregister, defaut: 0x000000f0
        0x0e0d4:"GRF_GPIO3B_SMT", # GPIO3B smitter controlregister, defaut: 0x00000000
        0x0e0d8:"GRF_GPIO3C_SMT", # GPIO3C smitter controlregister, defaut: 0x00000000
        0x0e0dc:"GRF_GPIO3D_SMT", # GPIO3D smitter controlregister, defaut: 0x00000000
        0x0e0e0:"GRF_GPIO4A_SMT", # GPIO4A smitter controlregister, defaut: 0x00000000
        0x0e0e4:"GRF_GPIO4B_SMT", # GPIO4B smitter controlregister, defaut: 0x0000003f
        0x0e0e8:"GRF_GPIO4C_SMT", # GPIO4C smitter controlregister, defaut: 0x00000000
        0x0e0ec:"GRF_GPIO4D_SMT", # GPIO4D smitter controlregister, defaut: 0x00000000
        0x0e100:"GRF_GPIO2A_E", # GPIO2A drive strengthcontrol, defaut: 0x00000000
        0x0e104:"GRF_GPIO2B_E", # GPIO2B drive strengthcontrol, defaut: 0x00000000
        0x0e108:"GRF_GPIO2C_E", # GPIO2C drive strengthcontrol, defaut: 0x00000000
        0x0e10c:"GRF_GPIO2D_E", # GPIO2D drive strengthcontrol, defaut: 0x00000000
        0x0e110:"GRF_GPIO3A_E01", # GPIO3A drive strengthcontrol, defaut: 0x00000000
        0x0e114:"GRF_GPIO3A_E2", # GPIO3B drive strengthcontrol, defaut: 0x00000000
        0x0e118:"GRF_GPIO3B_E01", # GPIO3B drive strengthcontrol, defaut: 0x00000000
        0x0e11c:"GRF_GPIO3B_E2", # GPIO3B drive strengthcontrol, defaut: 0x00000000
        0x0e120:"GRF_GPIO3C_E01", # GPIO3C drive strengthcontrol, defaut: 0x00000000
        0x0e124:"GRF_GPIO3C_E2", # GPIO3C drive strengthcontrol, defaut: 0x00000000
        0x0e128:"GRF_GPIO3D_E", # GPIO3D drive strengthcontrol, defaut: 0x00000000
        0x0e12c:"GRF_GPIO4A_E", # GPIO4A drive strengthcontrol, defaut: 0x00000000
        0x0e130:"GRF_GPIO4B_E01", # GPIO4B drive strengthcontrol, defaut: 0x00009249
        0x0e134:"GRF_GPIO4B_E2", # GPIO4B drive strengthcontrol, defaut: 0x00000000
        0x0e138:"GRF_GPIO4C_E", # GPIO4C drive strengthcontrol, defaut: 0x00000000
        0x0e13c:"GRF_GPIO4D_E", # GPIO4D drive strengthcontrol, defaut: 0x00000000
        0x0e188:"GRF_GPIO2C_HE", # GPIO2C HE control, defaut: 0x00000000
        0x0e18c:"GRF_GPIO2D_HE", # GPIO2D HE control, defaut: 0x00000000
        0x0e200:"GRF_SOC_CON0", # SoC control register 0, defaut: 0x00000000
        0x0e204:"GRF_SOC_CON1", # SoC control register 2, defaut: 0x00000000
        0x0e208:"GRF_SOC_CON2", # SoC control register 1, defaut: 0x00000000
        0x0e20c:"GRF_SOC_CON3", # SoC control register 3, defaut: 0x00000000
        0x0e210:"GRF_SOC_CON4", # SoC control register 4, defaut: 0x0000010f
        0x0e214:"GRF_SOC_CON_5_PCIE", # SoC control register 5, defaut: 0x00000002
        0x0e21c:"GRF_SOC_CON7", # SoC control register 7, defaut: 0x00001000
        0x0e220:"GRF_SOC_CON8", # SoC control register 8, defaut: 0x00000000
        0x0e224:"GRF_SOC_CON_9_PCIE", # SoC control register 9 forPCIE, defaut: 0x00000000
        0x0e2a0:"GRF_SOC_STATUS0", # SOC status register 0, defaut: 0x00000003
        0x0e2a4:"GRF_SOC_STATUS1", # SOC status register 1, defaut: 0x00000000
        0x0e2a8:"GRF_SOC_STATUS2", # SOC status register 2, defaut: 0x00000000
        0x0e2ac:"GRF_SOC_STATUS3", # SOC status register 3, defaut: 0x00000000
        0x0e2b0:"GRF_SOC_STATUS4", # SOC status register 4, defaut: 0x00000000
        0x0e2b4:"GRF_SOC_STATUS5", # SOC status register 5, defaut: 0x00000000
        0x0e380:"GRF_DDRC0_CON0", # ddrc0 control register 0, defaut: 0x00001f81
        0x0e384:"GRF_DDRC0_CON1", # ddrc0 control register 1, defaut: 0x00000000
        0x0e388:"GRF_DDRC1_CON0", # ddrc1 control register 0, defaut: 0x00001f81
        0x0e38c:"GRF_DDRC1_CON1", # ddrc1 control register 1, defaut: 0x00000000
        0x0e3c0:"GRF_SIG_DETECT_CON0", # Singal detect controlregister0, defaut: 0x00000000
        0x0e3c8:"GRF_SIG_DETECT_CON1", # Singal detect controlregister1, defaut: 0x00000000
        0x0e3d0:"GRF_SIG_DETECT_CLR", # Signal detect status clearregister, defaut: 0x00000000
        0x0e3e0:"GRF_SIG_DETECT_STATUS", # Signal detect statusregister, defaut: 0x00000000
        0x0e450:"GRF_USB20_PHY0_CON0", # USB20 PHY0 GRFRegister 0, defaut: 0x00000000
        0x0e454:"GRF_USB20_PHY0_CON1", # USB20 PHY0 GRFRegister 1, defaut: 0x00001452
        0x0e458:"GRF_USB20_PHY0_CON2", # USB20 PHY0 GRFRegister 2, defaut: 0x000003d2
        0x0e45c:"GRF_USB20_PHY0_CON3", # USB20 PHY0 GRFRegister 3, defaut: 0x00000001
        0x0e460:"GRF_USB20_PHY1_CON0", # USB20 PHY1 GRFRegister 0, defaut: 0x00000000
        0x0e464:"GRF_USB20_PHY1_CON1", # USB20 PHY1GRF Register 1, defaut: 0x00001452
        0x0e468:"GRF_USB20_PHY1_CON2", # USB20 PHY1 GRFRegister 2, defaut: 0x000003d2
        0x0e46c:"GRF_USB20_PHY1_CON3", # USB20 PHY1 GRFRegister 3, defaut: 0x00000001
        0x0e580:"GRF_USB3PHY0_CON0", # TypeC PHY/TCPDPHY/TCPC Controlregister0, defaut: 0x000099c8
        0x0e584:"GRF_USB3PHY0_CON1", # TypeC PHY/TCPDPHY/TCPC Controlregister1, defaut: 0x00001000
        0x0e588:"GRF_USB3PHY0_CON2", # TypeC PHY/TCPDPHY/TCPC Controlregister2, defaut: 0x00003cc8
        0x0e58c:"GRF_USB3PHY1_CON0", # TypeC PHY/TCPDPHY/TCPC Controlregister0, defaut: 0x000019c8
        0x0e590:"GRF_USB3PHY1_CON1", # TypeC PHY/TCPDPHY/TCPC Controlregister1, defaut: 0x00001000
        0x0e594:"GRF_USB3PHY1_CON2", # TypeC PHY/TCPDPHY/TCPC Controlregister2, defaut: 0x00003cc8
        0x0e5c0:"GRF_USB3PHY_STATUS0", # USB3PHY_STATUS0, defaut: 0x00000000
        0x0e5c4:"GRF_USB3PHY_STATUS1", # USB3PHY_STATUS1, defaut: 0x00000000
        0x0e600:"GRF_DLL_CON0", # pvtm control register, defaut: 0x00000000
        0x0e604:"GRF_DLL_CON1", # pvtm control register, defaut: 0x016e3600
        0x0e608:"GRF_DLL_CON2", # pvtm control register, defaut: 0x016e3600
        0x0e60c:"GRF_DLL_CON3", # pvtm control register, defaut: 0x016e3600
        0x0e610:"GRF_DLL_CON4", # pvtm control register, defaut: 0x016e3600
        0x0e614:"GRF_DLL_CON5", # pvtm control register, defaut: 0x00000000
        0x0e620:"GRF_DLL_STATUS0", # pvtm status register, defaut: 0x00000000
        0x0e624:"GRF_DLL_STATUS1", # pvtm status register, defaut: 0x00000000
        0x0e628:"GRF_DLL_STATUS2", # pvtm status register, defaut: 0x00000000
        0x0e62c:"GRF_DLL_STATUS3", # pvtm status register, defaut: 0x00000000
        0x0e630:"GRF_DLL_STATUS4", # pvtm status register, defaut: 0x00000000
        0x0e640:"GRF_IO_VSEL", #  , defaut: 0x00000000
        0x0e644:"GRF_SARADC_TESTBIT", # saradc test bit controlregister, defaut: 0x00000000
        0x0e648:"GRF_TSADC_TESTBIT_L", # saradc test bit controlregister, defaut: 0x00000000
        0x0e64c:"GRF_TSADC_TESTBIT_H", # tsadc test bit controlregister, defaut: 0x00000000
        0x0e800:"GRF_CHIP_ID_ADDR", # chip id register, defaut: 0x00000000
        0x0e880:"GRF_FAST_BOOT_ADDR", # faster boot addressregister, defaut: 0x00000000
        0x0f000:"GRF_EMMCCORE_CON0", # emmc core controlregister, defaut: 0x00000000
        0x0f004:"GRF_EMMCCORE_CON1", # emmc core controlregister, defaut: 0x00000000
        0x0f008:"GRF_EMMCCORE_CON2", # emmc core controlregister, defaut: 0x00000000
        0x0f00c:"GRF_EMMCCORE_CON3", # emmc core controlregister, defaut: 0x00000000
        0x0f010:"GRF_EMMCCORE_CON4", # emmc core controlregister, defaut: 0x00000000
        0x0f014:"GRF_EMMCCORE_CON5", # emmc core controlregister, defaut: 0x00000000
        0x0f018:"GRF_EMMCCORE_CON6", # emmc core controlregister, defaut: 0x00000000
        0x0f01c:"GRF_EMMCCORE_CON7", # emmc core controlregister, defaut: 0x00000000
        0x0f020:"GRF_EMMCCORE_CON8", # emmc core controlregister, defaut: 0x00000000
        0x0f024:"GRF_EMMCCORE_CON9", # emmc core controlregister, defaut: 0x00000000
        0x0f028:"GRF_EMMCCORE_CON10", # emmc core controlregister, defaut: 0x00000000
        0x0f02c:"GRF_EMMCCORE_CON11", # emmc core controlregister, defaut: 0x00000000
        0x0f040:"GRF_EMMCCORE_STATUS0", # emmc core statusregister, defaut: 0x00000000
        0x0f044:"GRF_EMMCCORE_STATUS1", # emmc core statusregister, defaut: 0x00000000
        0x0f048:"GRF_EMMCCORE_STATUS2", # emmc core statusregister, defaut: 0x00000000
        0x0f04c:"GRF_EMMCCORE_STATUS3", # emmc core statusregister, defaut: 0x00000000
        0x0f780:"GRF_EMMCPHY_CON 0", # emmc phy controlregister, defaut: 0x00000000
        0x0f784:"GRF_EMMCPHY_CON 1", # emmc phy controlregister, defaut: 0x00000000
        0x0f788:"GRF_EMMCPHY_CON 2", # emmc phy controlregister, defaut: 0x00000000
        0x0f78c:"GRF_EMMCPHY_CON 3", # emmc phy controlregister, defaut: 0x00000000
        0x0f790:"GRF_EMMCPHY_CON 4", # emmc phy controlregister, defaut: 0x00000000
        0x0f794:"GRF_EMMCPHY_CON 5", # emmc phy controlregister, defaut: 0x00000000
        0x0f798:"GRF_EMMCPHY_CON 6", # emmc phy controlregister, defaut: 0x00000000
        0x0f7a0:"GRF_EMMCPHY_STATUS", # emmc phy status register, defaut: 0x00000000
    }
    _REG_DEFAULT={
        "GRF_USB3_PERF_CON0": 0x00000000,
        "GRF_USB3_PERF_CON1": 0x00000000,
        "GRF_USB3_PERF_CON2": 0x00000000,
        "GRF_USB3_PERF_RD_MAX_LATENCY_NUM": 0x00000000,
        "GRF_USB3_PERF_RD_LATENCY_SAMP_NUM": 0x00000000,
        "GRF_USB3_PERF_RD_LATENCY_ACC_NUM": 0x00000000,
        "GRF_USB3_PERF_RD_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_USB3_PERF_WR_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_USB3_PERF_WORKING_CNT": 0x00000000,
        "GRF_USB3OTG0_CON0": 0x00002000,
        "GRF_USB3OTG0_CON1": 0x00001100,
        "GRF_USB3OTG1_CON0": 0x00002000,
        "GRF_USB3OTG1_CON1": 0x00001100,
        "GRF_USB3OTG0_STATUS_LAT0": 0x00000000,
        "GRF_USB3OTG0_STATUS_LAT1": 0x00000000,
        "GRF_USB3OTG0_STATUS_CB": 0x00000000,
        "GRF_USB3OTG1_STATUS_LAT0": 0x00000000,
        "GRF_USB3OTG1_STATUS_LAT1": 0x00000000,
        "GRF_USB3OTG1_STATUS_CB": 0x00000000,
        "GRF_PCIE_PERF_CON0": 0x00000000,
        "GRF_PCIE_PERF_CON1": 0x00000000,
        "GRF_PCIE_PERF_CON2": 0x00000000,
        "GRF_PCIE_PERF_RD_MAX_LATENCY_NUM": 0x00000000,
        "GRF_PCIE_PERF_RD_LATENCY_SAMP_NUM": 0x00000000,
        "GRF_PCIE_PERF_RD_LATENCY_ACC_NUM": 0x00000000,
        "GRF_PCIE_PERF_RD_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_PCIE_PERF_WR_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_PCIE_PERF_WORKING_CNT": 0x00000000,
        "GRF_USB20_HOST0_CON0": 0x000023e0,
        "GRF_USB20_HOST0_CON1": 0x00000820,
        "GRF_USB20_HOST1_CON0": 0x000023e0,
        "GRF_USB20_HOST1_CON1": 0x00000820,
        "GRF_HSIC_CON0": 0x000002f0,
        "GRF_HSIC_CON1": 0x00000820,
        "GRF_GRF_USBHOST 0_STATUS": 0x00000000,
        "GRF_GRF_USBHOST 1_STATUS": 0x00000000,
        "GRF_GRF_HSIC_STATUS": 0x00000000,
        "GRF_HSICPHY_CON0": 0x0000004f,
        "GRF_usbphy0_ctrl0": 0x0000850f,
        "GRF_usbphy0_ctrl1": 0x0000e007,
        "GRF_usbphy0_ctrl2": 0x000082e7,
        "GRF_usbphy0_ctrl3": 0x000002a2,
        "GRF_usbphy0_ctrl4": 0x00005554,
        "GRF_usbphy0_ctrl5": 0x00004555,
        "GRF_usbphy0_ctrl6": 0x00000005,
        "GRF_usbphy0_ctrl7": 0x000068c8,
        "GRF_usbphy0_ctrl8": 0x00000000,
        "GRF_usbphy0_ctrl9": 0x00000000,
        "GRF_usbphy0_ctrl10": 0x00000000,
        "GRF_usbphy0_ctrl11": 0x00000000,
        "GRF_usbphy0_ctrl12": 0x000000a1,
        "GRF_usbphy0_ctrl13": 0x0000850f,
        "GRF_usbphy0_ctrl14": 0x0000e007,
        "GRF_usbphy0_ctrl15": 0x000002e7,
        "GRF_usbphy0_ctrl16": 0x00000200,
        "GRF_usbphy0_ctrl17": 0x00005554,
        "GRF_usbphy0_ctrl18": 0x00004555,
        "GRF_usbphy0_ctrl19": 0x00000005,
        "GRF_usbphy0_ctrl20": 0x000068c8,
        "GRF_usbphy0_ctrl21": 0x00000000,
        "GRF_usbphy0_ctrl22": 0x00000000,
        "GRF_usbphy0_ctrl23": 0x00000000,
        "GRF_usbphy0_ctrl24": 0x00000000,
        "GRF_usbphy0_ctrl25": 0x00000021,
        "GRF_usbphy1_ctrl0": 0x0000850f,
        "GRF_usbphy1_ctrl1": 0x0000e007,
        "GRF_usbphy1_ctrl2": 0x000082e7,
        "GRF_usbphy1_ctrl3": 0x000002a2,
        "GRF_usbphy1_ctrl4": 0x00005554,
        "GRF_usbphy1_ctrl5": 0x00004555,
        "GRF_usbphy1_ctrl6": 0x00000005,
        "GRF_usbphy1_ctrl7": 0x000068c8,
        "GRF_usbphy1_ctrl8": 0x00000000,
        "GRF_usbphy1_ctrl9": 0x00000000,
        "GRF_usbphy1_ctrl10": 0x00000000,
        "GRF_usbphy1_ctrl11": 0x00000000,
        "GRF_usbphy1_ctrl12": 0x000000a1,
        "GRF_usbphy1_ctrl13": 0x0000850f,
        "GRF_usbphy1_ctrl14": 0x0000e007,
        "GRF_usbphy1_ctrl15": 0x000002e7,
        "GRF_usbphy1_ctrl16": 0x00000200,
        "GRF_usbphy1_ctrl17": 0x00005554,
        "GRF_usbphy1_ctrl18": 0x00004555,
        "GRF_usbphy1_ctrl19": 0x00000005,
        "GRF_usbphy1_ctrl20": 0x000068c8,
        "GRF_usbphy1_ctrl21": 0x00000000,
        "GRF_usbphy1_ctrl22": 0x00000000,
        "GRF_usbphy1_ctrl23": 0x00000000,
        "GRF_usbphy1_ctrl24": 0x00000000,
        "GRF_usbphy1_ctrl25": 0x00000021,
        "GRF_HDCP22_PERF_CON0": 0x00000000,
        "GRF_HDCP22_PERF_CON1": 0x00000000,
        "GRF_HDCP22_PERF_CON2": 0x00000000,
        "GRF_HDCP22_PERF_RD_MAX_LATENCY_NUM": 0x00000000,
        "GRF_HDCP22_PERF_RD_LATENCY_SAMP_NUM": 0x00000000,
        "GRF_HDCP22_PERF_RD_LATENCY_ACC_NUM": 0x00000000,
        "GRF_HDCP22_PERF_RD_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_HDCP22_PERF_WR_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_HDCP22_PERF_WORKING_CNT": 0x00000000,
        "GRF_SOC_CON9": 0x00000000,
        "GRF_SOC_CON20": 0x00000249,
        "GRF_SOC_CON21": 0x000002cb,
        "GRF_SOC_CON22": 0x000010cb,
        "GRF_SOC_CON23": 0x00000021,
        "GRF_SOC_CON24": 0x000039f0,
        "GRF_SOC_CON25": 0x0000d45b,
        "GRF_SOC_CON26": 0x00000110,
        "GRF_GPU_PERF_CON0": 0x00000000,
        "GRF_GPU_PERF_CON1": 0x00000000,
        "GRF_GPU_PERF_CON2": 0x00000000,
        "GRF_GPU_PERF_RD_MAX_LATENCY_NUM": 0x00000000,
        "GRF_GPU_PERF_RD_LATENCY_SAMP_NUM": 0x00000000,
        "GRF_GPU_PERF_RD_LATENCY_ACC_NUM": 0x00000000,
        "GRF_GPU_PERF_RD_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_GPU_PERF_WR_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_GPU_PERF_WORKING_CNT": 0x00000000,
        "GRF_CPU_CON0": 0x0000000b,
        "GRF_CPU_CON1": 0x0000f000,
        "GRF_CPU_CON2": 0x0000000b,
        "GRF_CPU_CON3": 0x00003110,
        "GRF_CPU_STATUS0": 0x00000000,
        "GRF_CPU_STATUS1": 0x00000000,
        "GRF_CPU_STATUS2": 0x00000000,
        "GRF_CPU_STATUS3": 0x00000000,
        "GRF_CPU_STATUS4": 0x00000000,
        "GRF_CPU_STATUS5": 0x00000000,
        "GRF_A53_PERF_CON 0": 0x00000000,
        "GRF_A53_PERF_CON 1": 0x00000000,
        "GRF_A53_PERF_CON 2": 0x00000000,
        "GRF_A53_PERF_CON 3": 0x00000000,
        "GRF_A53_PERF_RD_MON_ST": 0x00000000,
        "GRF_A53_PERF_RD_MON_END": 0x00000000,
        "GRF_A53_PERF_WR_MON_ST": 0x00000000,
        "GRF_A53_PERF_WR_MON_END": 0x00000000,
        "GRF_A53_PERF_RD_MAX_LATENCY_NUM": 0x00000000,
        "GRF_A53_PERF_RD_LATENCY_SAMP_NUM": 0x00000000,
        "GRF_A53_PERF_RD_LATENCY_ACC_NUM": 0x00000000,
        "GRF_A53_PERF_RD_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_A53_PERF_WR_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_A53_PERF_WORKING_CNT": 0x00000000,
        "GRF_A53_PERF_INT_STATUS": 0x00000000,
        "GRF_A72_PERF_CON 0": 0x00000000,
        "GRF_A72_PERF_CON 1": 0x00000000,
        "GRF_A72_PERF_CON 2": 0x00000000,
        "GRF_A72_PERF_CON 3": 0x00000000,
        "GRF_A72_PERF_RD_MON_ST": 0x00000000,
        "GRF_A72_PERF_RD_MON_END": 0x00000000,
        "GRF_A72_PERF_WR_MON_ST": 0x00000000,
        "GRF_A72_PERF_WR_MON_END": 0x00000000,
        "GRF_A72_PERF_RD_MAX_LATENCY_NUM": 0x00000000,
        "GRF_A72_PERF_RD_LATENCY_SAMP_NUM": 0x00000000,
        "GRF_A72_PERF_RD_LATENCY_ACC_NUM": 0x00000000,
        "GRF_A72_PERF_RD_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_A72_PERF_WR_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_A72_PERF_WORKING_CNT": 0x00000000,
        "GRF_A72_PERF_INT_STATUS": 0x00000000,
        "GRF_GMAC_PERF_CON0": 0x00000000,
        "GRF_GMAC_PERF_CON1": 0x00000000,
        "GRF_GMAC_PERF_CON2": 0x00000000,
        "GRF_GMAC_PERF_RD_MAX_LATENCY_NUM": 0x00000000,
        "GRF_GMAC_PERF_RD_LATENCY_SAMP_NUM": 0x00000000,
        "GRF_GMAC_PERF_RD_LATENCY_ACC_NUM": 0x00000000,
        "GRF_GMAC_PERF_RD_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_GMAC_PERF_WR_AXI_TOTAL_BYTE": 0x00000000,
        "GRF_GMAC_PERF_WORKING_CNT": 0x00000000,
        "GRF_SOC_CON5": 0x00000008,
        "GRF_SOC_CON6": 0x00000000,
        "GRF_GPIO2A_IOMUX": 0x00000000,
        "GRF_GPIO2B_IOMUX": 0x00000000,
        "GRF_GPIO2C_IOMUX": 0x00000000,
        "GRF_GPIO2D_IOMUX": 0x00000000,
        "GRF_GPIO3A_IOMUX": 0x00000000,
        "GRF_GPIO3B_IOMUX": 0x00000000,
        "GRF_GPIO3C_IOMUX": 0x00000000,
        "GRF_GPIO3D_IOMUX": 0x00000000,
        "GRF_GPIO4A_IOMUX": 0x00000000,
        "GRF_GPIO4B_IOMUX": 0x00000000,
        "GRF_GPIO4C_IOMUX": 0x00000000,
        "GRF_GPIO4D_IOMUX": 0x00000000,
        "GRF_GPIO2A_P": 0x00006aa5,
        "GRF_GPIO2B_P": 0x00000155,
        "GRF_GPIO2C_P": 0x0000ffff,
        "GRF_GPIO2D_P": 0x0000007f,
        "GRF_GPIO3A_P": 0x00005a5a,
        "GRF_GPIO3B_P": 0x00005559,
        "GRF_GPIO3C_P": 0x00000005,
        "GRF_GPIO3D_P": 0x0000aaaa,
        "GRF_GPIO4A_P": 0x0000aa96,
        "GRF_GPIO4B_P": 0x00000655,
        "GRF_GPIO4C_P": 0x00006965,
        "GRF_GPIO4D_P": 0x00002aa9,
        "GRF_GPIO2A_SR": 0x00000000,
        "GRF_GPIO2B_SR": 0x00000000,
        "GRF_GPIO2C_SR": 0x00000000,
        "GRF_GPIO2D_SR": 0x00000000,
        "GRF_GPIO3D_SR": 0x00000000,
        "GRF_GPIO4A_SR": 0x00000000,
        "GRF_GPIO4B_SR": 0x0000003f,
        "GRF_GPIO4C_SR": 0x00000000,
        "GRF_GPIO4D_SR": 0x00000000,
        "GRF_GPIO2A_SMT": 0x00000000,
        "GRF_GPIO2B_SMT": 0x00000000,
        "GRF_GPIO2C_SMT": 0x00000000,
        "GRF_GPIO2D_SMT": 0x00000000,
        "GRF_GPIO3A_SMT": 0x000000f0,
        "GRF_GPIO3B_SMT": 0x00000000,
        "GRF_GPIO3C_SMT": 0x00000000,
        "GRF_GPIO3D_SMT": 0x00000000,
        "GRF_GPIO4A_SMT": 0x00000000,
        "GRF_GPIO4B_SMT": 0x0000003f,
        "GRF_GPIO4C_SMT": 0x00000000,
        "GRF_GPIO4D_SMT": 0x00000000,
        "GRF_GPIO2A_E": 0x00000000,
        "GRF_GPIO2B_E": 0x00000000,
        "GRF_GPIO2C_E": 0x00000000,
        "GRF_GPIO2D_E": 0x00000000,
        "GRF_GPIO3A_E01": 0x00000000,
        "GRF_GPIO3A_E2": 0x00000000,
        "GRF_GPIO3B_E01": 0x00000000,
        "GRF_GPIO3B_E2": 0x00000000,
        "GRF_GPIO3C_E01": 0x00000000,
        "GRF_GPIO3C_E2": 0x00000000,
        "GRF_GPIO3D_E": 0x00000000,
        "GRF_GPIO4A_E": 0x00000000,
        "GRF_GPIO4B_E01": 0x00009249,
        "GRF_GPIO4B_E2": 0x00000000,
        "GRF_GPIO4C_E": 0x00000000,
        "GRF_GPIO4D_E": 0x00000000,
        "GRF_GPIO2C_HE": 0x00000000,
        "GRF_GPIO2D_HE": 0x00000000,
        "GRF_SOC_CON0": 0x00000000,
        "GRF_SOC_CON1": 0x00000000,
        "GRF_SOC_CON2": 0x00000000,
        "GRF_SOC_CON3": 0x00000000,
        "GRF_SOC_CON4": 0x0000010f,
        "GRF_SOC_CON_5_PCIE": 0x00000002,
        "GRF_SOC_CON7": 0x00001000,
        "GRF_SOC_CON8": 0x00000000,
        "GRF_SOC_CON_9_PCIE": 0x00000000,
        "GRF_SOC_STATUS0": 0x00000003,
        "GRF_SOC_STATUS1": 0x00000000,
        "GRF_SOC_STATUS2": 0x00000000,
        "GRF_SOC_STATUS3": 0x00000000,
        "GRF_SOC_STATUS4": 0x00000000,
        "GRF_SOC_STATUS5": 0x00000000,
        "GRF_DDRC0_CON0": 0x00001f81,
        "GRF_DDRC0_CON1": 0x00000000,
        "GRF_DDRC1_CON0": 0x00001f81,
        "GRF_DDRC1_CON1": 0x00000000,
        "GRF_SIG_DETECT_CON0": 0x00000000,
        "GRF_SIG_DETECT_CON1": 0x00000000,
        "GRF_SIG_DETECT_CLR": 0x00000000,
        "GRF_SIG_DETECT_STATUS": 0x00000000,
        "GRF_USB20_PHY0_CON0": 0x00000000,
        "GRF_USB20_PHY0_CON1": 0x00001452,
        "GRF_USB20_PHY0_CON2": 0x000003d2,
        "GRF_USB20_PHY0_CON3": 0x00000001,
        "GRF_USB20_PHY1_CON0": 0x00000000,
        "GRF_USB20_PHY1_CON1": 0x00001452,
        "GRF_USB20_PHY1_CON2": 0x000003d2,
        "GRF_USB20_PHY1_CON3": 0x00000001,
        "GRF_USB3PHY0_CON0": 0x000099c8,
        "GRF_USB3PHY0_CON1": 0x00001000,
        "GRF_USB3PHY0_CON2": 0x00003cc8,
        "GRF_USB3PHY1_CON0": 0x000019c8,
        "GRF_USB3PHY1_CON1": 0x00001000,
        "GRF_USB3PHY1_CON2": 0x00003cc8,
        "GRF_USB3PHY_STATUS0": 0x00000000,
        "GRF_USB3PHY_STATUS1": 0x00000000,
        "GRF_DLL_CON0": 0x00000000,
        "GRF_DLL_CON1": 0x016e3600,
        "GRF_DLL_CON2": 0x016e3600,
        "GRF_DLL_CON3": 0x016e3600,
        "GRF_DLL_CON4": 0x016e3600,
        "GRF_DLL_CON5": 0x00000000,
        "GRF_DLL_STATUS0": 0x00000000,
        "GRF_DLL_STATUS1": 0x00000000,
        "GRF_DLL_STATUS2": 0x00000000,
        "GRF_DLL_STATUS3": 0x00000000,
        "GRF_DLL_STATUS4": 0x00000000,
        "GRF_IO_VSEL": 0x00000000,
        "GRF_SARADC_TESTBIT": 0x00000000,
        "GRF_TSADC_TESTBIT_L": 0x00000000,
        "GRF_TSADC_TESTBIT_H": 0x00000000,
        "GRF_CHIP_ID_ADDR": 0x00000000,
        "GRF_FAST_BOOT_ADDR": 0x00000000,
        "GRF_EMMCCORE_CON0": 0x00000000,
        "GRF_EMMCCORE_CON1": 0x00000000,
        "GRF_EMMCCORE_CON2": 0x00000000,
        "GRF_EMMCCORE_CON3": 0x00000000,
        "GRF_EMMCCORE_CON4": 0x00000000,
        "GRF_EMMCCORE_CON5": 0x00000000,
        "GRF_EMMCCORE_CON6": 0x00000000,
        "GRF_EMMCCORE_CON7": 0x00000000,
        "GRF_EMMCCORE_CON8": 0x00000000,
        "GRF_EMMCCORE_CON9": 0x00000000,
        "GRF_EMMCCORE_CON10": 0x00000000,
        "GRF_EMMCCORE_CON11": 0x00000000,
        "GRF_EMMCCORE_STATUS0": 0x00000000,
        "GRF_EMMCCORE_STATUS1": 0x00000000,
        "GRF_EMMCCORE_STATUS2": 0x00000000,
        "GRF_EMMCCORE_STATUS3": 0x00000000,
        "GRF_EMMCPHY_CON 0": 0x00000000,
        "GRF_EMMCPHY_CON 1": 0x00000000,
        "GRF_EMMCPHY_CON 2": 0x00000000,
        "GRF_EMMCPHY_CON 3": 0x00000000,
        "GRF_EMMCPHY_CON 4": 0x00000000,
        "GRF_EMMCPHY_CON 5": 0x00000000,
        "GRF_EMMCPHY_CON 6": 0x00000000,
        "GRF_EMMCPHY_STATUS": 0x00000000,
    }
    def __init__(self, **kwargs):
        super(RK_GRF,self).__init__(**kwargs)
        self._regs=self._REG_DEFAULT.copy()
        self._file=None
        self._gdb_enabled=True
    def sendToGdb(self,msg): 
        root=self._parent._parent._parent
        root.system.workload.sendToGdb(msg)
    def triggerGdb(self): 
        if self._gdb_enabled:
            root=self._parent._parent._parent
            root.system.workload.triggerGDB(7,0,"",0)
    def writeToFile(self, string):
        if self._file==None:
            self._file=open(os.path.join(m5.options.outdir,str(self)),"w")
        self._file.write(string)
        self._file.flush()
    def handlePacket(self,p):
        p2=fakePioDevice.Packet(p.daddr,p.data,p.size,p.write)
        p=p2
        if not p.daddr in self._REG_NAMES.keys():
            print("error unknow register:",hex(p.daddr))
            return False
        reg=self._REG_NAMES[p.daddr]
        if reg=="":
            pass
        else:
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self._regs[reg]:x}-0x{p.to_int():x}")
        return True