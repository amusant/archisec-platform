"""
From TRM V1.3 part1
Memory map:
    -RAM:
    0x0000_0000-0xF800_0000: DDR(4G-128M)
    
    D    0xF800_0000-0xFE00_0000: PCIe (96M)
    R    0xFE00_0000-0xFE30_0000: Reserved (3M)
    D    0xFE30_0000-0xFE31_0000: GMAC (64k)
    D    0xFE31_0000-0xFE32_0000: SDIO (64k)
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
    D    0xFFA5_0000-0xFFA8_0000: Service NoC1 (192K)
    P    0xFFA8_0000-0xFFA8_4000: DDRC0 (64K)
    D    0xFFA8_4000-0xFFA8_8000: Service NoC2 (16K)
    P    0xFFA8_8000-0xFFA8_C000: DDRC1 (16K)
    D    0xFFA8_C000-0xFFA9_0000: Service NoC3 (64K)
    D    0xFFA9_0000-0xFFB0_0000: Service NoC4 (448K)
        
    D    0xFFB0_0000-0xFFC0_0000: CCI500 (1M) core link
    R    0xFFC0_0000-0xFFFA_0000: Reserved (3712KB)
        
    P    0xFFFA_0000-0xFFFB_0000: EFUSE1 (64K)
    D    0xFFFB_0000-0xFFFC_0000: SDMAC0 (64K)
    D    0xFFFC_0000-0xFFFD_0000: SDMAC1 (64K)
    M    0xFFFD_0000-0xFFFE_0000: BOOTROM (64K)
    R    0xFFFE_0000-0xFFFF_0000: Reserved (64K)
    M    0xFFFF_0000-0xFFFF_FFFF: INTMEM0/BOOTROM (64K)

               
        
"""
from ...rk33xx.rk_platform import *
from ...rk33xx.rk_device import *
from ...rk33xx.mmc.rk_emmc import RK_eMMC
from ...rk33xx.mmc.rk_sdmmc import RK_sdMMC
from ...rk33xx.devices import *
from ...rk33xx.soc import *
from .misc import *
from ...rk33xx.devices.i2c.rk8xx import *
from ...rk33xx.devices.i2c.fan53555 import *
class RK3399_Platform(RkPlatform):
    _mem_regions = [
                    AddrRange(0x00000000, size=0xf8000000),
                    ]
    pcie=RK_FakePio(pio_addr=0xF8000000,pio_size=0x6000000)
    gmac=RK_FakePio(pio_addr=0xFE300000,pio_size=0x10000)
    sdio=RK_FakePio(pio_addr=0xFE310000,pio_size=0x10000)
    sdmmc=RK_sdMMC(pio_addr=0xFE320000,pio_size=0x10000,interrupt=ArmSPI(num=97),amba_id=0x0)
    emmc=RK_eMMC(pio_addr=0xFE330000,pio_size=0x10000,interrupt=ArmSPI(num=43),amba_id=0x0)
    hsic=RK_FakePio(pio_addr=0xFE340000,pio_size=0x30000)
    hsic_phy=RK_FakePio(pio_addr=0xFE370000,pio_size=0x10000)
    usb2_0_host0=RK_FakePio(pio_addr=0xFE380000,pio_size=0x40000)
    usb2_0_host1=RK_FakePio(pio_addr=0xFE3C0000,pio_size=0x40000)
    debug=RK_FakePio(pio_addr=0xFE400000,pio_size=0x400000)
    usb3_0_2_0_otg0=RK_FakePio(pio_addr=0xFE800000,pio_size=0x100000)
    usb3_0_2_0_otg1=RK_FakePio(pio_addr=0xFE900000,pio_size=0x100000)
    dp=RK_FakePio(pio_addr=0xFEC00000,pio_size=0x100000)
    gics500=RK_Gics500(dist_addr=0xFEE00000,redist_addr=0xFEF00000,maint_int=ArmPPI(num=25),gicv4=False,it_lines=288,its=Gicv3Its(pio_addr=0xFEE20000))
    sar_adc=RK_FakePio(pio_addr=0xFF100000,pio_size=0x10000)
    i2c1=RK_I2C(pio_addr=0xFF110000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=91))
    i2c2=RK_I2C(pio_addr=0xFF120000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=67))
    i2c3=RK_I2C(pio_addr=0xFF130000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=66))
    i2c5=RK_I2C(pio_addr=0xFF140000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=70))
    i2c6=RK_I2C(pio_addr=0xFF150000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=69))
    i2c7=RK_I2C(pio_addr=0xFF160000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=68))
    m5_device=M5_Device(pio_addr=0xFF170000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=68))
    uart0=RK_UART(pio_addr=0xFF180000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=130))
    uart1=RK_UART(pio_addr=0xFF190000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=131))
    uart2=RK_UART(pio_addr=0xFF1A0000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=132))
    uart3=RK_UART(pio_addr=0xFF1B0000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=133))
    spi0=RK_FakePio(pio_addr=0xFF1C0000,pio_size=0x10000)
    spi1=RK_FakePio(pio_addr=0xFF1D0000,pio_size=0x10000)
    spi2=RK_FakePio(pio_addr=0xFF1E0000,pio_size=0x10000)
    spi4=RK_FakePio(pio_addr=0xFF1F0000,pio_size=0x10000)
    spi5=RK_FakePio(pio_addr=0xFF200000,pio_size=0x10000)
    ts_adc=RK_FakePio(pio_addr=0xFF260000,pio_size=0x10000)
    pmu=RK_PMU(pio_addr=0xFF310000,pio_size=0x10000,amba_id=0x0)
    pmugrf=RK_PMUGRF(pio_addr=0xFF320000,pio_size=0x10000,amba_id=0x0)
    pmusgrf=RK_PMUSGRF(pio_addr=0xFF330000,pio_size=0x10000)
    spi3=RK_FakePio(pio_addr=0xFF350000,pio_size=0x10000)
    pmutimer0_1=RK_FakePio(pio_addr=0xFF360000,pio_size=0x10000)
    uart4=RK_UART(pio_addr=0xFF370000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=134))
    wdt2=RK_Watchdog(pio_addr=0xFF380000,pio_size=0x10000,interrupt=ArmSPI(num=154))
    mailbox1=RK_Mailbox(pio_addr=0xFF390000,pio_size=0x10000,amba_id=0x0)
    intmem1=SimpleMemory(range=AddrRange(start=0xFF3B0000,end=0xFF3C0000),conf_table_reported=False)
    i2c0=RK_I2C(pio_addr=0xFF3C0000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=89))
    i2c4=RK_I2C(pio_addr=0xFF3D0000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=88))
    i2c8=RK_I2C(pio_addr=0xFF3E0000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=90))
    pwm_4ch=RK_FakePio(pio_addr=0xFF420000,pio_size=0x10000)
    cic=RK_CIC(pio_addr=0xFF620000,pio_size=0x10000)
    dfi_monitor=RK_FakePio(pio_addr=0xFF630000,pio_size=0x10000)
    video_encoder=RK_FakePio(pio_addr=0xFF650000,pio_size=0x10000)
    video_decoder=RK_FakePio(pio_addr=0xFF660000,pio_size=0x10000)
    iep=RK_FakePio(pio_addr=0xFF670000,pio_size=0x10000)
    rga=RK_FakePio(pio_addr=0xFF680000,pio_size=0x10000)
    efuse0=RK_efuse(pio_addr=0xFF690000,pio_size=0x10000)
    dcf=RK_FakePio(pio_addr=0xFF6A0000,pio_size=0x10000)
    mailbox0=RK_Mailbox(pio_addr=0xFF6B0000,pio_size=0x10000,amba_id=0x0)
    dmac0=RK_FakePio(pio_addr=0xFF6D0000,pio_size=0x10000)
    dmac1=RK_FakePio(pio_addr=0xFF6E0000,pio_size=0x10000)
    gpio0=RK_GPIO(pio_addr=0xFF720000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=46))
    gpio1=RK_GPIO(pio_addr=0xFF730000,pio_size=0x10000,amba_id=0x0,interrupt=ArmSPI(num=47))
    pmucru=RK_PMUCRU(pio_addr=0xFF750000,pio_size=0x10000,amba_id=0x0)
    cru=RK_CRU(pio_addr=0xFF760000,pio_size=0x10000,amba_id=0x0)
    grf=RK_GRF(pio_addr=0xFF770000,pio_size=0x10000,amba_id=0x0)
    gpio2=RK_GPIO(pio_addr=0xFF780000,pio_size=0x8000,amba_id=0x0,interrupt=ArmSPI(num=48))
    gpio3=RK_GPIO(pio_addr=0xFF788000,pio_size=0x8000,amba_id=0x0,interrupt=ArmSPI(num=49))
    gpio4=RK_GPIO(pio_addr=0xFF790000,pio_size=0x8000,amba_id=0x0,interrupt=ArmSPI(num=50))
    intr_arb0=RK_FakePio(pio_addr=0xFF798000,pio_size=0x4000)
    intr_arb1=RK_FakePio(pio_addr=0xFF79C000,pio_size=0x4000)
    tcpd0=RK_FakePio(pio_addr=0xFF7A0000,pio_size=0x10000)
    tcpd1=RK_FakePio(pio_addr=0xFF7B0000,pio_size=0x10000)
    typec_phy0=RK_FakePio(pio_addr=0xFF7C0000,pio_size=0x40000)
    typec_phy1=RK_FakePio(pio_addr=0xFF800000,pio_size=0x40000)
    wdt1=RK_Watchdog(pio_addr=0xFF840000,pio_size=0x8000,interrupt=ArmSPI(num=152))
    wdt0=RK_Watchdog(pio_addr=0xFF848000,pio_size=0x8000,interrupt=ArmSPI(num=153))
    #timer0_5_6ch
    timer0=RK_Timer(pio_addr=0xFF850000,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=113))
    timer1=RK_Timer(pio_addr=0xFF850200,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=114))
    timer2=RK_Timer(pio_addr=0xFF850400,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=115))
    timer3=RK_Timer(pio_addr=0xFF850600,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=116))
    timer4=RK_Timer(pio_addr=0xFF850800,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=117))
    timer5=RK_Timer(pio_addr=0xFF850a00,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=118))
    #timer6_11_6ch
    timer6=RK_Timer(pio_addr=0xFF858000,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=119))
    timer7=RK_Timer(pio_addr=0xFF858200,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=120))
    timer8=RK_Timer(pio_addr=0xFF858400,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=121))
    timer9=RK_Timer(pio_addr=0xFF858600,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=122))
    timer10=RK_Timer(pio_addr=0xFF858800,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=123))
    timer11=RK_Timer(pio_addr=0xFF858a00,pio_size=0x200,amba_id=0x0,interrupt=ArmSPI(num=124))
    stimer0_5_6ch=RK_FakePio(pio_addr=0xFF860000,pio_size=0x8000)
    stimer6_11_6ch=RK_FakePio(pio_addr=0xFF868000,pio_size=0x8000)
    spdif=RK_FakePio(pio_addr=0xFF870000,pio_size=0x10000)
    i2s0_8ch=RK_FakePio(pio_addr=0xFF880000,pio_size=0x10000)
    i2s1_8ch=RK_FakePio(pio_addr=0xFF890000,pio_size=0x10000)
    i2s2_8ch=RK_FakePio(pio_addr=0xFF8A0000,pio_size=0x10000)
    crypto0=RK_FakePio(pio_addr=0xFF8B0000,pio_size=0x8000)
    crypto1=RK_FakePio(pio_addr=0xFF8B8000,pio_size=0x8000)
    intmem0=SimpleMemory(range=AddrRange(start=0xFF8C0000,end=0xFF8F0000),conf_table_reported=False)
    vop_lit=RK_FakePio(pio_addr=0xFF8F0000,pio_size=0x10000)
    vop_big=RK_FakePio(pio_addr=0xFF900000,pio_size=0x10000)
    isp0=RK_FakePio(pio_addr=0xFF910000,pio_size=0x10000)
    isp1=RK_FakePio(pio_addr=0xFF920000,pio_size=0x10000)
    hdcpmmu=RK_FakePio(pio_addr=0xFF930000,pio_size=0x10000)
    hdmi=RK_HDMI(pio_addr=0xFF940000,pio_size=0x20000,amba_id=0x0)
    dsi_host0=RK_FakePio(pio_addr=0xFF960000,pio_size=0x8000)
    dsi_host1=RK_FakePio(pio_addr=0xFF968000,pio_size=0x8000)
    edp=RK_FakePio(pio_addr=0xFF970000,pio_size=0x8000)
    hdcp2_2=RK_FakePio(pio_addr=0xFF988000,pio_size=0x8000)
    gpu=RK_FakePio(pio_addr=0xFF9A0000,pio_size=0x10000)
    service_noc1=RK_FakePio(pio_addr=0xFFA50000,pio_size=0x30000)
    ddrc0=RK_DDRC(pio_addr=0xFFA80000,pio_size=0x4000,amba_id=0x0)
    service_noc2=RK_FakePio(pio_addr=0xFFA84000,pio_size=0x4000)
    ddrc1=RK_DDRC(pio_addr=0xFFA88000,pio_size=0x4000,amba_id=0x0)
    service_noc3=RK_FakePio(pio_addr=0xFFA8C000,pio_size=0x4000)
    service_noc4=RK_FakePio(pio_addr=0xFFA90000,pio_size=0x70000)
    cci500=RK_CCI(pio_addr=0xFFB00000,pio_size=0x100000,amba_id=0x0)
    efuse1=RK_efuse(pio_addr=0xFFFA0000,pio_size=0x10000,secure=True)
    sdmac0=RK_FakePio(pio_addr=0xFFFB0000,pio_size=0x10000)
    sdmac1=RK_FakePio(pio_addr=0xFFFC0000,pio_size=0x10000)
    bootrom=SimpleMemory(range=AddrRange(start=0xFFFD0000,end=0xFFFF0000),conf_table_reported=False)
    intmem0_bootrom=SimpleMemory(range=AddrRange(start=0xFFFF0000,end=0x100000000),conf_table_reported=False)
    

    #Reserved
    reserved=[
        RK_Reserved(pio_addr=0xFE000000,pio_size=0x00300000),
        RK_Reserved(pio_addr=0xFFF00000,pio_size=0x0A0000)
    ]
    sys_counter = SystemCounter(
        freqs=[0x16e3600,0xffffffff]
    )
    generic_timer = GenericTimer(
        cntfrq=0x16e3600,
        int_el3_phys=ArmPPI(num=29, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el1_phys=ArmPPI(num=30, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el1_virt=ArmPPI(num=27, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_ns_phys=ArmPPI(num=26, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_ns_virt=ArmPPI(num=28, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_s_phys=ArmPPI(num=20, int_type="IRQ_TYPE_LEVEL_LOW"),
        int_el2_s_virt=ArmPPI(num=19, int_type="IRQ_TYPE_LEVEL_LOW"),
    )
    def setupBootLoader(self, cur_sys, loc, boot_loader=None):
        if boot_loader is None:
            boot_loader = [loc("boot_foundation.arm64")]
        super().setupBootLoader(cur_sys, boot_loader)
        

    def _in_cci_devices(self):
        return[self.cci500,
               self.pmucru,
                self.intmem1, 
            
                
                self.pmutimer0_1,
                self.pmu,
                self.pmugrf,
                self.pmusgrf,
               ]
    def _in_cci_memory(self):
        return []
    def _perilp_memory(self):
        return [self.bootrom,self.intmem0_bootrom,
            self.intmem0,

        ] 
    def _main_devices(self):
        return[
            self.video_encoder,
            self.video_decoder,
            self.iep,
            self.rga,
            self.vop_lit,
            self.vop_big,
            self.isp0,
            self.isp1,
            self.hdcpmmu,
            self.hdmi,
            self.dp,
            self.edp,
            self.gpu,
            self.cic,
            self.dfi_monitor,
            self.dsi_host0,
            self.dsi_host1,
            self.hdcp2_2,
            self.service_noc1,
            self.ddrc0,
            self.service_noc2,
            self.ddrc1,
            self.service_noc3,
            self.service_noc4,
        ]
    def _perilp_devices(self):
        return[
            self.gics500,
            self.gics500.its,
            self.crypto0,
            self.crypto1,
            self.dcf,
            self.dmac0,
            self.dmac1,
            self.sdmac0,
            self.sdmac1,
            self.uart0,
            self.uart1,
            self.uart2,
            self.uart3,
            self.uart4,

            self.i2c1,
            self.i2c2,
            self.i2c3,
            self.i2c5,
            self.i2c6,
            self.i2c7,
            self.i2c0,
            self.i2c4,
            self.i2c8,
            self.efuse0,
            self.efuse1,
            self.sar_adc,
            self.ts_adc,
            self.grf,
            #related to M0 CPU
            self.intr_arb0,
            self.intr_arb1,

        ]
        
    def _peri_devices(self):
        return[
            self.debug,
            self.m5_device,
            self.gpio0,
            self.gpio1,
            self.gpio2,
            self.gpio3,
            self.gpio4,
            self.pwm_4ch,
            self.cru,
            self.mailbox0,
            self.mailbox1,
            self.wdt1,
            self.wdt0,
            self.wdt2,
            self.timer0,self.timer1,self.timer2,self.timer3,self.timer4,self.timer5,
            self.timer6,self.timer7,self.timer8,self.timer9,self.timer10,self.timer11,
            self.stimer0_5_6ch,
            self.stimer6_11_6ch,
            self.reserved[0],
            self.reserved[1]
        ]
    def _perihp_devices(self):
        return[
            self.gmac,self.pcie,
            self.usb3_0_2_0_otg0,
            self.usb3_0_2_0_otg1,
            self.tcpd0,
            self.tcpd1,
            self.typec_phy0,
            self.typec_phy1,


            self.sdio,
            self.spdif,
            self.spi0,
            self.spi1,
            self.spi2,
            self.spi3,
            self.spi4,
            self.spi5,
            self.i2s0_8ch,
            self.i2s1_8ch,
            self.i2s2_8ch,

            self.sdmmc,
            self.emmc,

            self.hsic,
            self.hsic_phy,

            self.usb2_0_host0,
            self.usb2_0_host1,
        ]
    def _get_main_inter_addressRanges(self):
        return 

    ### Off-chip devices ###
    io_voltage = VoltageDomain(voltage="3.3V")
    inter_voltage = VoltageDomain(voltage="1.0V")
    clock32KHz = SrcClockDomain(clock="32kHz")
    clock24MHz = SrcClockDomain(clock="24MHz")

    main_inter=RK3399_Main_Interconnect()
    perilp_inter=RK3399_PeriLP_Interconnect()
    perihp_inter=RK3399_PeriHP_Interconnect()
    perislv_inter=RK3399_PeriSlave_Interconnect()
    lpslv_nsp=RK3399_LP_Bridge()
    lp_nsp=RK3399_LP_Bridge()
    hp_nsp=RK3399_HP_Bridge()
    
    cci_m0=RK3399_CCI_Bridge()
    cci_m1=RK3399_CCI_Bridge()
    def __init__(self,system, **kwargs):
        super().__init__()
        self.pmu.setup(system)
        #system.membus
        #self.uart2._function=uartPacket
        #self.timer0_5_6ch._function=timerPacket
        #self.timer6_11_6ch._function=timerPacket
        #self.reserved[0]._function=packetTriggerGdb
        #self.gpio0.input(7,1)#SD card detect
        self.clock32KHz.voltage_domain = self.io_voltage
        self.clock24MHz.voltage_domain = self.io_voltage
        #self.i2c0.connect(RK_809())
        self.i2c0.connect(RK_8XX(0X11,0x11))
        self.i2c0.connect(AN_SYR83X(0x41))
        self.i2c0.connect(AN_SYR83X(0x40))
        #self.system_watchdog.clk_domain = self.dcc.osc_sys
        #self.watchdog.clk_domain = self.clock32KHz

    def attachPciDevice(self, device, *args, **kwargs):
        device.host = self.pci_host
        self._num_pci_dev += 1
        device.pci_bus = 0
        device.pci_dev = self._num_pci_dev
        device.pci_func = 0
        self._attach_device(device, *args, **kwargs)
    def config_system(self,system):
        system.voltage_domain = VoltageDomain(voltage="1.V")
        system.clk_domain = SrcClockDomain(
            clock="60MHz",
            voltage_domain=system.voltage_domain)
    def attach_interconnect(self,cpu_clusters):
        for cluster in cpu_clusters:
                print("connecting cluster to insterconnect:",cluster)
                cluster.connectMemSide(self._cci_inter)
                cluster.connectTLB(self._cci_inter)
        for d in self._in_cci_devices():
            self._attach_device(d,self._cci_inter,self._cci_inter)
        for d in self._in_cci_memory():
            self._attach_memory(d,self._cci_inter)
        for d in self._main_devices():
            self._attach_device(d,self.main_inter,self.main_inter)
            
        #Peri Interconnect
        for d in self._perilp_devices():
            self._attach_device(d,self.perislv_inter,self.perilp_inter)
        for d in self._perihp_devices():
            self._attach_device(d,self.perislv_inter,self.perihp_inter)
        for d in self._peri_devices():
            self._attach_device(d,self.perislv_inter,self.perislv_inter)
        
        for m in self._perilp_memory():
            self._attach_memory(m,self.perislv_inter)
    def build_interconnect(self,):
        perilp_mem_ranges=self._get_list_addr_range(self._peri_devices()+
            self._perilp_devices()+self._perilp_memory())
        perihp_mem_ranges=self._get_list_addr_range(self._perihp_devices())
        main_mem_ranges=self._get_list_addr_range(self._main_devices())+self._mem_regions
        
        self._cci_inter=RK3399_CCI_Interconnect()
        #voltage domain
        self._cci_inter.clk_domain.voltage_domain=self.inter_voltage
        self.main_inter.clk_domain.voltage_domain=self.inter_voltage
        self.perilp_inter.clk_domain.voltage_domain=self.inter_voltage
        self.perihp_inter.clk_domain.voltage_domain=self.inter_voltage
        self.perislv_inter.clk_domain.voltage_domain=self.inter_voltage
        self.lpslv_nsp.clk_domain=self.perislv_inter.clk_domain
        self.lp_nsp.clk_domain=self.perilp_inter.clk_domain
        self.hp_nsp.clk_domain=self.perihp_inter.clk_domain
        
        self.cci_m0.clk_domain=self._cci_inter.clk_domain
        self.cci_m1.clk_domain=self._cci_inter.clk_domain
        
        self.perislv_inter.badaddr_responder =RK_BadAddr(pio_addr=0x0,pio_size=0x0)
        self.perihp_inter.badaddr_responder =RK_BadAddr(pio_addr=0x0,pio_size=0x0)
        self.perilp_inter.badaddr_responder =RK_BadAddr(pio_addr=0x0,pio_size=0x0)
        self._cci_inter.badaddr_responder =RK_BadAddr(pio_addr=0x0,pio_size=0x0)
        self.main_inter.badaddr_responder =RK_BadAddr(pio_addr=0x0,pio_size=0x0)
        #3 bridge between bus
        #slv to main
        #hp to main
        #lp to main
        self.lpslv_nsp # from slv to main
        self.perislv_inter.mem_side_ports=self.lpslv_nsp.cpu_side_port
        self.main_inter.cpu_side_ports=self.lpslv_nsp.mem_side_port
        self.lpslv_nsp.ranges=main_mem_ranges
    
        #from lp and hp to main
        self.perilp_inter.mem_side_ports=self.lp_nsp.cpu_side_port
        self.perihp_inter.mem_side_ports=self.hp_nsp.cpu_side_port
        self.lp_nsp.ranges=main_mem_ranges
        self.hp_nsp.ranges=main_mem_ranges
       
        #self.main_inter.cpu_side_ports=self.lpslv_nsp.mem_side_port
        self.main_inter.cpu_side_ports=self.lp_nsp.mem_side_port
        self.main_inter.cpu_side_ports=self.hp_nsp.mem_side_port
        
        #CCI inter bus
        #MO to to perislv, M1 to main
        self.cci_m0.ranges=perilp_mem_ranges+perihp_mem_ranges
        self.cci_m1.ranges=main_mem_ranges
        self._cci_inter.mem_side_ports=self.cci_m0.cpu_side_port
        self._cci_inter.mem_side_ports=self.cci_m1.cpu_side_port
        
        self.main_inter.cpu_side_ports=self.cci_m1.mem_side_port
        self.perislv_inter.cpu_side_ports=self.cci_m0.mem_side_port
        return self._cci_inter
            
    def get_dram_xbar(self):
        return self.main_inter
        
    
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
