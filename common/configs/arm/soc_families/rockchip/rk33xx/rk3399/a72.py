import m5
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
from m5.params import NULL
from common.cores.arm import ex5_big
from .cpu import RK3399_CPUHelper,RK3399_AXX_Atomic,RK3399_AXX_Timing
from .cache import RK3399_A72_L1,RK3399_A72_L2,RK3399_A72_L1I,RK3399_A72_L1D

#A72
class RK3399_A72_DTB(ArmTLB):
    #size is the number of entries
    size = 32
class RK3399_A72_ITB(ArmTLB):
    size = 48
    
class RK3399_A72_MMU(ArmMMU):
    #L2 TLB
    l2_shared = ArmTLB(entry_type="unified", size=1024, partial_levels=["L2"])

    # L1 TLBs
    itb = RK3399_A72_ITB(entry_type="instruction", next_level=Parent.l2_shared)
    dtb = RK3399_A72_DTB(entry_type="data", next_level=Parent.l2_shared)

def A72_Simple_Int(lat,_count):
    class _A72_Simple_Int(FUDesc):
        opList = [OpDesc(opClass="IntAlu", opLat=lat,pipelined=True)]
        count = _count
    return _A72_Simple_Int
def A72_Branch_Op(lat,_count):
    class _A72_Branch_Op(FUDesc):
        opList = [OpDesc(opClass="Branch", opLat=lat,pipelined=False)]
        count = _count
    return _A72_Branch_Op
def A72_System_Reg(latMisc=4,lat2=2,_count=1):
    class _A72_System_Reg(FUDesc):
        opList = [
            OpDesc(opClass="MiscReg", opLat=latMisc, pipelined=True),
            OpDesc(opClass="IprAccess", opLat=lat2, pipelined=True),
        ]
        count = _count
    return _A72_System_Reg

# Complex ALU instructions have a variable latencies
def A72_Complex_Int(mulLat=4,divLat=12,opCount=1):
    class _A72_Complex_Int(FUDesc):
        opList = [
            OpDesc(opClass="IntMult", opLat=mulLat, pipelined=True),
            OpDesc(opClass="IntDiv", opLat=divLat, pipelined=False),

        ]
        count = opCount
    return _A72_Complex_Int


# Floating point and SIMD instructions
class A72_FP(FUDesc):
    opList = [
        OpDesc(opClass="SimdAdd", opLat=3),
        OpDesc(opClass="SimdAddAcc", opLat=4),
        OpDesc(opClass="SimdAlu", opLat=4),
        OpDesc(opClass="SimdCmp", opLat=4),
        OpDesc(opClass="SimdCvt", opLat=3),
        OpDesc(opClass="SimdMisc", opLat=3),
        OpDesc(opClass="SimdMult", opLat=6),
        OpDesc(opClass="SimdMultAcc", opLat=5),
        OpDesc(opClass="SimdShift", opLat=3),
        OpDesc(opClass="SimdShiftAcc", opLat=3),
        OpDesc(opClass="SimdSqrt", opLat=9),
        OpDesc(opClass="SimdFloatAdd", opLat=6),
        OpDesc(opClass="SimdFloatAlu", opLat=5),
        OpDesc(opClass="SimdFloatCmp", opLat=3),
        OpDesc(opClass="SimdFloatCvt", opLat=3),
        OpDesc(opClass="SimdFloatDiv", opLat=21),
        OpDesc(opClass="SimdFloatMisc", opLat=3),
        OpDesc(opClass="SimdFloatMult", opLat=6),
        OpDesc(opClass="SimdFloatMultAcc", opLat=1),
        OpDesc(opClass="SimdFloatSqrt", opLat=9),
        OpDesc(opClass="FloatAdd", opLat=6),
        OpDesc(opClass="FloatCmp", opLat=5),
        OpDesc(opClass="FloatCvt", opLat=5),
        OpDesc(opClass="FloatDiv", opLat=12, pipelined=False),
        OpDesc(opClass="FloatSqrt", opLat=33, pipelined=False),
        OpDesc(opClass="FloatMult", opLat=8),
    ]
    count = 2


