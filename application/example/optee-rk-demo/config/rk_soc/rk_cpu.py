import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
import math
from m5.params import NULL
from common import ObjectList
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big
class RK3399_CPUHelper():
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        self._cached_ports=["icache_port", "dcache_port"]
        if ic is not None:
            self.icache = ic
            self.icache_port = ic.cpu_side
            self._cached_ports.remove("icache_port")
            self._cached_ports.append("icache.mem_side")
        if dc is not None:  
            self.dcache = dc
            self.dcache_port = dc.cpu_side
            self._cached_ports.remove("dcache_port")
            self._cached_ports.append("dcache.mem_side")
        #if iwc and dwc:
        #    self.itb_walker_cache = iwc
        #    self.dtb_walker_cache = dwc
        #    self.mmu.connectWalkerPorts(iwc.cpu_side, dwc.cpu_side)
        #    self._cached_ports += [
        #        "itb_walker_cache.mem_side",
        #        "dtb_walker_cache.mem_side",
        #    ]
        #else:
        #    self._cached_ports += self.ArchMMU.walkerPorts()

        # Checker doesn't need its own tlb caches because it does
        # functional accesses only
        if self.checker != NULL:
            self._cached_ports += [
                "checker." + port for port in self.ArchMMU.walkerPorts()
            ]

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
class RK3399_A53_Base(ArmMinorCPU):
    _cached_ports = ["icache_port", "dcache_port"]
    pass
class RK3399_A53(RK3399_A53_Base,RK3399_CPUHelper):
    # Inherit the doc string from the module to avoid repeating it
    # here.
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
    executeFuncUnits = CortexA53.CortexA53_FUPool()
    executeSetTraceTimeOnCommit = True
    executeSetTraceTimeOnIssue = False

    executeAllowEarlyMemoryIssue = True

    enableIdling = False

    branchPred = CortexA53.CortexA53_BP()
    
    mmu= RK3399_A53_MMU()
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)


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

class A72_Simple_Int(FUDesc):
    opList = [OpDesc(opClass="IntAlu", opLat=1)]
    count = 2
class A72_System_Reg(FUDesc):
    opList = [
        OpDesc(opClass="MiscReg", opLat=4,),
        OpDesc(opClass="IprAccess", opLat=4),
    ]
    count = 1

# Complex ALU instructions have a variable latencies
class A72_Complex_Int(FUDesc):
    opList = [
        OpDesc(opClass="IntMult", opLat=4, pipelined=True),
        OpDesc(opClass="IntDiv", opLat=4, pipelined=False),
        
    ]
    count = 1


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
class A72_Load(FUDesc):
    opList = [OpDesc(opClass="MemRead", opLat=4)]
    count = 1


class A72_Store(FUDesc):
    opList = [OpDesc(opClass="MemWrite", opLat=4)]
    count = 1


# Functional Units for this CPU
class A72_FUP(FUPool):
    FUList = [
        A72_Simple_Int(),
        A72_Complex_Int(),
        A72_Load(),
        A72_Store(),
        A72_FP(),
        A72_System_Reg(),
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
class RK3399_A72_Base(ArmO3CPU):
    _cached_ports = ["icache_port", "dcache_port"]
    pass
class RK3399_A72(RK3399_A72_Base,RK3399_CPUHelper):
    LQEntries = 8
    SQEntries = 8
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
    
    decodeWidth = 3

    renameWidth = 3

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

    branchPred = ex5_big.ex5_big_BP()
    
    mmu=RK3399_A72_MMU()
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)

class RK3399_AXX_Timing(ArmTimingSimpleCPU,RK3399_CPUHelper):
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)
class RK3399_AXX_Atomic(ArmAtomicSimpleCPU,RK3399_CPUHelper):
    def addPrivateSplitL1Caches(self, ic, dc, iwc=None, dwc=None):
        RK3399_CPUHelper.addPrivateSplitL1Caches(self, ic, dc, iwc, dwc)
       
class RK3399_A72_Atomic(RK3399_AXX_Atomic):
    mmu=RK3399_A72_MMU()
    

class RK3399_A72_Timing( RK3399_AXX_Timing):
    mmu=RK3399_A72_MMU()
    

class RK3399_A53_Atomic( RK3399_AXX_Atomic):
     mmu=RK3399_A53_MMU()

class RK3399_A53_Timing( RK3399_AXX_Timing):
    mmu=RK3399_A53_MMU()