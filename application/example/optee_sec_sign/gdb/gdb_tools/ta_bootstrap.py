import gdb
from tools import BinIndpBP
TEE_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
TA_BIN="../../bin/a734eed9-d6a1-4244-aa50-7c99719e7b7b.elf"
class TAEntryBreakpoint(BinIndpBP):
    def __init__(self,args,tee_bin=TEE_BIN,ta=TA_BIN):
          super(TAEntryBreakpoint,self).__init__("thread_enter_user_mode",tee_bin)
          self.enabled = True
          self.args=args
          self._ta=ta
    def compute_ta_offset(self):
        entry_func=int(gdb.parse_and_eval("utc->uctx.entry_func"))
        entry_ta=0
        with open(TA_BIN.replace(".elf",".map")) as f:
            for l in f.readlines():
                m=re.match(".+ (0x[a-f\d]+) +__ta_entry",l)
                if m:
                    entry_ta=int(m.group(1),16)
        self._ta_offset=entry_func-entry_ta         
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
            print("entry_func:",gdb.parse_and_eval("utc->uctx.entry_func"))
            self.enabled=False
        except:
            self.enabled=True
            return BP_CONTINUE
        self.compute_ta_offset()
        return self.main(self.args)
    #*************************************************
    #MAIN
    #implement your own main with access to all the functionality
    #args is automatically pass from the creation of the BP 
    
    def main(self,args):
        print("default Entry:",self.args)
    return BP_CONTINUE