# Load/Store Units
def A72_Load(lat=4,_count=1):
    class _A72_Load(FUDesc):
        opList = [OpDesc(opClass="MemRead", opLat=lat,pipelined=True)]
        count = _count
    return _A72_Load


def A72_Store(lat=4,_count=1):
    class _A72_Store(FUDesc):
        opList = [OpDesc(opClass="MemWrite", opLat=lat, pipelined=True)]
        count = _count
    return _A72_Store

def A72_Barrier(instlat=1,memlat=1,_count=1):
    class _A72_Barrier(FUDesc):
        opList = [
            OpDesc(opClass="InstBarrier", opLat=instlat, pipelined=False),
            OpDesc(opClass="MemBarrier", opLat=memlat, pipelined=False)
       ]
        count = _count
    return _A72_Barrier

# Functional Units for this CPU
class A72_FUP(FUPool):
    FUList = [
        A72_Simple_Int(1,2)(),
        A72_Complex_Int()(),
        A72_Load()(),
        A72_Store()(),
        A72_FP(),
        A72_System_Reg()(),
        A72_Barrier()(),
        A72_Branch_Op(1,1)()
    ]


#activity = Param.Unsigned(0, "Initial count")#
#cacheStorePorts = Param.Unsigned(
#    200, "Cache Ports. " "Constrains stores only."
#)
#cacheLoadPorts = Param.Unsigned(
#    200, "Cache Ports. " "Constrains loads only."
#)#
#decodeToFetchDelay = Param.Cycles(1, "Decode to fetch delay")
#renameToFetchDelay = Param.Cycles(1, "Rename to fetch delay")
#iewToFetchDelay = Param.Cycles(
#    1, "Issue/Execute/Writeback to fetch " "delay"
#)
#commitToFetchDelay = Param.Cycles(1, "Commit to fetch delay")
#fetchWidth = Param.Unsigned(8, "Fetch width")
#fetchBufferSize = Param.Unsigned(64, "Fetch buffer size in bytes")
#fetchQueueSize = Param.Unsigned(
#    32, "Fetch queue size in micro-ops " "per-thread"
#)#
#renameToDecodeDelay = Param.Cycles(1, "Rename to decode delay")
#iewToDecodeDelay = Param.Cycles(
#    1, "Issue/Execute/Writeback to decode " "delay"
#)
#commitToDecodeDelay = Param.Cycles(1, "Commit to decode delay")
#fetchToDecodeDelay = Param.Cycles(1, "Fetch to decode delay")
#decodeWidth = Param.Unsigned(8, "Decode width")#
#iewToRenameDelay = Param.Cycles(
#    1, "Issue/Execute/Writeback to rename " "delay"
#)
#commitToRenameDelay = Param.Cycles(1, "Commit to rename delay")
#decodeToRenameDelay = Param.Cycles(1, "Decode to rename delay")
#renameWidth = Param.Unsigned(8, "Rename width")#
#commitToIEWDelay = Param.Cycles(
#    1, "Commit to " "Issue/Execute/Writeback delay"
#)
#renameToIEWDelay = Param.Cycles(
#    2, "Rename to " "Issue/Execute/Writeback delay"
#)
#issueToExecuteDelay = Param.Cycles(
#    1, "Issue to execute delay (internal " "to the IEW stage)"
#)
#dispatchWidth = Param.Unsigned(8, "Dispatch width")
#issueWidth = Param.Unsigned(8, "Issue width")
#wbWidth = Param.Unsigned(8, "Writeback width")
#fuPool = Param.FUPool(DefaultFUPool(), "Functional Unit pool")#
#iewToCommitDelay = Param.Cycles(
#    1, "Issue/Execute/Writeback to commit " "delay"
#)
#renameToROBDelay = Param.Cycles(1, "Rename to reorder buffer delay")
#commitWidth = Param.Unsigned(8, "Commit width")
#squashWidth = Param.Unsigned(8, "Squash width")
#trapLatency = Param.Cycles(13, "Trap latency")
#fetchTrapLatency = Param.Cycles(1, "Fetch trap latency")#
#backComSize = Param.Unsigned(
#    5, "Time buffer size for backwards communication"
#)
#forwardComSize = Param.Unsigned(
#    5, "Time buffer size for forward communication"
#)#
#LQEntries = Param.Unsigned(32, "Number of load queue entries")
#SQEntries = Param.Unsigned(32, "Number of store queue entries")
#LSQDepCheckShift = Param.Unsigned(
#    4, "Number of places to shift addr before check"
#)
#LSQCheckLoads = Param.Bool(
#    True,
#    "Should dependency violations be checked for "
#    "loads & stores or just stores",
#)
#store_set_clear_period = Param.Unsigned(
#    250000,
#    "Number of load/store insts before the dep predictor "
#    "should be invalidated",
#)
#LFSTSize = Param.Unsigned(1024, "Last fetched store table size")
#SSITSize = Param.Unsigned(1024, "Store set ID table size")#
#numRobs = Param.Unsigned(1, "Number of Reorder Buffers")#
#numPhysIntRegs = Param.Unsigned(
#    256, "Number of physical integer registers"
#)
#numPhysFloatRegs = Param.Unsigned(
#    256, "Number of physical floating point " "registers"
#)
#numPhysVecRegs = Param.Unsigned(
#    256, "Number of physical vector " "registers"
#)
#numPhysVecPredRegs = Param.Unsigned(
#    32, "Number of physical predicate " "registers"
#)
## most ISAs don't use condition-code regs, so default is 0
#numPhysCCRegs = Param.Unsigned(0, "Number of physical cc registers")
#numIQEntries = Param.Unsigned(64, "Number of instruction queue entries")
#numROBEntries = Param.Unsigned(192, "Number of reorder buffer entries")#
#smtNumFetchingThreads = Param.Unsigned(1, "SMT Number of Fetching Threads")
#smtFetchPolicy = Param.SMTFetchPolicy("RoundRobin", "SMT Fetch policy")
#smtLSQPolicy = Param.SMTQueuePolicy(
#    "Partitioned", "SMT LSQ Sharing Policy"
#)
#smtLSQThreshold = Param.Int(100, "SMT LSQ Threshold Sharing Parameter")
#smtIQPolicy = Param.SMTQueuePolicy("Partitioned", "SMT IQ Sharing Policy")
#smtIQThreshold = Param.Int(100, "SMT IQ Threshold Sharing Parameter")
#smtROBPolicy = Param.SMTQueuePolicy(
#    "Partitioned", "SMT ROB Sharing Policy"
#)
#smtROBThreshold = Param.Int(100, "SMT ROB Threshold Sharing Parameter")
#smtCommitPolicy = Param.CommitPolicy("RoundRobin", "SMT Commit Policy")#
#branchPred = Param.BranchPredictor(
#    TournamentBP(numThreads=Parent.numThreads), "Branch Predictor"
#)
#needsTSO = Param.Bool(False, "Enable TSO Memory model")
#http://sandsoftwaresound.net/arm-cortex-a72-execution-and-load-store/
#http://sandsoftwaresound.net/arm-cortex-a72-fetch-and-branch-processing/
class RK3399_A72_Base():
    def midr(self):
        return 0x4100d080


