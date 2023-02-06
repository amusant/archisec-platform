import gdb
import bin_master
from binary_inv import BinIndpBP,BP_STOP,BP_CONTINUE
import re
import traceback
import sys
TA_BIN="../../bin/a734eed9-d6a1-4244-aa50-7c99719e7b7b.elf"


def compute_uuid(session):#session is a struct ts_session
    val=session['ctx']['uuid']
    uuid=f"{int(val['timeLow']):x}-{int(val['timeMid']):x}-{int(val['timeHiAndVersion']):x}-"+(
            f"{int(val['clockSeqAndNode'][0]):x}{int(val['clockSeqAndNode'][1]):x}-"+
            f"{int(val['clockSeqAndNode'][2]):x}{int(val['clockSeqAndNode'][3]):x}"+
            f"{int(val['clockSeqAndNode'][4]):x}{int(val['clockSeqAndNode'][5]):x}"+
            f"{int(val['clockSeqAndNode'][6]):x}{int(val['clockSeqAndNode'][7]):x}"
        )
    return uuid
class TAEntryBreakpoint(BinIndpBP):
    def __init__(self,args,tee_bin=bin_master.TEE_BIN):
          super(TAEntryBreakpoint,self).__init__("thread_enter_user_mode",tee_bin)
          self.enabled = True
          self.args=args
    def compute_ta_offset(self,ta_bin):
        if hasattr(self,"_entry_func"):
            entry_ta=0
            with open(ta_bin.replace(".elf",".map")) as f:
                for l in f.readlines():
                    m=re.match(".+ (0x[a-f\d]+) +__ta_entry",l)
                    if m:
                        entry_ta=int(m.group(1),16)
            self._ta=ta_bin
            self._ta_offset=self._entry_func-entry_ta
    def ta_offset(self,ta=TA_BIN):
        if not hasattr(self, "_ta_offset") or self._ta!=ta:
            self.compute_ta_offset(ta)
        return self._ta_offset    
    def stop(self):
        self.changeBin()
        try:
            thread=gdb.selected_thread().num-1
            frame= gdb.selected_frame()
            print("TA_init_fun:",frame.older().function().name,"th=",thread)
            if(frame.older().function().name != "user_ta_enter"):
                return BP_CONTINUE
            #TODO: Checking if the ta correspond to the one specified for the entry
            frame.older().select()
            print("entry_func:",hex(gdb.parse_and_eval("utc->uctx.entry_func")))
            print("Entering_TA:",compute_uuid(gdb.parse_and_eval('session')))
            self._uuid=compute_uuid(gdb.parse_and_eval('session'))
            self._entry_func=int(gdb.parse_and_eval("utc->uctx.entry_func"))
            #self.enabled=False
        except:
            self.enabled=True
            return BP_CONTINUE
        try:
            return self.main(self.args)
        except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
        return BP_CONTINUE
       
    #*************************************************
    #MAIN
    #implement your own main with access to all the functionality
    #args is automatically pass from the creation of the BP 
    
    def main(self,args):
        print("default Entry:",self.args)
        return BP_CONTINUE

        

class TAExitBreakpoint(BinIndpBP):
    def __init__(self,args,tee_bin=bin_master.TEE_BIN):
          super(TAExitBreakpoint,self).__init__("setup_unwind_user_mode",tee_bin)
          self.enabled = True
          self.args=args
    def stop(self):
        self.changeBin()
        gdb.selected_frame().older().select()
        print("Leaving_TA",compute_uuid(gdb.parse_and_eval("sess")))
        self._uuid=compute_uuid(gdb.parse_and_eval("sess"))
        try:
            return self.main(self.args)
        except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
        return BP_CONTINUE
    #*************************************************
    #MAIN
    #implement your own main with access to all the functionality
    #args is automatically pass from the creation of the BP 
    def main(self,args):
        print("default Entry:",self.args)
        return BP_CONTINUE
    