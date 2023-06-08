"""
From TRM V1.3 part1
Memory map:
    -RAM:
    0x0000_0000-0xF800_0000: DDR(4G-128M)
    
    D    0xF800_0000-0xFE00_0000: PCIe (96M)
    R    0xFE30_0000-0xFE31_0000: Reserved (3M)
    D    0xFE30_0000-0xFE31_0000: GMAC (64k)
    S    0xFE32_0000-0xFE33_0000: SDMMC (64k)
    S    0xFE33_0000-0xFE34_0000: eMMC (64k)
    D    0xFE34_0000-0xFE37_0000: HSIC (192k)
    D    0xFE37_0000-0xFE38_0000: HSIC PHY (64k)
    D    0xFE38_0000-0xFE3C_0000: USB2.0_HOST0 (256K)
    D    0xFE3C_0000-0xFE40_0000: USB2.0_HOST1 (256K)
    D    0xFE40_0000-0xFE80_0000: DEBUG (4MB)
    D    0xFE80_0000-0xFE90_0000: USB3.0/2.0_OTG0 (1M)
    D    0xFE90_0000-0xFEA0_0000: USB3.0/2.0_OTG1 (1M)
    R    0xFEA0_0000-0xFEC0_0000: Reserved (2M)
    D    0xFEC0_0000-0xFED0_0000: DP (1M)
    R    0xFED0_0000-0xFEE0_0000: Reserved (1M)
    D    0xFEE0_0000-0xFF00_0000: GICS500 (2M)
    
    R    0xFF00_0000-0xFF10_0000: Reserved(1M)

    D    0xFF10_0000-0xFF11_0000: SAR-ADC (64K)
    P    0xFF11_0000-0xFF12_0000: I2C1 (64K)
    P    0xFF12_0000-0xFF13_0000: I2C2 (64K)
    P    0xFF13_0000-0xFF14_0000: I2C3 (64K)
    P    0xFF14_0000-0xFF15_0000: I2C5 (64K)
    P    0xFF15_0000-0xFF16_0000: I2C6 (64K)
    P    0xFF16_0000-0xFF17_0000: I2C7 (64K)
    P    0xFF17_0000-0xFF18_0000: Reserved (64K)
    P    0xFF18_0000-0xFF19_0000: UART0 (64K)
    P    0xFF19_0000-0xFF1A_0000: UART1 (64K)
    P    0xFF1A_0000-0xFF1B_0000: UART2 (64K)
    P    0xFF1B_0000-0xFF1C_0000: UART3 (64K)
    P    0xFF1C_0000-0xFF1D_0000: SPI0 (64K)
    P    0xFF1D_0000-0xFF1E_0000: SPI1 (64K)
    P    0xFF1E_0000-0xFF1F_0000: SPI2 (64K)
    P    0xFF1F_0000-0xFF20_0000: SPI4 (64K)
    
    P    0xFF20_0000-0xFF21_0000: SPI5 (64K)
    R    0xFF21_0000-0xFF26_0000: Reserved (320K)
    D    0xFF26_0000-0xFF27_0000: TS-ADC (64K)
    R    0xFF27_0000-0xFF31_0000: Reserved (640K)
        
    D    0xFF31_0000-0xFF32_0000: PMU (64K)
    P    0xFF32_0000-0xFF33_0000: PMUGRF (64K)
    P    0xFF33_0000-0xFF34_0000: PMUSGRF (64K)
    R    0xFF34_0000-0xFF35_0000: Reserved (64K)
    P    0xFF35_0000-0xFF36_0000: SPI3 (64K)
    P    0xFF36_0000-0xFF37_0000: PMUTIMER0~1 (64K)
    P    0xFF37_0000-0xFF38_0000: UART4 (64K)
    P    0xFF38_0000-0xFF39_0000: WDT2 (64K)
    P    0xFF39_0000-0xFF3A_0000: MAILBOX1 (64K)
    R    0xFF3A_0000-0xFF3B_0000: Reserved (64K)
    M    0xFF3B_0000-0xFF3C_0000: INTMEM1 (64K)
    P    0xFF3C_0000-0xFF3D_0000: I2C0 (64K)
    P    0xFF3D_0000-0xFF3E_0000: I2C4 (64K)
    P    0xFF3E_0000-0xFF3F_0000: I2C8 (64K)
    R    0xFF3F_0000-0xFF42_0000: Reserved (192K)
    R    0xFF3F_0000-0xFF42_0000: Reserved (192K)
        
    P    0xFF42_0000-0xFF43_0000: PWM_4CH (64K)
    R    0xFF43_0000-0xFF62_0000: Reserved (1984K)
    P    0xFF62_0000-0xFF63_0000: CIC (64K)
    P    0xFF63_0000-0xFF64_0000: DFI_MONITOR (64K)
    R    0xFF64_0000-0xFF65_0000: Reserved (64K)
    D    0xFF65_0000-0xFF66_0000: VIDEO_ENCODER (64K)
    D    0xFF66_0000-0xFF67_0000: VIDEO_DECODER (64K)
    P    0xFF67_0000-0xFF68_0000: IEP (64K)
    P    0xFF68_0000-0xFF69_0000: RGA (64K)
    P    0xFF69_0000-0xFF6A_0000: EFUSE (64K)
    P    0xFF6A_0000-0xFF6B_0000: DCF (64K)
    P    0xFF6B_0000-0xFF6C_0000: MAILBOX0 (64K)
    R    0xFF6C_0000-0xFF6D_0000: Reserved (64K)
    P    0xFF6D_0000-0xFF6E_0000: DMAC0 (64K)
    P    0xFF6E_0000-0xFF6F_0000: DMAC1 (64K)
    R    0xFF6F_0000-0xFF72_0000: Reserved (192K)
        
    P    0xFF72_0000-0xFF73_0000: GPIO0 (64K)
    P    0xFF73_0000-0xFF74_0000: GPIO1 (64K)
    R    0xFF74_0000-0xFF75_0000: Reserved (64K)
    P    0xFF75_0000-0xFF76_0000: PMUCRU (64K)
    P    0xFF76_0000-0xFF77_0000: CRU (64K)
    P    0xFF77_0000-0xFF78_0000: GRF (64K)
    P    0xFF78_0000-0xFF78_8000: GPIO2 (32K)
    P    0xFF78_8000-0xFF79_0000: GPIO3 (32K)
    P    0xFF79_0000-0xFF79_8000: GPIO4 (32K)
    P    0xFF79_8000-0xFF79_C000: INTR_ARB0 (16K)
    P    0xFF79_C000-0xFF7A_0000: INTR_ARB1 (16K)
    P    0xFF7A_0000-0xFF7B_0000: TCPD0 (64K)
    P    0xFF7B_0000-0xFF7C_0000: TCPD1 (64K)
    D    0xFF7C_0000-0xFF80_0000: TYPEC_PHY0 (256K)
       
    D    0xFF80_0000-0xFF84_0000: TYPEC_PHY1 (256K)
    P    0xFF84_0000-0xFF84_8000: WDT1 (32K)
    P    0xFF84_8000-0xFF85_0000: WDT0 (32K)
    P    0xFF85_0000-0xFF85_8000: TIMER0~5_6ch (32K)
    P    0xFF85_8000-0xFF86_0000: TIMER6~11_6ch (32K)
    P    0xFF86_0000-0xFF86_8000: STIMER0~5_6ch (32K)
    P    0xFF86_8000-0xFF87_0000: STIMER6~11_6ch (32K)

    P    0xFF87_0000-0xFF88_0000: SPDIF (64K)
    P    0xFF88_0000-0xFF89_0000: I2S0_8CH (64K)
    P    0xFF89_0000-0xFF8A_0000: I2S1_8CH (64K)
    P    0xFF8A_0000-0xFF8B_0000: I2S2_8CH (64K)
    P    0xFF8B_0000-0xFF8B_8000: CRYPTO0 (32K)
    P    0xFF8B_8000-0xFF8C_0000: CRYPTO1 (32K)
    M    0xFF8C_0000-0xFF8F_0000: INTMEM0 (192K)
    P    0xFF8F_0000-0xFF90_0000: VOP_LIT (64K)
        
    P    0xFF90_0000-0xFF91_0000: VOP_BIG (64K)
    P    0xFF91_0000-0xFF92_0000: ISP0 (64K)
    P    0xFF92_0000-0xFF93_0000: ISP1 (64K)
    P    0xFF93_0000-0xFF94_0000: HDCPMMU (64K)
    P    0xFF94_0000-0xFF96_0000: HDMI (128K)
    P    0xFF96_0000-0xFF96_8000: DSI_HOST0 (32K)
    P    0xFF96_8000-0xFF97_0000: DSI_HOST1 (32K)
    P    0xFF97_0000-0xFF97_8000: eDP (32K)
    R    0xFF97_8000-0xFF98_8000: Reserved (64K)
    P    0xFF98_8000-0xFF99_0000: HDCP2.2 (32K)
    R    0xFF99_8000-0xFF9A_0000: Reserved (64K)
        
        
    D    0xFF9A_0000-0xFF9B_0000: GPU (64K)
    R    0xFF9B_0000-0xFFA5_0000: Reserved(640K)
    D    0xFFA5_0000-0xFFA8_0000: Service NoC (192K)
    P    0xFFA8_0000-0xFFA8_4000: DDRC0 (64K)
    D    0xFFA8_4000-0xFFA8_8000: Service NoC (16K)
    P    0xFFA8_8000-0xFFA8_C000: DDRC1 (16K)
    D    0xFFA8_C000-0xFFA9_0000: Service NoC (64K)
    D    0xFFA9_0000-0xFFB0_0000: Service NoC (448K)
        
    D    0xFFB0_0000-0xFFC0_0000: CCI500 (1M) core link
    R    0xFFC0_0000-0xFFFA_0000: Reserved (3712KB)
        
    P    0xFFFA_0000-0xFFFB_0000: EFUSE1 (64K)
    D    0xFFA5_0000-0xFFA8_0000: SDMAC0 (64K)
    D    0xFFFC_0000-0xFFFD_0000: SDMAC1 (64K)
    M    0xFFFD_0000-0xFFFE_0000: BOOTROM (64K)
    R    0xFFFE_0000-0xFFFF_0000: Reserved (64K)
    M    0xFFFF_0000-0xFFFF_FFFF: INTMEM0/BOOTROM (64K)

               
        
"""

