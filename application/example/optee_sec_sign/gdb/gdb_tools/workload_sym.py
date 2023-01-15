import gdb
TEE_BIN="../../../../lib/optee_tf-a/optee_os/out/arm/core/tee.elf"
OS_BIN="../../../../lib/optee_tf-a/linux/vmlinux"

class LoadSymbolCmd(gdb.Command):
    def __init__ (self,cmd,bin):
        self._bin=bin
        super (LoadSymbolCmd, self).__init__ (cmd,gdb.COMMAND_USER)
    def invoke (self, arg, from_tty):
        gdb.execute("symbol-file "+self._bin)
        
LoadSymbolCmd("loadSymTEE",TEE_BIN)
LoadSymbolCmd("loadSymOS",OS_BIN)