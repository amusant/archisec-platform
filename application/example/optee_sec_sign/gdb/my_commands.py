import gdb
import sys
import random
import datetime
import os

def monitor(fun):
    gdb.execute("monitor "+fun)

class DisableAttack (gdb.Command):
    """ disable Attack """
    def __init__ (self):
        super (DisableAttack, self).__init__ ("disableAttack",gdb.COMMAND_USER)

    def invoke (self, arg, from_tty):
        monitor("disableAttack")

DisableAttack()

class DebugFlagOn (gdb.Command):
    """ debug flag on"""
    def __init__ (self):
        super (DebugFlagOn, self).__init__ (
            "debugFlagOn",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        monitor("debug_flag:"+arg+":on")
DebugFlagOn()

class DebugFlagOff (gdb.Command):
    """ debug flag Off"""
    def __init__ (self):
        super (DebugFlagOff, self).__init__ (
            "debugFlagOff",gdb.COMMAND_USER
            )
    def invoke (self, arg, from_tty):
        monitor("debug_flag:"+arg+":off")
DebugFlagOff()