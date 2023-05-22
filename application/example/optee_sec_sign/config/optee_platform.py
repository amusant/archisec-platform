
import os
import m5
import _m5
from m5.util import addToPath
from m5.objects import *
from m5.options import *
import argparse
import sys
m5.util.addToPath('../..')


class SEPlatform(FakePlatform):
    def __init__(self,system):
        super(SEPlatform,self).__init__()