import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
m5.util.addToPath('../..')
import math
from common import ObjectList
from common.cores.arm import HPI,CortexA53,ex5_LITTLE,ex5_big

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

class RK3399_A53(ArmMinorCPU):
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

class RK3399_A72(ArmO3CPU):
    LQEntries = 16
    SQEntries = 16
    LSQDepCheckShift = 0
    LFSTSize = 1024
    SSITSize = 1024
    decodeToFetchDelay = 1
    renameToFetchDelay = 1
    iewToFetchDelay = 1
    commitToFetchDelay = 1
    renameToDecodeDelay = 1
    iewToDecodeDelay = 1
    commitToDecodeDelay = 1
    iewToRenameDelay = 1
    commitToRenameDelay = 1
    commitToIEWDelay = 1
    fetchWidth = 3
    fetchBufferSize = 16
    fetchToDecodeDelay = 3
    decodeWidth = 3
    decodeToRenameDelay = 2
    renameWidth = 3
    renameToIEWDelay = 1
    issueToExecuteDelay = 1
    dispatchWidth = 6
    issueWidth = 8
    wbWidth = 8
    fuPool = ex5_big.ex5_big_FUP()
    iewToCommitDelay = 1
    renameToROBDelay = 1
    commitWidth = 8
    squashWidth = 8
    trapLatency = 13
    backComSize = 5
    forwardComSize = 5
    numPhysIntRegs = 90
    numPhysFloatRegs = 256
    numIQEntries = 48
    numROBEntries = 60

    branchPred = ex5_big.ex5_big_BP()
    
    mmu=RK3399_A72_MMU()


class RK3399_A72_Atomic(ArmAtomicSimpleCPU):
    mmu=RK3399_A72_MMU()

class RK3399_A72_Timing(ArmTimingSimpleCPU):
    mmu=RK3399_A72_MMU()
    

class RK3399_A53_Atomic(ArmAtomicSimpleCPU):
    mmu=RK3399_A53_MMU()

class RK3399_A53_Timing(ArmTimingSimpleCPU):
    mmu=RK3399_A53_MMU()