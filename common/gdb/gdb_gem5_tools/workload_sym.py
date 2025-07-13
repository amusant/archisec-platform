import gdb
import gdb_tools.auto_elf as auto_elf
class LoadSymbolCmd(gdb.Command):
    def __init__ (self,cmd,bin):
        self._bin=bin
        super (LoadSymbolCmd, self).__init__ (cmd,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        gdb.execute("symbol-file "+self._bin)
        
LoadSymbolCmd("loadSymTEE",auto_elf.TEE_ELF)
LoadSymbolCmd("loadSymOS",auto_elf.OS_ELF)