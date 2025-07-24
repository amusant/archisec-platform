import m5
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
from m5.params import NULL
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big
from .a53_fupool import *
from .cpu import RK3399_CPUHelper,RK3399_AXX_Timing,RK3399_AXX_Atomic
class RK3399_A53_DTB(ArmTLB):
    #size is the number of entries
    size = 256

class RK3399_A53_ITB(ArmTLB):
    size = 256
    
class RK3399_A53_MMU(ArmMMU):
    #L2 TLB
    l2_shared = ArmTLB(entry_type="unified", size=512, partial_levels=["L2"])

    # L1 TLBs
    itb = RK3399_A53_ITB(entry_type="instruction", next_level=Parent.l2_shared)
    dtb = RK3399_A53_DTB(entry_type="data", next_level=Parent.l2_shared)
class RK3399_A53_Base():
    def midr(self):#0x4100d030(A53),0x4100d080(A72)
        return  0x4100d035

class RK3399_A53_FloatSimdFU(MinorFU):
    opClasses = minorMakeOpClassSet([
        'FloatAdd', 'FloatCmp', 'FloatCvt', 'FloatMult', 'FloatDiv',
        'FloatSqrt', 'FloatMisc', 'FloatMultAcc',
        'SimdAdd', 'SimdAddAcc', 'SimdAlu', 'SimdCmp', 'SimdCvt',
        'SimdMisc', 'SimdMult', 'SimdMultAcc', 'SimdShift', 'SimdShiftAcc',
        'SimdSqrt', 'SimdFloatAdd', 'SimdFloatAlu', 'SimdFloatCmp',
        'SimdFloatCvt', 'SimdFloatDiv', 'SimdFloatMisc', 'SimdFloatMult',
        'SimdFloatMultAcc', 'SimdFloatSqrt'])

    timings = [
        # VUZP and VZIP must be before VADDW/L
        CortexA53_VUZP_A32(), CortexA53_VZIP_A32(),
        CortexA53_VADD2H_A32(), CortexA53_VADDHN_A32(),
        CortexA53_VADDL_A32(), CortexA53_VADDW_A32(),
        CortexA53_VHADD_A32(), CortexA53_VPADAL_A32(),
        CortexA53_VPADDH_A32(), CortexA53_VPADDS_A32(),
        CortexA53_VPADDL_A32(), CortexA53_VRADDHN_A32(),
        CortexA53_VRHADD_A32(), CortexA53_VQADD_A32(),
        CortexA53_VANDQ_A32(), CortexA53_VBIC_A32(),
        CortexA53_VBIF_ETC_A32(), CortexA53_VACGE_A32(),
        CortexA53_VCEQ_A32(), CortexA53_VCEQI_A32(),
        CortexA53_VCEQII_A32(), CortexA53_VTST_A32(),
        CortexA53_VCLZ_A32(), CortexA53_VCNT_A32(),
        CortexA53_VEXT_A32(), CortexA53_VMAXI_A32(),
        CortexA53_VMAXS_A32(), CortexA53_VNEGI_A32(),
        CortexA53_VNEGF_A32(), CortexA53_VREVN_A32(),
        CortexA53_VQNEG_A32(), CortexA53_VSWP_A32(),
        CortexA53_VTRN_A32(), CortexA53_VPMAX_A32(),
        CortexA53_VPMAXF_A32(), CortexA53_VMOVN_A32(),
        CortexA53_VMRS_A1(),
        CortexA53_VMOV_immediate_A1(),
        CortexA53_VMOV_register_A2(),
        CortexA53_VQMOVN_A32(), CortexA53_VMOVL_A32(),
        CortexA53_VDIV32_A32(), CortexA53_VDIV64_A32(),
        CortexA53_VSQRT32_A32(), CortexA53_VSQRT64_A32(),
        CortexA53_VMULI_A32(),
        # Add before here
        CortexA53_FMADD_A64(),
        CortexA53_FMSUB_D_A64(),
        CortexA53_FMOV_A64(),
        CortexA53_ADD_SUB_vector_scalar_A64(),
        CortexA53_ADD_SUB_vector_vector_A64(),
        CortexA53_FDIV_scalar_32_A64(), CortexA53_FDIV_scalar_64_A64(),
        CortexA53_DefaultA64Vfp(),
        CortexA53_DefaultVfp()]

    opLat = 6

class RK3399_A53_FloatSimdMiscFU(MinorFU):
    opClasses = minorMakeOpClassSet(["SimdDiv",
    "SimdReduceAdd","SimdReduceAlu","SimdReduceCmp",
    "SimdFloatReduceAdd","SimdFloatReduceCmp",
    "SimdAes","SimdAesMix","SimdSha1Hash",
    "SimdSha1Hash2","SimdSha256Hash","SimdSha256Hash2",
    "SimdShaSigma2","SimdShaSigma3","SimdPredAlu"])
    opLat = 6
    
