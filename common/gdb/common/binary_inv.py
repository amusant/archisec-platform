import gdb
import common.gdb_mem as gdb_mem
BP_CONTINUE=False
BP_STOP=True

class BinIndpBP(gdb.Breakpoint):
    #Binary independent Breakpoint: the breakpoint contains the binary 
    #and is created with the address and not the sources lines
    def __init__ (self,spec,bin,*args,pc_offset=0,symbol_offset=0,**kwargs):
        self._spec=spec
        self._bin=bin
        self._symbol_offset=symbol_offset
        gdb_mem.add_symbol_file(bin,symbol_offset)
        self.changeBin()
        print(f"From {bin}; decoding:{spec}->",end='')
        decoded=gdb.decode_line(spec)
        print(f"{hex(decoded[1][0].pc)}")
        self._addr=str(decoded[1][0].pc+pc_offset)
        
        super (BinIndpBP, self).__init__(f"*{self._addr}",*args,**kwargs)
    def getBin(self):
        return self._bin
    def changeBin(self):
        """Switch to the correct binary context for debugging
        """
        if self._bin!="":
            gdb.execute("symbol-file")
            if self._symbol_offset!=0:
                gdb.execute("symbol-file -o "+str(self._symbol_offset)+" "+self._bin)
            else:
                gdb.execute("symbol-file "+self._bin)
    def stop(self):
        self.changeBin()
        return BP_STOP

class BinIndpWP(gdb.Breakpoint):
    physicalWP=False
    #Binary independent Breakpoint: the breakpoint contains the binary 
    #and is created with the address and not the sources lines
    def __init__ (self,spec,bin,*args,pc_offset=0,cl=gdb.WP_ACCESS,**kwargs):
        self._spec=spec
        self._bin=bin
        gdb_mem.add_symbol_file(bin)
        self.changeBin()
        if self._spec[0]=="*":
            self._addr=self._spec[1:]
        else:
            ty=gdb.lookup_type("size_t")
            self._addr=gdb.parse_and_eval(self._spec).address.cast(ty)
        self._mod_addr=int(self._addr,
                16 if self._addr[0:2]=="0x" else 10)
        self._mod_addr=(0x1<<63)+self._mod_addr
        print(hex(self._mod_addr))
        super (BinIndpWP, self).__init__(
            f"*0x{self._mod_addr:x}",*args,type=gdb.BP_WATCHPOINT,
            wp_class=cl,**kwargs)
    def getBin(self):
        return self._bin
    def changeBin(self):
        """Switch to the correct binary context for debugging
        """
        if self._bin!="":
            gdb.execute("symbol-file")
            gdb.execute("symbol-file "+self._bin)
    def stop(self):
        self.changeBin()
        return BP_STOP


