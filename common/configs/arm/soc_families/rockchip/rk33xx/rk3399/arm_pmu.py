import os
import m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *

class A72_PMU(ArmPMU):
    pmccntr_correction_factor=8
    pmccntr_correction_divider=8
    
class A53_PMU(ArmPMU):
    pmccntr_correction_factor=1
    pmccntr_correction_divider=1