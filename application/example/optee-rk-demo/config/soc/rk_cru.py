from m5.defines import buildEnv
import m5
from m5.params import *
from m5.proxy import *
from m5.util.fdthelper import *
from m5.objects.TestPio import *
from m5.objects.TestAmba import *#TestAmbaPioDevice,TestAmbaDevice,TestAmbaIntDevice
from rk_realview import fakePioDevice
class RK_CRU(TestAmbaPioDevice):
    
    _REG_NAMES={
        0x0000:"CRU_LPLL_CON0", # LPLL configuration register0, defaut: 0x00000096
        0x0004:"CRU_LPLL_CON1", # LPLL configuration register1, defaut: 0x00001202
        0x0008:"CRU_LPLL_CON2", # LPLL configuration register2, defaut: 0x0000031f
        0x000c:"CRU_LPLL_CON3", # LPLL configuration register3, defaut: 0x00000008
        0x0010:"CRU_LPLL_CON4", # LPLL configuration register4, defaut: 0x00000007
        0x0014:"CRU_LPLL_CON5", # LPLL configuration register5, defaut: 0x00007f00
        0x0020:"CRU_BPLL_CON0", # BPLL configuration register0, defaut: 0x00000064
        0x0024:"CRU_BPLL_CON1", # BPLL configuration register1, defaut: 0x00001201
        0x0028:"CRU_BPLL_CON2", # BPLL configuration register2, defaut: 0x0000031f
        0x002c:"CRU_BPLL_CON3", # BPLL configuration register3, defaut: 0x00000008
        0x0030:"CRU_BPLL_CON4", # BPLL configuration register4, defaut: 0x00000007
        0x0034:"CRU_BPLL_CON5", # BPLL configuration register5, defaut: 0x00007f00
        0x0040:"CRU_DPLL_CON0", # DPLL configuration register0, defaut: 0x00000064
        0x0044:"CRU_DPLL_CON1", # DPLL configuration register1, defaut: 0x00001301
        0x0048:"CRU_DPLL_CON2", # DPLL configuration register2, defaut: 0x0000031f
        0x004c:"CRU_DPLL_CON3", # DPLL configuration register3, defaut: 0x00000008
        0x0050:"CRU_DPLL_CON4", # DPLL configuration register4, defaut: 0x00000007
        0x0054:"CRU_DPLL_CON5", # DPLL configuration register5, defaut: 0x00007f00
        0x0060:"CRU_CPLL_CON0", # CPLL configuration register0, defaut: 0x000000c0
        0x0064:"CRU_CPLL_CON1", # CPLL configuration register1, defaut: 0x00001302
        0x0068:"CRU_CPLL_CON2", # CPLL configuration register2, defaut: 0x0000031f
        0x006c:"CRU_CPLL_CON3", # CPLL configuration register3, defaut: 0x00000008
        0x0070:"CRU_CPLL_CON4", # CPLL configuration register4, defaut: 0x00000007
        0x0074:"CRU_CPLL_CON5", # CPLL configuration register5, defaut: 0x00007f00
        0x0080:"CRU_GPLL_CON0", # GPLL configuration register0, defaut: 0x000000c6
        0x0084:"CRU_GPLL_CON1", # GPLL configuration register1, defaut: 0x00002202
        0x0088:"CRU_GPLL_CON2", # GPLL configuration register2, defaut: 0x0000031f
        0x008c:"CRU_GPLL_CON3", # GPLL configuration register3, defaut: 0x00000008
        0x0090:"CRU_GPLL_CON4", # GPLL configuration register4, defaut: 0x00000007
        0x0094:"CRU_GPLL_CON5", # GPLL configuration register5, defaut: 0x00007f00
        0x00a0:"CRU_NPLL_CON0", # NPLL configuration register0, defaut: 0x000000fa
        0x00a4:"CRU_NPLL_CON1", # NPLL configuration register1, defaut: 0x00001203
        0x00a8:"CRU_NPLL_CON2", # NPLL configuration register2, defaut: 0x0000031f
        0x00ac:"CRU_NPLL_CON3", # NPLL configuration register3, defaut: 0x00000008
        0x00b0:"CRU_NPLL_CON4", # NPLL configuration register4, defaut: 0x00000007
        0x00b4:"CRU_NPLL_CON5", # NPLL configuration register5, defaut: 0x00007f00
        0x00c0:"CRU_VPLL_CON0", # VPLL configuration register0, defaut: 0x000000c6
        0x00c4:"CRU_VPLL_CON1", # VPLL configuration register1, defaut: 0x00001202
        0x00c8:"CRU_VPLL_CON2", # VPLL configuration register2, defaut: 0x0000031f
        0x00cc:"CRU_VPLL_CON3", # VPLL configuration register3, defaut: 0x00000008
        0x00d0:"CRU_VPLL_CON4", # VPLL configuration register4, defaut: 0x00000007
        0x00d4:"CRU_VPLL_CON5", # VPLL configuration register5, defaut: 0x00007f00
        0x0100:"CRU_CLKSEL_CON0", # Internal clock select and divide register0, defaut: 0x00000101
        0x0104:"CRU_CLKSEL_CON1", # Internal clock select and divide register1, defaut: 0x00000303
        0x0108:"CRU_CLKSEL_CON2", # Internal clock select and divide register2, defaut: 0x00000141
        0x010c:"CRU_CLKSEL_CON3", # Internal clock select and divide register3, defaut: 0x00006303
        0x0110:"CRU_CLKSEL_CON4", # Internal clock select and divide register4, defaut: 0x00000041
        0x0114:"CRU_CLKSEL_CON5", # Internal clock select and divide register5, defaut: 0x00008341
        0x0118:"CRU_CLKSEL_CON6", # Internal clock select and divide register6, defaut: 0x00000320
        0x011c:"CRU_CLKSEL_CON7", # Internal clock select and divide register7, defaut: 0x00000101
        0x0120:"CRU_CLKSEL_CON8", # Internal clock select and divide register8, defaut: 0x00000101
        0x0124:"CRU_CLKSEL_CON9", # Internal clock select and divide register9, defaut: 0x00004141
        0x0128:"CRU_CLKSEL_CON10", # Internal clock select and divide register10, defaut: 0x00000101
        0x012c:"CRU_CLKSEL_CON11", # Internal clock select and divide register11, defaut: 0x00000101
        0x0130:"CRU_CLKSEL_CON12", # Internal clock select and divide register12, defaut: 0x00000100
        0x0134:"CRU_CLKSEL_CON13", # Internal clock select and divide register13, defaut: 0x00000361
        0x0138:"CRU_CLKSEL_CON14", # Internal clock select and divide register14, defaut: 0x00003181
        0x013c:"CRU_CLKSEL_CON15", # Internal clock select and divide register15, defaut: 0x00000500
        0x0140:"CRU_CLKSEL_CON16", # Internal clock select and divide register16, defaut: 0x00000500
        0x0144:"CRU_CLKSEL_CON17", # Internal clock select and divide register17, defaut: 0x00000300
        0x0148:"CRU_CLKSEL_CON18", # Internal clock select and divide register18, defaut: 0x00004a87
        0x014c:"CRU_CLKSEL_CON19", # Internal clock select and divide register19, defaut: 0x00000100
        0x0150:"CRU_CLKSEL_CON20", # Internal clock select and divide register20, defaut: 0x00009303
        0x0154:"CRU_CLKSEL_CON21", # Internal clock select and divide register21, defaut: 0x00000003
        0x0158:"CRU_CLKSEL_CON22", # Internal clock select and divide register22, defaut: 0x00000400
        0x015c:"CRU_CLKSEL_CON23", # Internal clock select and divide register23, defaut: 0x00003181
        0x0160:"CRU_CLKSEL_CON24", # Internal clock select and divide register24, defaut: 0x00008103
        0x0164:"CRU_CLKSEL_CON25", # Internal clock select and divide register25, defaut: 0x00000183
        0x0168:"CRU_CLKSEL_CON26", # Internal clock select and divide register26, defaut: 0x00000103
        0x016c:"CRU_CLKSEL_CON27", # Internal clock select and divide register27, defaut: 0x000002dc
        0x0170:"CRU_CLKSEL_CON28", # Internal clock select and divide register28, defaut: 0x00000300
        0x0174:"CRU_CLKSEL_CON29", # Internal clock select and divide register29, defaut: 0x00000300
        0x0178:"CRU_CLKSEL_CON30", # Internal clock select and divide register30, defaut: 0x00000300
        0x017c:"CRU_CLKSEL_CON31", # Internal clock select and divide register31, defaut: 0x00000000
        0x0180:"CRU_CLKSEL_CON32", # Internal clock select and divide register32, defaut: 0x00006300
        0x0184:"CRU_CLKSEL_CON33", # Internal clock select and divide register33, defaut: 0x00000200
        0x0188:"CRU_CLKSEL_CON34", # Internal clock select and divide register34, defaut: 0x00000200
        0x018c:"CRU_CLKSEL_CON35", # Internal clock select and divide register35, defaut: 0x00000200
        0x0190:"CRU_CLKSEL_CON36", # Internal clock select and divide register36, defaut: 0x00000200
        0x0198:"CRU_CLKSEL_CON38", # Internal clock select and divide register38 , defaut: 0x00003f3f
        0x019c:"CRU_CLKSEL_CON39", # Internal clock select and divide register39, defaut: 0x00000041
        0x01a0:"CRU_CLKSEL_CON40", # Internal clock select and divide register40, defaut: 0x00000000
        0x01a4:"CRU_CLKSEL_CON41", # Internal clock select and divide register41, defaut: 0x00000000
        0x01a8:"CRU_CLKSEL_CON42", # Internal clock select and divide register42, defaut: 0x00000101
        0x01ac:"CRU_CLKSEL_CON43", # Internal clock select and divide register43, defaut: 0x00000421
        0x01b0:"CRU_CLKSEL_CON44", # Internal clock select and divide register44, defaut: 0x00000700
        0x01b4:"CRU_CLKSEL_CON45", # Internal clock select and divide register45, defaut: 0x000002dc
        0x01b8:"CRU_CLKSEL_CON46", # Internal clock select and divide register46, defaut: 0x00000004
        0x01bc:"CRU_CLKSEL_CON47", # Internal clock select and divide register47, defaut: 0x00000102
        0x01c0:"CRU_CLKSEL_CON48", # Internal clock select and divide register48, defaut: 0x00000102
        0x01c4:"CRU_CLKSEL_CON49", # Internal clock select and divide register49, defaut: 0x00000001
        0x01c8:"CRU_CLKSEL_CON50", # Internal clock select and divide register50, defaut: 0x00000003
        0x01cc:"CRU_CLKSEL_CON51", # Internal clock select and divide register51, defaut: 0x00000005
        0x01d0:"CRU_CLKSEL_CON52", # Internal clock select and divide register52, defaut: 0x00000005
        0x01d4:"CRU_CLKSEL_CON53", # Internal clock select and divide register53, defaut: 0x00000101
        0x01d8:"CRU_CLKSEL_CON54", # Internal clock select and divide register54, defaut: 0x00000101
        0x01dc:"CRU_CLKSEL_CON55", # Internal clock select and divide register55, defaut: 0x00008181
        0x01e0:"CRU_CLKSEL_CON56", # Internal clock select and divide register56, defaut: 0x00000320
        0x01e4:"CRU_CLKSEL_CON57", # Internal clock select and divide register57, defaut: 0x00000005
        0x01e8:"CRU_CLKSEL_CON58", # Internal clock select and divide register58, defaut: 0x0000071f
        0x01ec:"CRU_CLKSEL_CON59", # Internal clock select and divide register59, defaut: 0x00000707
        0x01f0:"CRU_CLKSEL_CON60", # Internal clock select and divide register60 , defaut: 0x00000707
        0x01f4:"CRU_CLKSEL_CON61", # Internal clock select and divide register61, defaut: 0x00000303
        0x01f8:"CRU_CLKSEL_CON62", # Internal clock select and divide register62, defaut: 0x00000303
        0x01fc:"CRU_CLKSEL_CON63", # Internal clock select and divide register63, defaut: 0x00000303
        0x0200:"CRU_CLKSEL_CON64", # Internal clock select and divide register64, defaut: 0x000000c5
        0x0204:"CRU_CLKSEL_CON65", # Internal clock select and divide register65, defaut: 0x000000c5
        0x0280:"CRU_CLKSEL_CON96", # Internal clock select and divide register80, defaut: 0x0bb8ea60
        0x0284:"CRU_CLKSEL_CON97", # Internal clock select and divide register81, defaut: 0x0bb8ea60
        0x0288:"CRU_CLKSEL_CON98", # Internal clock select and divide register82, defaut: 0x0bb8ea60
        0x028c:"CRU_CLKSEL_CON99", # Internal clock select and divide register83, defaut: 0x0bb8ea60
        0x0290:"CRU_CLKSEL_CON100", # Internal clock select and divide register84, defaut: 0x0bb8ea60
        0x0294:"CRU_CLKSEL_CON101", # Internal clock select and divide register85, defaut: 0x0bb8ea60
        0x0298:"CRU_CLKSEL_CON102", # Internal clock select and divide register86, defaut: 0x0bb8ea60
        0x029c:"CRU_CLKSEL_CON103", # Internal clock select and divide register87, defaut: 0x0bb8ea60
        0x02a4:"CRU_CLKSEL_CON105", # Internal clock select and divide register89, defaut: 0x0bb8ea60
        0x02a8:"CRU_CLKSEL_CON106", # Internal clock select and divide register90, defaut: 0x0bb8ea60
        0x02ac:"CRU_CLKSEL_CON107", # Internal clock select and divide register91 , defaut: 0x0bb8ea60
        0x0300:"CRU_CLKGATE_CON0", # Internal clock gating register0, defaut: 0x00000000
        0x0304:"CRU_CLKGATE_CON1", # Internal clock gating register1, defaut: 0x00000000
        0x0308:"CRU_CLKGATE_CON2", # Internal clock gating register2, defaut: 0x00000000
        0x030c:"CRU_CLKGATE_CON3", # Internal clock gating register3, defaut: 0x00000000
        0x0310:"CRU_CLKGATE_CON4", # Internal clock gating register4, defaut: 0x00000000
        0x0314:"CRU_CLKGATE_CON5", # Internal clock gating register5, defaut: 0x00000000
        0x0318:"CRU_CLKGATE_CON6", # Internal clock gating register6, defaut: 0x00000000
        0x031c:"CRU_CLKGATE_CON7", # Internal clock gating register7, defaut: 0x00000000
        0x0320:"CRU_CLKGATE_CON8", # Internal clock gating register8, defaut: 0x00000000
        0x0324:"CRU_CLKGATE_CON9", # Internal clock gating register9, defaut: 0x00000000
        0x0328:"CRU_CLKGATE_CON10", # Internal clock gating register10, defaut: 0x00000000
        0x032c:"CRU_CLKGATE_CON11", # Internal clock gating register11 , defaut: 0x00000000
        0x0330:"CRU_CLKGATE_CON12", # Internal clock gating register12, defaut: 0x00000000
        0x0334:"CRU_CLKGATE_CON13", # Internal clock gating register13, defaut: 0x00000000
        0x0338:"CRU_CLKGATE_CON14", # Internal clock gating register14, defaut: 0x00000000
        0x033c:"CRU_CLKGATE_CON15", # Internal clock gating register15, defaut: 0x00000000
        0x0340:"CRU_CLKGATE_CON16", # Internal clock gating register16, defaut: 0x00000000
        0x0344:"CRU_CLKGATE_CON17", # Internal clock gating register17, defaut: 0x00000000
        0x0348:"CRU_CLKGATE_CON18", # Internal clock gating register18, defaut: 0x00000000
        0x034c:"CRU_CLKGATE_CON19", # Internal clock gating register19, defaut: 0x00000000
        0x0350:"CRU_CLKGATE_CON20", # Internal clock gating register20, defaut: 0x00000000
        0x0354:"CRU_CLKGATE_CON21", # Internal clock gating register21, defaut: 0x00000000
        0x0358:"CRU_CLKGATE_CON22", # Internal clock gating register22, defaut: 0x00000000
        0x035c:"CRU_CLKGATE_CON23", # Internal clock gating register23, defaut: 0x00000000
        0x0360:"CRU_CLKGATE_CON24", # Internal clock gating register24, defaut: 0x00000000
        0x0364:"CRU_CLKGATE_CON25", # Internal clock gating register25, defaut: 0x00000000
        0x0368:"CRU_CLKGATE_CON26", # Internal clock gating register26, defaut: 0x00000000
        0x036c:"CRU_CLKGATE_CON27", # Internal clock gating register27, defaut: 0x00000000
        0x0370:"CRU_CLKGATE_CON28", # Internal clock gating register28, defaut: 0x00000000
        0x0374:"CRU_CLKGATE_CON29", # Internal clock gating register29, defaut: 0x00000000
        0x0378:"CRU_CLKGATE_CON30", # Internal clock gating register30, defaut: 0x00000000
        0x037c:"CRU_CLKGATE_CON31", # Internal clock gating register31, defaut: 0x00000000
        0x0380:"CRU_CLKGATE_CON32", # Internal clock gating register32, defaut: 0x00000000
        0x0384:"CRU_CLKGATE_CON33", # Internal clock gating register33, defaut: 0x00000000
        0x0388:"CRU_CLKGATE_CON34", # Internal clock gating register34, defaut: 0x00000000
        0x0400:"CRU_SOFTRST_CON0", # Internal software reset control register0, defaut: 0x00000000
        0x0404:"CRU_SOFTRST_CON1", # Internal software reset control register1, defaut: 0x00000000
        0x0408:"CRU_SOFTRST_CON2", # Internal software reset control register2, defaut: 0x00000000
        0x040c:"CRU_SOFTRST_CON3", # Internal software reset control register3, defaut: 0x00000010
        0x0410:"CRU_SOFTRST_CON4", # Internal software reset control register4, defaut: 0x00000000
        0x0414:"CRU_SOFTRST_CON5", # Internal software reset control register5, defaut: 0x00000000
        0x0418:"CRU_SOFTRST_CON6", # Internal software reset control register6, defaut: 0x00000000
        0x041c:"CRU_SOFTRST_CON7", # Internal software reset control register7, defaut: 0x00000000
        0x0420:"CRU_SOFTRST_CON8", # Internal software reset control register8, defaut: 0x000000bc
        0x0424:"CRU_SOFTRST_CON9", # Internal software reset control register9 , defaut: 0x00000000
        0x0428:"CRU_SOFTRST_CON10", # Internal software reset control register10, defaut: 0x00000000
        0x042c:"CRU_SOFTRST_CON11", # Internal software reset control register11, defaut: 0x00000014
        0x0430:"CRU_SOFTRST_CON12", # Internal software reset control register12, defaut: 0x00000000
        0x0434:"CRU_SOFTRST_CON13", # Internal software reset control register13, defaut: 0x00000000
        0x0438:"CRU_SOFTRST_CON14", # Internal software reset control register14, defaut: 0x00000000
        0x043c:"CRU_SOFTRST_CON15", # Internal software reset control register15, defaut: 0x00000000
        0x0440:"CRU_SOFTRST_CON16", # Internal software reset control register16, defaut: 0x00000000
        0x0444:"CRU_SOFTRST_CON17", # Internal software reset control register17, defaut: 0x00000000
        0x0448:"CRU_SOFTRST_CON18", # Internal software reset control register18, defaut: 0x00000000
        0x044c:"CRU_SOFTRST_CON19", # Internal software reset control register19, defaut: 0x00000000
        0x0450:"CRU_SOFTRST_CON20", # Internal software reset control register20, defaut: 0x00000000
        0x0500:"CRU_GLB_SRST_FST_VALUE", # The first global software reset config value, defaut: 0x00000000
        0x0504:"CRU_GLB_SRST_SND_VALUE", # The second global software reset config value, defaut: 0x00000000
        0x0508:"CRU_GLB_CNT_TH", # Global soft reset counter threshold, defaut: 0x00000000
        0x050c:"CRU_MISC_CON", # Output clock selection for test, defaut: 0x00000000
        0x0510:"CRU_GLB_RST_CON", # Global reset trigger select, defaut: 0x00000000
        0x0514:"CRU_GLB_RST_ST", # Global reset status, defaut: 0x00000000
        0x0580:"CRU_SDMMC_CON0", # sdmmc control0, defaut: 0x00000004
        0x0584:"CRU_SDMMC_CON1", # sdmmc control1, defaut: 0x00000000
        0x0588:"CRU_SDIO0_CON0", # sdio0 control0, defaut: 0x00000004
        0x058c:"CRU_SDIO0_CON1", # sdio0 control1 , defaut: 0x00000000
    }
    _REG_DEFAULT={
       "CRU_LPLL_CON0":0x00000096,
        "CRU_LPLL_CON1":0x00001202,
        "CRU_LPLL_CON2":0x0000031f,
        "CRU_LPLL_CON3":0x00000008,
        "CRU_LPLL_CON4":0x00000007,
        "CRU_LPLL_CON5":0x00007f00,
        "CRU_BPLL_CON0":0x00000064,
        "CRU_BPLL_CON1":0x00001201,
        "CRU_BPLL_CON2":0x0000031f,
        "CRU_BPLL_CON3":0x00000008,
        "CRU_BPLL_CON4":0x00000007,
        "CRU_BPLL_CON5":0x00007f00,
        "CRU_DPLL_CON0":0x00000064,
        "CRU_DPLL_CON1":0x00001301,
        "CRU_DPLL_CON2":0x0000031f,
        "CRU_DPLL_CON3":0x00000008,
        "CRU_DPLL_CON4":0x00000007,
        "CRU_DPLL_CON5":0x00007f00,
        "CRU_CPLL_CON0":0x000000c0,
        "CRU_CPLL_CON1":0x00001302,
        "CRU_CPLL_CON2":0x0000031f,
        "CRU_CPLL_CON3":0x00000008,
        "CRU_CPLL_CON4":0x00000007,
        "CRU_CPLL_CON5":0x00007f00,
        "CRU_GPLL_CON0":0x000000c6,
        "CRU_GPLL_CON1":0x00002202,
        "CRU_GPLL_CON2":0x0000031f,
        "CRU_GPLL_CON3":0x00000008,
        "CRU_GPLL_CON4":0x00000007,
        "CRU_GPLL_CON5":0x00007f00,
        "CRU_NPLL_CON0":0x000000fa,
        "CRU_NPLL_CON1":0x00001203,
        "CRU_NPLL_CON2":0x0000031f,
        "CRU_NPLL_CON3":0x00000008,
        "CRU_NPLL_CON4":0x00000007,
        "CRU_NPLL_CON5":0x00007f00,
        "CRU_VPLL_CON0":0x000000c6,
        "CRU_VPLL_CON1":0x00001202,
        "CRU_VPLL_CON2":0x0000031f,
        "CRU_VPLL_CON3":0x00000008,
        "CRU_VPLL_CON4":0x00000007,
        "CRU_VPLL_CON5":0x00007f00,
        "CRU_CLKSEL_CON0":0x00000101,
        "CRU_CLKSEL_CON1":0x00000303,
        "CRU_CLKSEL_CON2":0x00000141,
        "CRU_CLKSEL_CON3":0x00006303,
        "CRU_CLKSEL_CON4":0x00000041,
        "CRU_CLKSEL_CON5":0x00008341,
        "CRU_CLKSEL_CON6":0x00000320,
        "CRU_CLKSEL_CON7":0x00000101,
        "CRU_CLKSEL_CON8":0x00000101,
        "CRU_CLKSEL_CON9":0x00004141,
        "CRU_CLKSEL_CON10":0x00000101,
        "CRU_CLKSEL_CON11":0x00000101,
        "CRU_CLKSEL_CON12":0x00000100,
        "CRU_CLKSEL_CON13":0x00000361,
        "CRU_CLKSEL_CON14":0x00003181,
        "CRU_CLKSEL_CON15":0x00000500,
        "CRU_CLKSEL_CON16":0x00000500,
        "CRU_CLKSEL_CON17":0x00000300,
        "CRU_CLKSEL_CON18":0x00004a87,
        "CRU_CLKSEL_CON19":0x00000100,
        "CRU_CLKSEL_CON20":0x00009303,
        "CRU_CLKSEL_CON21":0x00000003,
        "CRU_CLKSEL_CON22":0x00000400,
        "CRU_CLKSEL_CON23":0x00003181,
        "CRU_CLKSEL_CON24":0x00008103,
        "CRU_CLKSEL_CON25":0x00000183,
        "CRU_CLKSEL_CON26":0x00000103,
        "CRU_CLKSEL_CON27":0x000002dc,
        "CRU_CLKSEL_CON28":0x00000300,
        "CRU_CLKSEL_CON29":0x00000300,
        "CRU_CLKSEL_CON30":0x00000300,
        "CRU_CLKSEL_CON31":0x00000000,
        "CRU_CLKSEL_CON32":0x00006300,
        "CRU_CLKSEL_CON33":0x00000200,
        "CRU_CLKSEL_CON34":0x00000200,
        "CRU_CLKSEL_CON35":0x00000200,
        "CRU_CLKSEL_CON36":0x00000200,
        "CRU_CLKSEL_CON38":0x00003f3f,
        "CRU_CLKSEL_CON39":0x00000041,
        "CRU_CLKSEL_CON40":0x00000000,
        "CRU_CLKSEL_CON41":0x00000000,
        "CRU_CLKSEL_CON42":0x00000101,
        "CRU_CLKSEL_CON43":0x00000421,
        "CRU_CLKSEL_CON44":0x00000700,
        "CRU_CLKSEL_CON45":0x000002dc,
        "CRU_CLKSEL_CON46":0x00000004,
        "CRU_CLKSEL_CON47":0x00000102,
        "CRU_CLKSEL_CON48":0x00000102,
        "CRU_CLKSEL_CON49":0x00000001,
        "CRU_CLKSEL_CON50":0x00000003,
        "CRU_CLKSEL_CON51":0x00000005,
        "CRU_CLKSEL_CON52":0x00000005,
        "CRU_CLKSEL_CON53":0x00000101,
        "CRU_CLKSEL_CON54":0x00000101,
        "CRU_CLKSEL_CON55":0x00008181,
        "CRU_CLKSEL_CON56":0x00000320,
        "CRU_CLKSEL_CON57":0x00000005,
        "CRU_CLKSEL_CON58":0x0000071f,
        "CRU_CLKSEL_CON59":0x00000707,
        "CRU_CLKSEL_CON60":0x00000707,
        "CRU_CLKSEL_CON61":0x00000303,
        "CRU_CLKSEL_CON62":0x00000303,
        "CRU_CLKSEL_CON63":0x00000303,
        "CRU_CLKSEL_CON64":0x000000c5,
        "CRU_CLKSEL_CON65":0x000000c5,
        "CRU_CLKSEL_CON96":0x0bb8ea60,
        "CRU_CLKSEL_CON97":0x0bb8ea60,
        "CRU_CLKSEL_CON98":0x0bb8ea60,
        "CRU_CLKSEL_CON99":0x0bb8ea60,
        "CRU_CLKSEL_CON100":0x0bb8ea60,
        "CRU_CLKSEL_CON101":0x0bb8ea60,
        "CRU_CLKSEL_CON102":0x0bb8ea60,
        "CRU_CLKSEL_CON103":0x0bb8ea60,
        "CRU_CLKSEL_CON105":0x0bb8ea60,
        "CRU_CLKSEL_CON106":0x0bb8ea60,
        "CRU_CLKSEL_CON107":0x0bb8ea60,
        "CRU_CLKGATE_CON0":0x00000000,
        "CRU_CLKGATE_CON1":0x00000000,
        "CRU_CLKGATE_CON2":0x00000000,
        "CRU_CLKGATE_CON3":0x00000000,
        "CRU_CLKGATE_CON4":0x00000000,
        "CRU_CLKGATE_CON5":0x00000000,
        "CRU_CLKGATE_CON6":0x00000000,
        "CRU_CLKGATE_CON7":0x00000000,
        "CRU_CLKGATE_CON8":0x00000000,
        "CRU_CLKGATE_CON9":0x00000000,
        "CRU_CLKGATE_CON10":0x00000000,
        "CRU_CLKGATE_CON11":0x00000000,
        "CRU_CLKGATE_CON12":0x00000000,
        "CRU_CLKGATE_CON13":0x00000000,
        "CRU_CLKGATE_CON14":0x00000000,
        "CRU_CLKGATE_CON15":0x00000000,
        "CRU_CLKGATE_CON16":0x00000000,
        "CRU_CLKGATE_CON17":0x00000000,
        "CRU_CLKGATE_CON18":0x00000000,
        "CRU_CLKGATE_CON19":0x00000000,
        "CRU_CLKGATE_CON20":0x00000000,
        "CRU_CLKGATE_CON21":0x00000000,
        "CRU_CLKGATE_CON22":0x00000000,
        "CRU_CLKGATE_CON23":0x00000000,
        "CRU_CLKGATE_CON24":0x00000000,
        "CRU_CLKGATE_CON25":0x00000000,
        "CRU_CLKGATE_CON26":0x00000000,
        "CRU_CLKGATE_CON27":0x00000000,
        "CRU_CLKGATE_CON28":0x00000000,
        "CRU_CLKGATE_CON29":0x00000000,
        "CRU_CLKGATE_CON30":0x00000000,
        "CRU_CLKGATE_CON31":0x00000000,
        "CRU_CLKGATE_CON32":0x00000000,
        "CRU_CLKGATE_CON33":0x00000000,
        "CRU_CLKGATE_CON34":0x00000000,
        "CRU_SOFTRST_CON0":0x00000000,
        "CRU_SOFTRST_CON1":0x00000000,
        "CRU_SOFTRST_CON2":0x00000000,
        "CRU_SOFTRST_CON3":0x00000010,
        "CRU_SOFTRST_CON4":0x00000000,
        "CRU_SOFTRST_CON5":0x00000000,
        "CRU_SOFTRST_CON6":0x00000000,
        "CRU_SOFTRST_CON7":0x00000000,
        "CRU_SOFTRST_CON8":0x000000bc,
        "CRU_SOFTRST_CON9":0x00000000,
        "CRU_SOFTRST_CON10":0x00000000,
        "CRU_SOFTRST_CON11":0x00000014,
        "CRU_SOFTRST_CON12":0x00000000,
        "CRU_SOFTRST_CON13":0x00000000,
        "CRU_SOFTRST_CON14":0x00000000,
        "CRU_SOFTRST_CON15":0x00000000,
        "CRU_SOFTRST_CON16":0x00000000,
        "CRU_SOFTRST_CON17":0x00000000,
        "CRU_SOFTRST_CON18":0x00000000,
        "CRU_SOFTRST_CON19":0x00000000,
        "CRU_SOFTRST_CON20":0x00000000,
        "CRU_GLB_SRST_FST_VALUE":0x00000000,
        "CRU_GLB_SRST_SND_VALUE":0x00000000,
        "CRU_GLB_CNT_TH":0x00000000,
        "CRU_MISC_CON":0x00000000,
        "CRU_GLB_RST_CON":0x00000000,
        "CRU_GLB_RST_ST":0x00000000,
        "CRU_SDMMC_CON0":0x00000004,
        "CRU_SDMMC_CON1":0x00000000,
        "CRU_SDIO0_CON0":0x00000004,
        "CRU_SDIO0_CON1":0x00000000,
    }
    def __init__(self, **kwargs):
        super(RK_CRU,self).__init__(**kwargs)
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
        if reg=="CRU_DPLL_CON2":
            if p.isRead():
                p.set_int(self._regs[reg]|(1<<31))#PLL locked
            else:
                self._regs[reg]=p.to_int()|(1<<31)#PLL locked
        elif reg=="CRU_LPLL_CON2":
            if p.isRead():
                p.set_int(self._regs[reg]|(1<<31))#PLL locked
            else:
                self._regs[reg]=p.to_int()|(1<<31)#PLL locked
        elif reg=="CRU_BPLL_CON2":
            if p.isRead():
                p.set_int(self._regs[reg]|(1<<31))#PLL locked
            else:
                self._regs[reg]=p.to_int()|(1<<31)#PLL locked
        elif reg=="CRU_GPLL_CON2":
            if p.isRead():
                p.set_int(self._regs[reg]|(1<<31))#PLL locked
            else:
                self._regs[reg]=p.to_int()|(1<<31)#PLL locked
        elif reg=="CRU_CPLL_CON2":
            if p.isRead():
                p.set_int(self._regs[reg]|(1<<31))#PLL locked
            else:
                self._regs[reg]=p.to_int()|(1<<31)#PLL locked
        else:
            if p.isRead():
                p.set_int(self._regs[reg])
            else:
                self._regs[reg]=p.to_int()
        print(f"{str(self)}:{reg}:{p.RorW()}:0x{self._regs[reg]:x}-0x{p.to_int():x}")
        return True
            