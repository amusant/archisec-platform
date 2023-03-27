import gdb
import bin_master
class LoadSymbolCmd(gdb.Command):
    def __init__ (self,cmd,bin):
        self._bin=bin
        super (LoadSymbolCmd, self).__init__ (cmd,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        gdb.execute("symbol-file "+self._bin)
        
LoadSymbolCmd("loadSymTEE",bin_master.TEE_BIN)
LoadSymbolCmd("loadSymOS",bin_master.OS_BIN)