"""
    This file handles the logig needed for making any label works (it hides all the dirty breakpoint logic away)
"""
from label import Label
from linux_bp import LinuxBreakpoint
from ta_bp import TABreakpoint
from random_bp import StepBp
from binary_inv import BinIndpBP
class LabelBreakpoint:
    BP_TYPE_LINUX="linux"
    BP_TYPE_TA="ta"
    BP_TYPE_ROM="rom"
    class LinuxBinBp(LinuxBreakpoint):
        def __init__(self,label_bp):
            self.label_bp=label_bp
            super(LabelBreakpoint.LinuxBinBp).__init__(label_bp._label.pos,label_bp._bin_file)
        def stop(self):
            self.label_bp._do_pre_call()
    class TABinBP(TABreakpoint):
        def __init__(self,label_bp):
            self.label_bp=label_bp
            super(LabelBreakpoint.TABinBP).__init__(label_bp._label.pos,label_bp._bin_file)
        def stop(self):
            self.label_bp._do_pre_call()
    class SteppedBp(StepBp):
        def __init__(self,step,thread,main_caller=True):
            super(LabelBreakpoint.Stepped,self).__init__(step,thread)
            self.step = step
            self.thread = thread
            self.enabled=True
            self.main_caller=main_caller
        def stop(self):
            self.enabled=False
            if self.main_caller:
                self.label_bp._do_main_call()
            else:
                self.label_bp._do_pre_call()
            
    
    def __init__(self,lab:Label,bin_file):
        self._label=lab
        self._bin_file=bin_file
        self._bp=None
        
    def _determine_bp_type(self):
        
        if ".ta" in self._bin_file:
            self._bp_type=LabelBreakpoint.BP_TYPE_TA
            return
        if "*.elf" in self._bin_file:
            self._bp_type=LabelBreakpoint.BP_TYPE_ROM
            return
        self._bp_type=LabelBreakpoint.BP_TYPE_LINUX
            
    def _init_ta_bp(self):
        pass
    def _init_linux_bp(self):
        pass
    def init_rom_bp(self):
        self._bp=None
        pass
    
    def _do_pre_call(self):
        pass
    
    def _do_main_call(self):
        pass
    def _do_init(self):
        
    #user redefined function
    def init(self):
        pass
    def pre_call(self,name,label):
        pass
    
    def main_call(self,name,label):
        pass