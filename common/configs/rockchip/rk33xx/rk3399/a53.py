import m5
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
from m5.params import NULL
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big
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



class RK3399_A53_MinorBase(ArmMinorCPU,RK3399_A53_Base,):
    _cached_ports = ["icache_port", "dcache_port"]
    pass
class RK3399_A53(RK3399_A53_MinorBase,RK3399_CPUHelper):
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
class RK3399_A53_Atomic(RK3399_AXX_Atomic,RK3399_A53_Base):
     mmu=RK3399_A53_MMU()

class RK3399_A53_Timing(RK3399_AXX_Timing,RK3399_A53_Base):
    mmu=RK3399_A53_MMU()