class RK3399_A72_O3Base(ArmO3CPU,RK3399_A72_Base):
    _cached_ports = ["icache_port", "dcache_port"]
    pass
class RK3399_A72_indirectBP(SimpleIndirectPredictor):
    #indirectHashGHR = Param.Bool(True, "Hash branch predictor GHR")
    #indirectHashTargets = Param.Bool(True, "Hash path history targets")
    #indirectSets = Param.Unsigned(256, "Cache sets for indirect predictor")
    #indirectWays = Param.Unsigned(2, "Ways for indirect predictor")
    #indirectTagSize = Param.Unsigned(16, "Indirect target cache tag bits")
    #indirectPathLength = Param.Unsigned(
    #    3, "Previous indirect targets to use for path history"
    #)
    #indirectGHRBits = Param.Unsigned(13, "Indirect GHR number of bits")
    #instShiftAmt = Param.Unsigned(2, "Number of bits to shift instructions by")
    indirectHashGHR=True
    indirectHashTargets=True
    indirectSets=256
    indirectWays=4
    indirectTagSize=16
    indirectPathLength=3
    indirectGHRBits=13
    instShiftAmt=2

class RK3399_A72_mainBP(BiModeBP):
    globalPredictorSize = 4096
    globalCtrBits = 2
    choicePredictorSize = 1024
    choiceCtrBits = 3
    BTBEntries = 4096
    BTBTagSize = 18
    RASSize = 48
    instShiftAmt = 2
  
    
    
