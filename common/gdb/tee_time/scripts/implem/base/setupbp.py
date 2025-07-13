from common.binary_inv import *
import sys
import traceback
from gdb_tools.auto_elf import *
from common.raw_elf import RawElfInfo,RawElfBp
from common.elf_handler import GlobalElfHandler
from tee_time.vs_lib import *
from .base import ScriptHandlerBase
class KEPScript_SetupBreakpoint (RawElfBp):  
        def __init__(self,spec,handler:ScriptHandlerBase,m5env={}):
            elfi=GlobalElfHandler.instance().elfInfo_flag("linux")
            self.handler=handler
            self._m5env=m5env
            super().__init__(spec,elfi)
            if self.handler.IS_SYSTEMCALL():
                self.stop()
        def m5env(self):
            return self._m5env
        def set_m5env(self,env={}):
            for k in env:
                self._m5env[k]=env[k]
        def apply_env(self):
            for k in self._m5env.keys():
              self.handler.M5_SET_ENV(k,str(self._m5env[k]))
        def stop(self):
            
            try:
                self.handler.setup()
                self.enabled=False
                self.apply_env()
            except BaseException as e:
                print(e)
                traceback.print_exc(file=sys.stdout)
                return True
            #gdb.execute("interrupt")
            #self.handler.l2_flush()
            if self.handler.IS_FULLSYSTEM():
                if self.handler.GO_FAST_ENABLED():
                    self.handler.GO_FAST()
            return False #continue