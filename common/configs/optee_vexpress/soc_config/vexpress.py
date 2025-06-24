from m5.objects import *
from m5.options import *
from arm_main.abstract.soc_configs import SoC_Config,SoCCluster_Config
from optee_vexpress.soc_config.vexpress_config.workload import Vexpress_OpteeWorkload,Vexpress_SeWorkload
from arm_main.simple.mem_config import SimpleMemConfigurator
from optee_vexpress.soc_config.vexpress_config.cpu import *
from optee_vexpress.soc_config.vexpress_config.plat import VExpress_GEM5_Foundation_Platform
class Vexpress_Base_Config(SoC_Config):
    class Vexpress_Cluter_Config(SoCCluster_Config):
        slow_cpu_type=HPI
        fast_cpu_type=ArmAtomicSimpleCPU
        l1d_type=HPI_DCache
        l1i_type=HPI_ICache
        tlbd_type=HPI_WalkCacheI
        tlbi_type=HPI_WalkCacheD
        l2_type=HPI_L2
        mmu_type=ArmMMU
        pmu_type=ArmPMU
        pmu_ints=[]
        cpu_count=1
        cpu_clock="1.0GHz"
        cpu_voltage="1.0V"
        autolock_enabled=False
    clusters=[Vexpress_Cluter_Config]
    platform_class=VExpress_GEM5_Foundation_Platform
    fs_workload=Vexpress_OpteeWorkload
    se_workload=Vexpress_SeWorkload
    mem_config=SimpleMemConfigurator
    memory_mode="timing"
    def __init__(self, system, args) -> None:
        num_cores=args.num_cores
        self.clusters[0].cpu_count=num_cores
        self.clusters[0].pmu_ints=[i for i in range(92,92+num_cores)]
        super().__init__(system, args)

class Vexpress_HPI_Config(Vexpress_Base_Config):
    pass

class Vexpress_Atomic_Config(Vexpress_Base_Config):
    class Vexpress_Cluter_Config(Vexpress_Base_Config.Vexpress_Cluter_Config):
        slow_cpu_type=ArmAtomicSimpleCPU
        l1d_type=None
        l1i_type=None
        l2_type=None
        tlbd_type=None
        tlbi_type=None
    memory_mode="atomic"
    clusters=[Vexpress_Cluter_Config]

class Vexpress_Timing_Config(Vexpress_Base_Config):
    class Vexpress_Cluter_Config(Vexpress_Base_Config.Vexpress_Cluter_Config):
        slow_cpu_type=ArmTimingSimpleCPU
        l1d_type=None
        l1i_type=None
        l2_type=None
        tlbd_type=None
        tlbi_type=None
    clusters=[Vexpress_Cluter_Config]
class Vexpress_O3_Config(Vexpress_Base_Config):
    class Vexpress_Cluter_Config(Vexpress_Base_Config.Vexpress_Cluter_Config):
        slow_cpu_type=ArmO3CPU
        l1d_type=None
        l1i_type=None
        l2_type=None
        tlbd_type=None
        tlbi_type=None
    clusters=[Vexpress_Cluter_Config]


vexpress_soc_conf= {
    "default":Vexpress_HPI_Config,
    "slow": Vexpress_HPI_Config,
    "boot":Vexpress_Atomic_Config,
    "atomic" : Vexpress_Atomic_Config,
    #additionial config
    "timing" : Vexpress_Timing_Config,
    "hpi" : Vexpress_HPI_Config,
    "O3" : Vexpress_O3_Config
}
