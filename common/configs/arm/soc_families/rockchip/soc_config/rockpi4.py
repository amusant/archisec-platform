from arm.main.abstract.soc_configs import SoC_Config,SoCCluster_Config
from ..rk33xx.rk3399.misc import *
from ..rk33xx.rk3399.cache import *
from ..rk33xx.rk3399.cpu import *
from ..rk33xx.rk3399.a72 import *
from ..rk33xx.rk3399.a53 import *
from ..rk33xx.rk3399.plat import*
from ..rk33xx.rk3399.arm_pmu import *

from ..rockpi4.rk3399_workloads import *
from ..rockpi4.pi4_ddr4 import *

class Rockpi4_RK339_A72_Cluster(SoCCluster_Config):
    slow_cpu_type=RK3399_A72
    fast_cpu_type=RK3399_AXX_Atomic
    l1d_type=RK3399_A72_L1D
    l1i_type=RK3399_A72_L1I
    l2_type=RK3399_A72_L2
    tlbi_cache_type=None
    tlbd_cache_type=None
    mmu_type=RK3399_A72_MMU
    pmu_type=A72_PMU
    pmu_ints=[23]
    cpu_count=2
    cpu_clock_highest="1.8GHz"#highest operating point from DTB
    cpu_clock="1.5GHz"
    cpu_voltage="0.925V"
    autolock_enabled=True

class Rockpi4_RK339_A53_Cluster(SoCCluster_Config):
    slow_cpu_type=RK3399_A53
    fast_cpu_type=RK3399_AXX_Atomic
    l1d_type=RK3399_A53_L1D
    l1i_type=RK3399_A53_L1I
    l2_type=RK3399_A53_L2
    tlbi_cache_type=None
    tlbd_cache_type=None
    mmu_type=RK3399_A53_MMU
    pmu_type=A53_PMU
    pmu_ints=[23]
    cpu_count=4
    cpu_clock_highest="1.416GHz"#highest operating point from DTB
    cpu_clock="1.0GHz"
    cpu_voltage="0.925V"
    autolock_enabled=False

class Rockpi4_RK339_AtomicA53_Cluster(Rockpi4_RK339_A53_Cluster):
    slow_cpu_type=RK3399_A53_Atomic
    l1d_type=None
    l1i_type=None
    l2_type=None
    tlbi_cache_type=None
    tlbd_cache_type=None

class Rockpi4_RK339_TimingA53_Cluster(Rockpi4_RK339_A53_Cluster):
    slow_cpu_type=RK3399_A53_Timing

class Rockpi4_RK339_AtomicA72_Cluster(Rockpi4_RK339_A72_Cluster):
    slow_cpu_type=RK3399_A72_Atomic
    l1d_type=None
    l1i_type=None
    l2_type=None
    tlbi_cache_type=None
    tlbd_cache_type=None

class Rockpi4_RK339_TimingA72_Cluster(Rockpi4_RK339_A72_Cluster):
    slow_cpu_type=RK3399_A72_Timing


class Rockpi4_RK3399_SoC(SoC_Config):
    clusters=[Rockpi4_RK339_A53_Cluster,Rockpi4_RK339_A72_Cluster]
    platform_class=RK3399_Platform
    fs_workload=RkPi4FsWorkload
    se_workload=RkPi4SeWorkload
    mem_config=RKPI4_DRAM_config
    memory_mode="timing"
    cache_line_size=64

class Rockpi4_RK3399_A72_SoC(Rockpi4_RK3399_SoC):
    clusters=[Rockpi4_RK339_TimingA53_Cluster,Rockpi4_RK339_A72_Cluster]

class Rockpi4_RK3399_A72_LRU_SoC(Rockpi4_RK3399_SoC):
    class Rockpi4_RK339_A72LRU_Cluster(Rockpi4_RK339_A72_Cluster):
        l2_type=RK3399_A72_L2_LRU
    clusters=[Rockpi4_RK339_TimingA53_Cluster,Rockpi4_RK339_A72LRU_Cluster]