class RK3399_A72(RK3399_A72_O3Base,RK3399_CPUHelper):
    LQEntries = 1
    SQEntries = 1
    LSQDepCheckShift = 0
    LFSTSize = 1024
    SSITSize = 1024
    
    #Most of this cases are related to reversing wrong branch effect
    decodeToFetchDelay = 1
    renameToFetchDelay = 1
    iewToFetchDelay = 1
    commitToFetchDelay = 1
    
    renameToDecodeDelay = 1
    iewToDecodeDelay = 1
    commitToDecodeDelay = 1
    
    iewToRenameDelay = 1
    commitToRenameDelay = 1
    
    
    #10 stage from fetch to dispatch
    #Dispatch : 2 stage (rename to IEW)
    renameToIEWDelay = 1
    issueToExecuteDelay = 1
    
    decodeToRenameDelay = 3
    renameToROBDelay = 1
    fetchToDecodeDelay = 5
    
    iewToCommitDelay = 1
    commitToIEWDelay = 1
    
    
    #128 bit fetch width (not anymore)
    fetchWidth = 4 
    fetchBufferSize = 16
    
    decodeWidth = 4

    renameWidth = 4

    dispatchWidth = 5
    issueWidth = 4
    wbWidth = 4
    fuPool = A72_FUP()

    commitWidth = 4
    squashWidth = 4
    trapLatency = 15
    backComSize = 5
    forwardComSize = 5
    numPhysIntRegs = 90
    numPhysFloatRegs = 256
    numIQEntries = 128#128 OP in flight
    numROBEntries = 128#

    branchPred = RK3399_A72_mainBP()
    
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)