if __name__ == "__main__":
    import re
    memories=[]
    devices=[]
    with open("rk_pi4.py") as f:
        for l in f:
            #print(l,end='')
            m=re.search("(.)[ ]+0x([a-fA-F\d_]+)-0x([a-fA-F\d_]+): (.+) \(\d+.\)",l)
            if m:
                c=m.group(1)
                st=m.group(2).replace("_","")
                end=m.group(3).replace("_","")
                name=re.sub("-|~|/|\.| ","_",m.group(4)).lower()
                if name !="reserved":
                    if c=="M":
                        memories.append(name)
                        print(f"{name}=SimpleMemory(AddrRange(start=0x{st},end=0x{end}),conf_table_reported=False)")
                    else:
                        devices.append(name)
                        print(f"{name}=testPioDevice(AddrRange(start=0x{st},end=0x{end}))")
    print("mem",memories)
    print("dev",end=' ')
    for d in devices:
        print(f"self.{d}",end=',\n')
    exit(0)
from rk_realview import *
class Rk_pi4_RealView(Rk_RealView):
    _mem_regions = [
                    AddrRange(0x00000000, 0xf8000000),
                    AddrRange(0x100000000, size='510GiB')
                    ]
    
    pcie=testPioDevice(AddrRange(start=0xF8000000,end=0xFE000000))
    gmac=testPioDevice(AddrRange(start=0xFE300000,end=0xFE310000))
    sdmmc=testPioDevice(AddrRange(start=0xFE320000,end=0xFE330000))
    emmc=testPioDevice(AddrRange(start=0xFE330000,end=0xFE340000))
    hsic=testPioDevice(AddrRange(start=0xFE340000,end=0xFE370000))
    hsic_phy=testPioDevice(AddrRange(start=0xFE370000,end=0xFE380000))
    usb2_0_host0=testPioDevice(AddrRange(start=0xFE380000,end=0xFE3C0000))
    usb2_0_host1=testPioDevice(AddrRange(start=0xFE3C0000,end=0xFE400000))
    usb3_0_2_0_otg0=testPioDevice(AddrRange(start=0xFE800000,end=0xFE900000))
    usb3_0_2_0_otg1=testPioDevice(AddrRange(start=0xFE900000,end=0xFEA00000))
    dp=testPioDevice(AddrRange(start=0xFEC00000,end=0xFED00000))
    
    gics500=Gicv3(
        dist_addr=0xFEE00000,
        redist_addr=0xFEF00000,
        maint_int=ArmPPI(num=25),
        gicv4=False,
        its=NULL,
    )
    sar_adc=testPioDevice(AddrRange(start=0xFF100000,end=0xFF110000))
    i2c1=testPioDevice(AddrRange(start=0xFF110000,end=0xFF120000))
    i2c2=testPioDevice(AddrRange(start=0xFF120000,end=0xFF130000))
    i2c3=testPioDevice(AddrRange(start=0xFF130000,end=0xFF140000))
    i2c5=testPioDevice(AddrRange(start=0xFF140000,end=0xFF150000))
    i2c6=testPioDevice(AddrRange(start=0xFF150000,end=0xFF160000))
    i2c7=testPioDevice(AddrRange(start=0xFF160000,end=0xFF170000))
    uart0=testPioDevice(AddrRange(start=0xFF180000,end=0xFF190000))
    uart1=testPioDevice(AddrRange(start=0xFF190000,end=0xFF1A0000))
    uart2=testPioDevice(AddrRange(start=0xFF1A0000,end=0xFF1B0000))
    uart3=testPioDevice(AddrRange(start=0xFF1B0000,end=0xFF1C0000))
    spi0=testPioDevice(AddrRange(start=0xFF1C0000,end=0xFF1D0000))
    spi1=testPioDevice(AddrRange(start=0xFF1D0000,end=0xFF1E0000))
    spi2=testPioDevice(AddrRange(start=0xFF1E0000,end=0xFF1F0000))
    spi4=testPioDevice(AddrRange(start=0xFF1F0000,end=0xFF200000))
    spi5=testPioDevice(AddrRange(start=0xFF200000,end=0xFF210000))
    ts_adc=testPioDevice(AddrRange(start=0xFF260000,end=0xFF270000))
    pmu=testPioDevice(AddrRange(start=0xFF310000,end=0xFF320000))
    pmugrf=testPioDevice(AddrRange(start=0xFF320000,end=0xFF330000))
    pmusgrf=testPioDevice(AddrRange(start=0xFF330000,end=0xFF340000))
    spi3=testPioDevice(AddrRange(start=0xFF350000,end=0xFF360000))
    pmutimer0_1=testPioDevice(AddrRange(start=0xFF360000,end=0xFF370000))
    uart4=testPioDevice(AddrRange(start=0xFF370000,end=0xFF380000))
    wdt2=testPioDevice(AddrRange(start=0xFF380000,end=0xFF390000))
    mailbox1=testPioDevice(AddrRange(start=0xFF390000,end=0xFF3A0000))
    intmem1=SimpleMemory(AddrRange(start=0xFF3B0000,end=0xFF3C0000),conf_table_reported=False)
    i2c0=testPioDevice(AddrRange(start=0xFF3C0000,end=0xFF3D0000))
    i2c4=testPioDevice(AddrRange(start=0xFF3D0000,end=0xFF3E0000))
    i2c8=testPioDevice(AddrRange(start=0xFF3E0000,end=0xFF3F0000))
    pwm_4ch=testPioDevice(AddrRange(start=0xFF420000,end=0xFF430000))
    cic=testPioDevice(AddrRange(start=0xFF620000,end=0xFF630000))
    dfi_monitor=testPioDevice(AddrRange(start=0xFF630000,end=0xFF640000))
    video_encoder=testPioDevice(AddrRange(start=0xFF650000,end=0xFF660000))
    video_decoder=testPioDevice(AddrRange(start=0xFF660000,end=0xFF670000))
    iep=testPioDevice(AddrRange(start=0xFF670000,end=0xFF680000))
    rga=testPioDevice(AddrRange(start=0xFF680000,end=0xFF690000))
    efuse=testPioDevice(AddrRange(start=0xFF690000,end=0xFF6A0000))
    dcf=testPioDevice(AddrRange(start=0xFF6A0000,end=0xFF6B0000))
    mailbox0=testPioDevice(AddrRange(start=0xFF6B0000,end=0xFF6C0000))
    dmac0=testPioDevice(AddrRange(start=0xFF6D0000,end=0xFF6E0000))
    dmac1=testPioDevice(AddrRange(start=0xFF6E0000,end=0xFF6F0000))
    gpio0=testPioDevice(AddrRange(start=0xFF720000,end=0xFF730000))
    gpio1=testPioDevice(AddrRange(start=0xFF730000,end=0xFF740000))
    pmucru=testPioDevice(AddrRange(start=0xFF750000,end=0xFF760000))
    cru=testPioDevice(AddrRange(start=0xFF760000,end=0xFF770000))
    grf=testPioDevice(AddrRange(start=0xFF770000,end=0xFF780000))
    gpio2=testPioDevice(AddrRange(start=0xFF780000,end=0xFF788000))
    gpio3=testPioDevice(AddrRange(start=0xFF788000,end=0xFF790000))
    gpio4=testPioDevice(AddrRange(start=0xFF790000,end=0xFF798000))
    intr_arb0=testPioDevice(AddrRange(start=0xFF798000,end=0xFF79C000))
    intr_arb1=testPioDevice(AddrRange(start=0xFF79C000,end=0xFF7A0000))
    tcpd0=testPioDevice(AddrRange(start=0xFF7A0000,end=0xFF7B0000))
    tcpd1=testPioDevice(AddrRange(start=0xFF7B0000,end=0xFF7C0000))
    typec_phy0=testPioDevice(AddrRange(start=0xFF7C0000,end=0xFF800000))
    typec_phy1=testPioDevice(AddrRange(start=0xFF800000,end=0xFF840000))
    wdt1=testPioDevice(AddrRange(start=0xFF840000,end=0xFF848000))
    wdt0=testPioDevice(AddrRange(start=0xFF848000,end=0xFF850000))
    timer0_5_6ch=testPioDevice(AddrRange(start=0xFF850000,end=0xFF858000))
    timer6_11_6ch=testPioDevice(AddrRange(start=0xFF858000,end=0xFF860000))
    stimer0_5_6ch=testPioDevice(AddrRange(start=0xFF860000,end=0xFF868000))
    stimer6_11_6ch=testPioDevice(AddrRange(start=0xFF868000,end=0xFF870000))
    spdif=testPioDevice(AddrRange(start=0xFF870000,end=0xFF880000))
    i2s0_8ch=testPioDevice(AddrRange(start=0xFF880000,end=0xFF890000))
    i2s1_8ch=testPioDevice(AddrRange(start=0xFF890000,end=0xFF8A0000))
    i2s2_8ch=testPioDevice(AddrRange(start=0xFF8A0000,end=0xFF8B0000))
    crypto0=testPioDevice(AddrRange(start=0xFF8B0000,end=0xFF8B8000))
    crypto1=testPioDevice(AddrRange(start=0xFF8B8000,end=0xFF8C0000))
    intmem0=SimpleMemory(AddrRange(start=0xFF8C0000,end=0xFF8F0000),conf_table_reported=False)
    vop_lit=testPioDevice(AddrRange(start=0xFF8F0000,end=0xFF900000))
    vop_big=testPioDevice(AddrRange(start=0xFF900000,end=0xFF910000))
    isp0=testPioDevice(AddrRange(start=0xFF910000,end=0xFF920000))
    isp1=testPioDevice(AddrRange(start=0xFF920000,end=0xFF930000))
    hdcpmmu=testPioDevice(AddrRange(start=0xFF930000,end=0xFF940000))
    hdmi=testPioDevice(AddrRange(start=0xFF940000,end=0xFF960000))
    dsi_host0=testPioDevice(AddrRange(start=0xFF960000,end=0xFF968000))
    dsi_host1=testPioDevice(AddrRange(start=0xFF968000,end=0xFF970000))
    edp=testPioDevice(AddrRange(start=0xFF970000,end=0xFF978000))
    hdcp2_2=testPioDevice(AddrRange(start=0xFF988000,end=0xFF990000))
    gpu=testPioDevice(AddrRange(start=0xFF9A0000,end=0xFF9B0000))
    service_noc=testPioDevice(AddrRange(start=0xFFA50000,end=0xFFA80000))
    ddrc0=testPioDevice(AddrRange(start=0xFFA80000,end=0xFFA84000))
    service_noc=testPioDevice(AddrRange(start=0xFFA84000,end=0xFFA88000))
    ddrc1=testPioDevice(AddrRange(start=0xFFA88000,end=0xFFA8C000))
    service_noc=testPioDevice(AddrRange(start=0xFFA8C000,end=0xFFA90000))
    service_noc=testPioDevice(AddrRange(start=0xFFA90000,end=0xFFB00000))
    cci500=testPioDevice(AddrRange(start=0xFFB00000,end=0xFFC00000))
    efuse1=testPioDevice(AddrRange(start=0xFFFA0000,end=0xFFFB0000))
    sdmac0=testPioDevice(AddrRange(start=0xFFA50000,end=0xFFA80000))
    sdmac1=testPioDevice(AddrRange(start=0xFFFC0000,end=0xFFFD0000))
    bootrom=SimpleMemory(AddrRange(start=0xFFFD0000,end=0xFFFE0000),conf_table_reported=False)
    intmem0_bootrom=SimpleMemory(AddrRange(start=0xFFFF0000,end=0xFFFFFFFF),conf_table_reported=False)


    def setupBootLoader(self, cur_sys, loc, boot_loader=None):
        if boot_loader is None:
            boot_loader = [loc("boot_foundation.arm64")]
        super().setupBootLoader(cur_sys, boot_loader)
        



    def _on_chip_devices(self):
        return [
            self.intmem1, self.intmem0, self.bootrom, self.intmem0_bootrom
        ] 

    def _on_chip_memory(self):
        memories = [self.pcie,
self.gmac,
self.sdmmc,
self.emmc,
self.hsic,
self.hsic_phy,
self.usb2_0_host0,
self.usb2_0_host1,
self.usb3_0_2_0_otg0,
self.usb3_0_2_0_otg1,
self.dp,
self.gics500,
self.sar_adc,
self.i2c1,
self.i2c2,
self.i2c3,
self.i2c5,
self.i2c6,
self.i2c7,
self.uart0,
self.uart1,
self.uart2,
self.uart3,
self.spi0,
self.spi1,
self.spi2,
self.spi4,
self.spi5,
self.ts_adc,
self.pmu,
self.pmugrf,
self.pmusgrf,
self.spi3,
self.pmutimer0_1,
self.uart4,
self.wdt2,
self.mailbox1,
self.i2c0,
self.i2c4,
self.i2c8,
self.pwm_4ch,
self.cic,
self.dfi_monitor,
self.video_encoder,
self.video_decoder,
self.iep,
self.rga,
self.efuse,
self.dcf,
self.mailbox0,
self.dmac0,
self.dmac1,
self.gpio0,
self.gpio1,
self.pmucru,
self.cru,
self.grf,
self.gpio2,
self.gpio3,
self.gpio4,
self.intr_arb0,
self.intr_arb1,
self.tcpd0,
self.tcpd1,
self.typec_phy0,
self.typec_phy1,
self.wdt1,
self.wdt0,
self.timer0_5_6ch,
self.timer6_11_6ch,
self.stimer0_5_6ch,
self.stimer6_11_6ch,
self.spdif,
self.i2s0_8ch,
self.i2s1_8ch,
self.i2s2_8ch,
self.crypto0,
self.crypto1,
self.vop_lit,
self.vop_big,
self.isp0,
self.isp1,
self.hdcpmmu,
self.hdmi,
self.dsi_host0,
self.dsi_host1,
self.edp,
self.hdcp2_2,
self.gpu,
self.service_noc,
self.ddrc0,
self.service_noc,
self.ddrc1,
self.service_noc,
self.service_noc,
self.cci500,
self.efuse1,
self.sdmac0,
self.sdmac1
        ]
        return memories

    ### Off-chip devices ###
    io_voltage = VoltageDomain(voltage="3.3V")
    clock32KHz = SrcClockDomain(clock="32kHz")
    clock24MHz = SrcClockDomain(clock="24MHz")




    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.clock32KHz.voltage_domain = self.io_voltage
        self.clock24MHz.voltage_domain = self.io_voltage
        #self.system_watchdog.clk_domain = self.dcc.osc_sys
        #self.watchdog.clk_domain = self.clock32KHz

    def attachPciDevice(self, device, *args, **kwargs):
        device.host = self.pci_host
        self._num_pci_dev += 1
        device.pci_bus = 0
        device.pci_dev = self._num_pci_dev
        device.pci_func = 0
        self._attach_device(device, *args, **kwargs)

    def attachSmmu(self, devices, bus):
        """
        Instantiate a single SMMU and attach a group of client devices to it.
        The devices' dma port is wired to the SMMU and the SMMU's dma port
        is attached to the bus. In order to make it work, the list of clients
        shouldn't contain any device part of the _off_chip_devices or
        _on_chip_devices.
        This method should be called only once.

        Parameters:
            devices (list): List of devices which will be using the SMMU
            bus (Bus): The bus downstream of the SMMU. Its response port will
                       receive memory requests from the SMMU, and its request
                       port will forward accesses to the memory mapped devices
        """
        if hasattr(self, "smmu"):
            m5.fatal("A SMMU has already been instantiated\n")

        self.smmu = SMMUv3(reg_map=AddrRange(0x2B400000, size=0x00020000))

        self.smmu.request = bus.cpu_side_ports
        self.smmu.control = bus.mem_side_ports

        dma_ports = []
        for dev in devices:
            self._attach_device(dev, bus, dma_ports)
            self.smmu.connect(dev)

    def setupBootLoader(self, cur_sys, boot_loader):
        super().setupBootLoader(cur_sys, boot_loader, 0x8000000, 0x80000000)

        #  Setup m5ops. It's technically not a part of the boot
        #  loader, but this is the only place we can configure the
        #  system.
        cur_sys.m5ops_base = 0x10010000

    def attachScmi(self, bus):
        # Generate and attach the mailbox
        self._attach_device(self.mailbox, bus)

        # Generate and attach the SCMI platform
        _scmi_comm = ScmiCommunication(
            agent_channel=ScmiAgentChannel(
                shmem=self.non_trusted_sram,
                shmem_range=AddrRange(0x2E000000, size=0x200),
                doorbell=self.mailbox.highp_ap2scp,
            ),
            platform_channel=ScmiPlatformChannel(
                shmem=self.non_trusted_sram,
                shmem_range=AddrRange(0x2E000000, size=0x200),
                doorbell=self.mailbox.highp_scp2ap,
            ),
        )

        self.scmi = ScmiPlatform(comms=[_scmi_comm])
        self._attach_device(self.scmi, bus)

    def generateDeviceTree(self, state):
        # Generate using standard RealView function
        dt = list(super().generateDeviceTree(state))
        if len(dt) > 1:
            raise Exception("System returned too many DT nodes")
        node = dt[0]

        node.appendCompatible(["arm,vexpress"])
        node.append(FdtPropertyStrings("model", ["V2P-CA15"]))
        node.append(FdtPropertyWords("arm,hbi", [0x0]))
        node.append(FdtPropertyWords("arm,vexpress,site", [0xF]))

        system = self.system.unproxy(self)
        if system._have_psci:
            # PSCI functions exposed to the kernel
            if not system.release.has(ArmExtension("SECURITY")):
                raise AssertionError("PSCI requires EL3 (have_security)")

            psci_node = FdtNode("psci")
            psci_node.appendCompatible(
                ["arm,psci-1.0", "arm,psci-0.2", "arm,psci"]
            )
            method = "smc"
            psci_node.append(FdtPropertyStrings("method", method))
            psci_node.append(FdtPropertyWords("cpu_suspend", 0xC4000001))
            psci_node.append(FdtPropertyWords("cpu_off", 0x84000002))
            psci_node.append(FdtPropertyWords("cpu_on", 0xC4000003))
            psci_node.append(FdtPropertyWords("sys_poweroff", 0x84000008))
            psci_node.append(FdtPropertyWords("sys_reset", 0x84000009))
            node.append(psci_node)

        yield node