class RK3399_A53_IntFU(MinorFU):
    opClasses = minorMakeOpClassSet(['IntAlu',"Branch"])
    # IMPORTANT! Keep the order below, add new entries *at the head*
    timings = [
        CortexA53_SSAT_USAT_no_shift_A1(),
        CortexA53_SSAT_USAT_shift_A1(),
        CortexA53_SSAT16_USAT16_A1(),
        CortexA53_QADD_QSUB_A1(),
        CortexA53_QADD_QSUB_T1(),
        CortexA53_QADD_ETC_A1(),
        CortexA53_QASX_QSAX_UQASX_UQSAX_T1(),
        CortexA53_QADD_ETC_T1(),
        CortexA53_USUB_ETC_A1(),
        CortexA53_ADD_ETC_A1(),
        CortexA53_ADD_ETC_T1(),
        CortexA53_QDADD_QDSUB_A1(),
        CortexA53_QDADD_QDSUB_T1(),
        CortexA53_SASX_SHASX_UASX_UHASX_A1(),
        CortexA53_SHSAX_SSAX_UHSAX_USAX_A1(),
        CortexA53_SXTB_SXTB16_SXTH_UXTB_UXTB16_UXTH_A1(),

        # Must be after CortexA53_SXTB_SXTB16_SXTH_UXTB_UXTB16_UXTH_A1
        CortexA53_SXTAB_SXTAB16_SXTAH_UXTAB_UXTAB16_UXTAH_A1(),

        CortexA53_SXTAB_T1(),
        CortexA53_SXTAB16_T1(),
        CortexA53_SXTAH_T1(),
        CortexA53_SXTB_T2(),
        CortexA53_SXTB16_T1(),
        CortexA53_SXTH_T2(),

        CortexA53_PKH_A1(),
        CortexA53_PKH_T1(),
        CortexA53_SBFX_UBFX_A1(),
        CortexA53_SEL_A1(),
        CortexA53_RBIT_A1(),
        CortexA53_REV_REV16_A1(),
        CortexA53_REVSH_A1(),
        CortexA53_USAD8_USADA8_A1(),
        CortexA53_BFI_A1(),
        CortexA53_BFI_T1(),

        CortexA53_CMN_register_A1(),
        CortexA53_CMN_immediate_A1(),
        CortexA53_CMP_register_A1(),
        CortexA53_CMP_immediate_A1(),

        CortexA53_DataProcessingNoShift(),
        CortexA53_DataProcessingMovShiftr(),
        CortexA53_DataProcessingMayShift(),

        CortexA53_Cxxx_A64(),

        CortexA53_DefaultA64Int(),
        CortexA53_DefaultInt()]
    opLat = 3

class RK3399_A53_Int2FU(MinorFU):
    opClasses = minorMakeOpClassSet(['IntAlu'])
    # IMPORTANT! Keep the order below, add new entries *at the head*
    timings = [
        CortexA53_SSAT_USAT_no_shift_A1(),
        CortexA53_SSAT_USAT_shift_A1(),
        CortexA53_SSAT16_USAT16_A1(),
        CortexA53_QADD_QSUB_A1(),
        CortexA53_QADD_QSUB_T1(),
        CortexA53_QADD_ETC_A1(),
        CortexA53_QASX_QSAX_UQASX_UQSAX_T1(),
        CortexA53_QADD_ETC_T1(),
        CortexA53_USUB_ETC_A1(),
        CortexA53_ADD_ETC_A1(),
        CortexA53_ADD_ETC_T1(),
        CortexA53_QDADD_QDSUB_A1(),
        CortexA53_QDADD_QDSUB_T1(),
        CortexA53_SASX_SHASX_UASX_UHASX_A1(),
        CortexA53_SHSAX_SSAX_UHSAX_USAX_A1(),
        CortexA53_SXTB_SXTB16_SXTH_UXTB_UXTB16_UXTH_A1(),

        # Must be after CortexA53_SXTB_SXTB16_SXTH_UXTB_UXTB16_UXTH_A1
        CortexA53_SXTAB_SXTAB16_SXTAH_UXTAB_UXTAB16_UXTAH_A1(),

        CortexA53_SXTAB_T1(),
        CortexA53_SXTAB16_T1(),
        CortexA53_SXTAH_T1(),
        CortexA53_SXTB_T2(),
        CortexA53_SXTB16_T1(),
        CortexA53_SXTH_T2(),

        CortexA53_PKH_A1(),
        CortexA53_PKH_T1(),
        CortexA53_SBFX_UBFX_A1(),
        CortexA53_SEL_A1_Suppress(),
        CortexA53_RBIT_A1(),
        CortexA53_REV_REV16_A1(),
        CortexA53_REVSH_A1(),
        CortexA53_USAD8_USADA8_A1_Suppress(),
        CortexA53_BFI_A1(),
        CortexA53_BFI_T1(),

        CortexA53_CMN_register_A1(), # Need to check for shift
        CortexA53_CMN_immediate_A1(),
        CortexA53_CMP_register_A1(), # Need to check for shift
        CortexA53_CMP_immediate_A1(),

        CortexA53_DataProcessingNoShift(),
        CortexA53_DataProcessingAllowShifti(),
        # CortexA53_DataProcessingAllowMovShiftr(),

        # Data processing ops that match SuppressShift but are *not*
        # to be suppressed here
        CortexA53_CLZ_A1(),
        CortexA53_CLZ_T1(),
        CortexA53_DataProcessingSuppressShift(),
        # Can you dual issue a branch?
        # CortexA53_DataProcessingSuppressBranch(),
        CortexA53_Cxxx_A64(),

        CortexA53_DefaultA64Int(),
        CortexA53_DefaultInt()]
    opLat = 3