class RK3399_A72_EXP(RK3399_A72_O3Base,RK3399_CPUHelper):

    class RK3399_A72_L2(RK3399_A72_L2):
        tag_latency = 5#15
        data_latency = 5#15
        response_latency =2#15
        mshrs = 2
        tgts_per_mshr = 1
        write_buffers = 1
        prefetch_on_access = True
        wb_invalidate_above = False
    class RK3399_A72_L1I(RK3399_A72_L1I):
        size = '48kB'
        assoc = 3
        mshrs = 1
        tgts_per_mshr = 1
        tag_latency = 1#2
        data_latency =1#2
        response_latency = 0#2
        is_read_only = True
    class RK3399_A72_L1D(RK3399_A72_L1D):
        size = '32kB'
        tag_latency = 1#2
        data_latency =1#2
        response_latency =0#2
        assoc = 2
        tgts_per_mshr = 1
        mshrs = 1
        write_buffers = 1
    class A72_PMU_EXP(ArmPMU):
        pmccntr_correction_factor=1
        pmccntr_correction_divider=1
    class RK3399_A72_MMU_EXP(RK3399_A72_MMU):
        class RK3399_A72EXP_TLBL2(ArmTLB):
            size=4096
        class RK3399_A72EXP_DTB(ArmTLB):
            #size is the number of entries
            size = 32
        class RK3399_A72EXP_ITB(ArmTLB):
            size = 48
        class RK3399_A72EXP_ITBWalker(ArmTableWalker):
            num_squash_per_cycle=16
        class RK3399_A72EXP_DTBWalker(ArmTableWalker):
            num_squash_per_cycle=16
        class RK3399_A72EXP_ITBWalkerS2(ArmStage2TableWalker):
            num_squash_per_cycle=16
        class RK3399_A72EXP_DTBWalkerS2(ArmStage2TableWalker):
            num_squash_per_cycle=16
        l2_shared = RK3399_A72EXP_TLBL2(entry_type="unified", partial_levels=["L2"])
        # L1 TLBs
        itb = RK3399_A72EXP_ITB(entry_type="instruction", next_level=Parent.l2_shared)
        dtb = RK3399_A72EXP_DTB(entry_type="data", next_level=Parent.l2_shared)
        stage2_itb=RK3399_A72EXP_ITB(entry_type="instruction", next_level=Parent.l2_shared)
        stage2_dtb=RK3399_A72EXP_DTB(entry_type="data", next_level=Parent.l2_shared)
        #walkers
        itb_walker=RK3399_A72EXP_ITBWalker()
        dtb_walker=RK3399_A72EXP_DTBWalker()
        stage2_itb_walker = RK3399_A72EXP_ITBWalkerS2()
        stage2_dtb_walker = RK3399_A72EXP_DTBWalkerS2()
        


    #Most of this cases are related to reversing wrong branch effect
    decodeToFetchDelay = 1
    renameToFetchDelay = 5#5
    iewToFetchDelay = 5#5
    commitToFetchDelay = 1
    
    renameToDecodeDelay = 1
    iewToDecodeDelay = 3#3
    commitToDecodeDelay = 3#3
    
    iewToRenameDelay =1#reverse -> 1
    commitToRenameDelay = 2#2
    
    #The Cortex-A72 pipeline has 15 stages.
    # [On-line sources disagree on the length; some sources claim 14 stages.] 
    # The front-end stages are:
    #Fetch (5 stages)
    #Decode (3 stages)
    #Rename (1 stage)
    #Dispatch (2 stages) 
    #
    #The back-end pipeline stages are:
    #
    #Execute (1 to 6 stages depending upon unit)
    #Write-back/retirement (2 stages) 
    
    #10 stage from fetch to dispatch
    #Dispatch : 2 stage (rename to IEW)

    
    decodeToRenameDelay = 3
    renameToROBDelay = 1
    fetchToDecodeDelay = 5
    
    iewToCommitDelay = 1
    commitToIEWDelay = 1
    
    renameToIEWDelay = 2
    issueToExecuteDelay = 1
    
    #128 bit fetch width (not anymore)
    # The width of fetch in instructions. */
    #port -> buffer <=width=> fetchqueue
    fetchBufferSize = 16 #byte
    fetchWidth = 4 # 16 byte > 4 inst
    fetchQueueSize=4 #in inst
    
    # 3 ARMv8 instructions --> 3 macro-ops --> 5 micro-ops 
    #       Decode              Rename          Dispatch 
    decodeWidth = 3

    renameWidth = 3

    dispatchWidth = 10
    #    One micro-op using the Branch pipeline
    #Up to two micro-ops using the Integer pipelines
    #Up to two micro-ops using the Multi-cycle pipeline
    #One micro-op using the F0 pipeline
    #One micro-op using the F1 pipeline
    #Up to two micro-ops using the Load or Store pipeline 
    ##8 issue queue
    issueWidth = 10
    wbWidth = 10


    commitWidth = 1#8?
    squashWidth = 1
    trapLatency = 0
    fetchTrapLatency=0
    backComSize = 32
    forwardComSize = 32
    numPhysIntRegs = 64
    numPhysFloatRegs = 64

    numIQEntries = 32#128 OP in flight
    numROBEntries = 32#128 ROB which connect to 8 per schedule queue
    
    #operator
    LQEntries = 1
    SQEntries = 1
    LSQDepCheckShift = 0
    LFSTSize = 2048
    SSITSize = 2048
    class A72_FUP_EXP(FUPool):
        FUList = [
            A72_Simple_Int(1,2)(),
            A72_Complex_Int(1,12,1)(),
            A72_Load(1,1)(),
            A72_Store(1,1)(),
            A72_FP(),#count2
            A72_System_Reg(1,1,1)(),
            A72_Barrier(17,17,1)(),
            A72_Branch_Op(1,1)()
        ]


    fuPool = A72_FUP_EXP()

    class RK3399_A72_mainBP2_EXP(BiModeBP):
        class RK3399_A72_indirectBP_EXP(SimpleIndirectPredictor):
            #indirectHashGHR = Param.Bool(True, "Hash branch predictor GHR")
            #indirectHashTargets = Param.Bool(True, "Hash path history targets")
            #indirectSets = Param.Unsigned(256, "Cache sets for indirect predictor")
            #indirectWays = Param.Unsigned(2, "Ways for indirect predictor")
            #indirectTagSize = Param.Unsigned(16, "Indirect target cache tag bits")
            #indirectPathLength = Param.Unsigned(
            #    3, "Previous indirect targets to use for path history"
            #)
            #indirectGHRBits = Param.Unsigned(13, "Indirect GHR number of bits")
            #instShiftAmt = Param.Unsigned(2, "Number of bits to shift instructions by")
            indirectHashGHR=True
            indirectHashTargets=True
            indirectSets=256
            indirectWays=8
            indirectTagSize=15
            indirectPathLength=3
            indirectGHRBits=11
            instShiftAmt=2
        globalPredictorSize = 4096
        globalCtrBits = 4
        choicePredictorSize = 4096
        choiceCtrBits = 6
        BTBEntries = 4096
        BTBTagSize = 10
        RASSize = 256
        instShiftAmt = 2
        indirectBranchPred=RK3399_A72_indirectBP_EXP()
    class RK3399_A72_mainBP_EXP(LocalBP):
        class RK3399_A72_indirectBP_EXP(SimpleIndirectPredictor):
            #indirectHashGHR = Param.Bool(True, "Hash branch predictor GHR")
            #indirectHashTargets = Param.Bool(True, "Hash path history targets")
            #indirectSets = Param.Unsigned(256, "Cache sets for indirect predictor")
            #indirectWays = Param.Unsigned(2, "Ways for indirect predictor")
            #indirectTagSize = Param.Unsigned(16, "Indirect target cache tag bits")
            #indirectPathLength = Param.Unsigned(
            #    3, "Previous indirect targets to use for path history"
            #)
            #indirectGHRBits = Param.Unsigned(13, "Indirect GHR number of bits")
            #instShiftAmt = Param.Unsigned(2, "Number of bits to shift instructions by")
            indirectHashGHR=True
            indirectHashTargets=True
            indirectSets=64
            indirectWays=4
            indirectTagSize=15
            indirectPathLength=1
            indirectGHRBits=11
            instShiftAmt=2
        #source: https://sandsoftwaresound.net/arm-cortex-a72-fetch-and-branch-processing/
        #numThreads = Param.Unsigned(Parent.numThreads, "Number of threads")
        #BTBEntries = Param.Unsigned(4096, "Number of BTB entries")
        #BTBTagSize = Param.Unsigned(16, "Size of the BTB tags, in bits")
        #RASSize = Param.Unsigned(16, "RAS size") return adress stack
        #instShiftAmt = Param.Unsigned(2, "Number of bits to shift instructions by")

        #LocalBP:
        #localPredictorSize = Param.Unsigned(2048, "Size of local predictor")
        #localCtrBits = Param.Unsigned(2, "Bits per counter")

        localPredictorSize = 8192
        localCtrBits = 8
        #choicePredictorSize = 1024
        #choiceCtrBits = 3
        BTBEntries = 512
        BTBTagSize = 14
        RASSize = 63
        instShiftAmt = 2
        indirectBranchPred=RK3399_A72_indirectBP_EXP()

    branchPred = RK3399_A72_mainBP_EXP()

    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)

class RK3399_A72_EXP2(RK3399_A72_EXP):
    branchPred = RK3399_A72_EXP.RK3399_A72_mainBP2_EXP()
    
class RK3399_A72_Atomic(RK3399_AXX_Atomic,RK3399_A72_Base):
    pass
    

class RK3399_A72_Timing(RK3399_AXX_Timing,RK3399_A72_Base):
    pass
    

