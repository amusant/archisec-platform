from tools import* 
from binary_inv import *
import sys
from auto_elf import *
from raw_elf import RawElfInfo,RawElfBp
from elf_handler import GlobalElfHandler
from gdb_config import INIT_GDB_GEM5,M5OUT_DIR,GET_CONNECT_TIME
from victim_scan.vs_lib import *
from victim_scan.vs_lib.dump_helper.cache import CacheDumpHelper
class KEPScript_SetupBreakpoint (RawElfBp):  
        def __init__(self,spec,handler,m5env):
            elfi=GlobalElfHandler.instance().elfInfo_flag("linux")
            self.handler=handler
            self._m5env=m5env
            super().__init__(spec,elfi)
            if is_systemcall():
                self.stop()

        def apply_env(self):
            for k in self._m5env.keys():
              m5setenv(k,str(self._m5env[k]))
        def stop(self):
            
            try:
                self.handler.setup()
                self.enabled=False
                self.apply_env()
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
                return True

            #self.handler.l2_flush()
            if is_fullsystem():
                if self.handler.GO_FAST():
                    goFast()
            return False #continue