class RK3399_A53_IntMulFU(MinorFU):
    opClasses = minorMakeOpClassSet(['IntMult'])
    timings = [
        CortexA53_MLA_A1(), CortexA53_MLA_T1(),
        CortexA53_MLS_A1(), CortexA53_MLS_T1(),
        CortexA53_SMLABB_A1(), CortexA53_SMLABB_T1(),
        CortexA53_SMLAWB_A1(), CortexA53_SMLAWB_T1(),
        CortexA53_SMLAD_A1(), CortexA53_SMLAD_T1(),
        CortexA53_SMMUL_A1(), CortexA53_SMMUL_T1(),
        # SMMUL_A1 must be before SMMLA_A1
        CortexA53_SMMLA_A1(), CortexA53_SMMLA_T1(),
        CortexA53_SMMLS_A1(), CortexA53_SMMLS_T1(),
        CortexA53_UMAAL_A1(), CortexA53_UMAAL_T1(),

        CortexA53_MADD_A64(),
        CortexA53_DefaultA64Mul(),
        CortexA53_DefaultMul()]
    opLat = 3
    cantForwardFromFUIndices = [0, 1, 5] # Int1, Int2, Mem

class RK3399_A53_IntDivFU(MinorFU):
    opClasses = minorMakeOpClassSet(['IntDiv'])
    timings = [CortexA53_SDIV_A1(), CortexA53_UDIV_A1(),
        CortexA53_SDIV_A64()]
    issueLat = 3
    opLat = 3

class RK3399_A53_MemFU(MinorFU):
    opClasses = minorMakeOpClassSet(['MemRead', 'MemWrite', 'FloatMemRead',
                                     'FloatMemWrite'])
    timings = [CortexA53_DefaultMem(), CortexA53_DefaultMem64()]
    opLat = 1
    cantForwardFromFUIndices = [5] # Mem (this FU)

class RK3399_A53_MiscFU(MinorFU):
    opClasses = minorMakeOpClassSet(['MiscReg','IprAccess', 'InstPrefetch',"IntAlu","InstBarrier","MemBarrier"])
    opLat = 1

class RK3399_A53_FUPool(MinorFUPool):
    funcUnits = [
        RK3399_A53_IntFU(), # 0
        RK3399_A53_Int2FU(), # 1
        RK3399_A53_IntMulFU(), # 2
        RK3399_A53_IntDivFU(), # 3
        RK3399_A53_FloatSimdFU(), # 4
        RK3399_A53_MemFU(), # 5
        RK3399_A53_MiscFU(), # 6
        RK3399_A53_FloatSimdMiscFU() #7
        ]

class RK3399_A53_MinorBase(ArmMinorCPU,RK3399_A53_Base,):
    _cached_ports = ["icache_port", "dcache_port"]
    pass
class RK3399_A53(RK3399_A53_MinorBase,RK3399_CPUHelper):
    # Inherit the doc string from the module to avoid repeating it
    # here.
    threadPolicy = "SingleThreaded"
    __doc__ = __doc__

    fetch1LineSnapWidth = 0
    fetch1LineWidth = 0
    fetch1FetchLimit = 1
    fetch1ToFetch2ForwardDelay = 1
    fetch1ToFetch2BackwardDelay = 1

    fetch2InputBufferSize = 2
    fetch2ToDecodeForwardDelay = 1
    fetch2CycleInput = True

    decodeInputBufferSize = 3
    decodeToExecuteForwardDelay = 1
    decodeInputWidth = 2
    decodeCycleInput = True

    executeInputWidth = 2
    executeCycleInput = True
    executeIssueLimit = 2

    # Only allow one ld/st to be issued but the second ld/st FU allows
    # back-to-back loads
    executeMemoryIssueLimit = 1

    executeCommitLimit = 2
    executeMemoryCommitLimit = 1
    executeInputBufferSize = 7

    executeMaxAccessesInMemory = 3

    executeLSQMaxStoreBufferStoresPerCycle = 2
    executeLSQRequestsQueueSize = 1
    executeLSQTransfersQueueSize = 3
    executeLSQStoreBufferSize = 5
    executeBranchDelay = 1
    executeFuncUnits = RK3399_A53_FUPool()
    executeSetTraceTimeOnCommit = True
    executeSetTraceTimeOnIssue = False

    executeAllowEarlyMemoryIssue = True

    enableIdling = False

    branchPred = CortexA53.CortexA53_BP()
    
    mmu= RK3399_A53_MMU()
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)
class RK3399_A53_Atomic(RK3399_AXX_Atomic,RK3399_A53_Base):
     mmu=RK3399_A53_MMU()

class RK3399_A53_Timing(RK3399_AXX_Timing,RK3399_A53_Base):
    mmu=RK3399_A53_MMU()