class Rockpi4_RK3399_A72_NOAUTOLOCK_SoC(Rockpi4_RK3399_SoC):
    class Rockpi4_RK339_A72NOAUTOLOCK_Cluster(Rockpi4_RK339_A72_Cluster):
        autolock_enabled=False
    clusters=[Rockpi4_RK339_TimingA53_Cluster,Rockpi4_RK339_A72NOAUTOLOCK_Cluster]
class Rockpi4_RK3399_A72NoL1_SoC(Rockpi4_RK3399_SoC):
    class Rockpi4_RK339_A72Nol1_Cluster(Rockpi4_RK339_A72_Cluster):
        l2_type=RK3399_A72_L2_NO_L1
        l1i_type=None
        l1d_type=None
    clusters=[Rockpi4_RK339_TimingA53_Cluster,Rockpi4_RK339_A72Nol1_Cluster]
class Rockpi4_RK3399_A53_SoC(Rockpi4_RK3399_SoC):
    clusters=[Rockpi4_RK339_A53_Cluster,Rockpi4_RK339_TimingA72_Cluster]

class Rockpi4_RK3399_Atomic_SoC(Rockpi4_RK3399_SoC):
    clusters=[Rockpi4_RK339_AtomicA53_Cluster,Rockpi4_RK339_AtomicA72_Cluster]
    memory_mode="atomic"

class Rockpi4_RK3399_Exp_SoC(Rockpi4_RK3399_SoC):
    class Rockpi4_RK339_A72Exp_Cluster(Rockpi4_RK339_A72_Cluster):
        slow_cpu_type=RK3399_A72_EXP
        fast_cpu_type=RK3399_AXX_Atomic
        l1d_type=RK3399_A72_EXP.RK3399_A72_L1D
        l1i_type=RK3399_A72_EXP.RK3399_A72_L1I
        l2_type=RK3399_A72_EXP.RK3399_A72_L2
        tlbi_cache_type=None
        tlbd_cache_type=None
        mmu_type=RK3399_A72_EXP.RK3399_A72_MMU_EXP
        pmu_type=RK3399_A72_EXP.A72_PMU_EXP
        pmu_ints=[53]
        cpu_count=2
        cpu_clock="1.5GHz"
        cpu_voltage="0.925V"
        autolock_enabled=True
    clusters=[Rockpi4_RK339_TimingA53_Cluster,Rockpi4_RK339_A72Exp_Cluster]

class Rockpi4_RK3399_Exp2_SoC(Rockpi4_RK3399_SoC):
    class Rockpi4_RK339_A72Exp2_Cluster(Rockpi4_RK339_A72_Cluster):
        slow_cpu_type=RK3399_A72_EXP2
        fast_cpu_type=RK3399_AXX_Atomic
        l1d_type=slow_cpu_type.RK3399_A72_L1D
        l1i_type=slow_cpu_type.RK3399_A72_L1I
        l2_type=slow_cpu_type.RK3399_A72_L2
        tlbi_cache_type=None
        tlbd_cache_type=None
        mmu_type=slow_cpu_type.RK3399_A72_MMU_EXP
        pmu_type=slow_cpu_type.A72_PMU_EXP
        pmu_ints=[53]
        cpu_count=2
        cpu_clock="1.5GHz"
        cpu_voltage="0.925V"
        autolock_enabled=True
    clusters=[Rockpi4_RK339_TimingA53_Cluster,Rockpi4_RK339_A72Exp2_Cluster]

rockpi4_soc_conf = {
    #necessary config for rockpi4 familly
    "default":Rockpi4_RK3399_SoC,
    "slow":Rockpi4_RK3399_SoC,
    "boot":Rockpi4_RK3399_Atomic_SoC,
    "atomic" : Rockpi4_RK3399_Atomic_SoC,   
    #additional config
    "a72" :Rockpi4_RK3399_A72_SoC,
    "a72_lru":Rockpi4_RK3399_A72_LRU_SoC,
    "a72_noautolock":Rockpi4_RK3399_A72_NOAUTOLOCK_SoC,
    "a72_nol1":Rockpi4_RK3399_A72NoL1_SoC,
    "a53" :Rockpi4_RK3399_A53_SoC,
    "exp":Rockpi4_RK3399_Exp_SoC,
    "exp2":Rockpi4_RK3399_Exp2_SoC,
}