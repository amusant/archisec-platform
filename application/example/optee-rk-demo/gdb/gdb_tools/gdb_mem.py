import gdb
import re
import os

class GdbAddr:
    def __init__(self,addr,secure=False):
        self.secure=secure
        self.a=0
        try:
            self.a=int(addr,16)
        except:
            try:
                self.a=int(addr)
            except:
               pass
    def __str__(self):
        return self.hex()
    def __repr__(self):
        return ("S#" if self.secure else "")+self.hex()
    def s(self):
        return self.secure
    def page_addr(self):
        return (self.a&~0xfff)
    def page_offset(self):
        return (self.a&0xfff)
    def __int__(self):
        return self.a
    def hex(self):
        return hex(self.a)
    def __eq__(self, __value) -> bool:
        if type(self)==type(__value):
            return self.a==__value.a
        else:
            return False
    def __hash__(self) -> int:
        return self.a.__hash__()

class SymbolFileTable:
    def __init__(self,name,offset):
        self.offset=offset
        self.name=name 
        self.sym_tab={}
    def _extract_symbols_from_frame(self,frame:gdb.Frame):
        self.extract_symbols_from_block(frame.block(),frame)
    def extract_symbols_from_block(self,block:gdb.Block,frame:gdb.Frame):
        self._extract_symbols_from_block(block,frame)
        self._extract_symbols_from_block(block.global_block,frame)
        self._extract_symbols_from_block(block.static_block,frame)
        if block.superblock!=None:
            self.extract_symbols_from_block(block.superblock,frame)
    def _extract_symbols_from_block(self,block:gdb.Block,frame:gdb.Frame):
        if block!=None:
            for s in block:
                if s.addr_class != gdb.SYMBOL_LOC_TYPEDEF:
                    value=s.value(frame)
                    self.add_sym_value(s,value)
    def add_sym_value(self,s:gdb.Symbol,v:gdb.Value):
        #addr_t=gdb.lookup_type("unsigned long")
        self._add_sym_value(s,v)
        addr_v=v.address
        if addr_v!=None:
            self.add_sym_value(s,addr_v)
    def _add_sym_value(self,s:gdb.Symbol,v:gdb.Value):
        #can only deference but can't take address
        if (v.type.code==gdb.TYPE_CODE_PTR and 
            v.type.target().code!=gdb.TYPE_CODE_VOID):
            self.register_sym_value(s,v.dereference())
            self._add_sym_value(s,v.dereference())
    def extract_symbols_from_frame(self,frame:gdb.Frame):
        _frame=frame
        while _frame!=None:
            self._extract_symbols_from_frame(_frame)
            _frame=_frame.older()
    #Try to deocde an addr in the table
    def register_sym_value(self,s:gdb.Symbol,v:gdb.Value):
        addr_t=gdb.lookup_type("unsigned long")
        addr=int(v.address.cast(addr_t))
        ra=(addr,v.type.sizeof)
        if not ra in self.sym_tab:
            with open("sym.log","a") as f:
                print("register sym:",str(s),"@",ra)
                f.write(f"sym:{str(s)}@{ra[0]:x},{ra[1]}\n")
            self.sym_tab[ra]=[str(s),s.line,str(v.type)]
    def decode_addr(self,addr):
        for s in self.sym_tab.items():
            lower=s[0][0]
            upper=s[0][0]+s[0][1]
            if addr>=lower and addr<upper:
                p=s[1]
                return p[0]
        return None
    def decode_addr_from_elf(self,addr):
        out=None
        try:
            gdb.execute(f"symbol-file -o {self.offset} {self.filename}")
            out=gdb.execute("info symbol "+str(addr),to_string=True).strip("\n")
            if not "No symbol matches" in out:
                   return out
        except:
            pass
        return None
        
TRANSLATION_TABLE={}

def my_addr_printer(addr:GdbAddr):
    vaddr=recover_vaddr(addr)
    if type(vaddr)!=type(None):
        if type(vaddr)==str:
            return vaddr +f"[{addr.__repr__()}]:" + resolve_address(addr)
        else:
            return vaddr.__repr__() +f"[{addr.__repr__()}]:" + resolve_address(vaddr)
    else:
        return addr.__repr__() + ":" + resolve_address(addr)

SYMBOL_FILES_TABLE={}
def add_symbol_file(filename,offset=0):
    SYMBOL_FILES_TABLE[os.path.realpath(filename)]=SymbolFileTable(filename,offset)
def add_current_frame():
    add_frame(gdb.selected_frame(),gdb.current_progspace())
def add_frame(frame,progspace):
    filename=progspace.filename
    if filename in SYMBOL_FILES_TABLE:
        st=SYMBOL_FILES_TABLE[filename]
        st.extract_symbols_from_frame(frame)
    else:
        print(filename,"not in",list(SYMBOL_FILES_TABLE.keys()))

def recover_vaddr(addr:GdbAddr):
    page_addr=addr.page_addr()
    k=hex(page_addr)
    if k in TRANSLATION_TABLE.keys():
        base_tran=TRANSLATION_TABLE[k]
        if type(base_tran)==GdbAddr:
            return GdbAddr(base_tran.a + addr.page_offset(),addr.secure)
        else:
            return base_tran #base_tran is special info that can be interpreted as an addr
    else:
        return None
def register_translation(pa:str,info:str,secure:bool):
    #Possibilities:
    #info=>hex = va
    #info=>TLBDesc
    #info=>NoMMU
    if len(TRANSLATION_TABLE)==0:
        with open("sym.log","w") as f:
            f.write("#START")
    try:
        if hex(int(pa,16))!=pa:
            raise BaseException("error")
    except:
        print("Conversion error:",pa)
    m=re.search("VA=(0x[a-f\d]+)",info)
    aligned_pa=hex(int(pa,16)&~0xfff)
    if m:
        vaddr=int(m.group(1),16)
        vaddr&=~0xfff#aligningw
        with open("sym.log",'a') as f:
            f.write(f"tra:{aligned_pa}:0x{vaddr:x}\n")
        TRANSLATION_TABLE[aligned_pa]=GdbAddr(vaddr,secure)
    else:
        TRANSLATION_TABLE[aligned_pa]=info
        
RESOLUTION_TABLE={}     
def resolve_address(addr:GdbAddr):
    if addr in RESOLUTION_TABLE:
        return RESOLUTION_TABLE[addr]
    resolution=_resolve_address(addr)
    RESOLUTION_TABLE[addr]=resolution
    return resolution
STACK_BOTTOM=None
def stack_botom_detect():
    global STACK_BOTTOM
    if STACK_BOTTOM!=None:
        return STACK_BOTTOM
    fp=0
    frame=gdb.selected_frame()
    depth=0
    while frame.older()!=None:
        fp=int(frame.read_register("fp"))
        frame=frame.older()
        if (fp==int(frame.read_register("fp"))):
            break
        depth+=1
        if depth>100:
            break
    STACK_BOTTOM=fp
    return STACK_BOTTOM
 
def _resolve_address(addr:GdbAddr):  
    out=gdb.execute("info symbol "+str(addr),to_string=True).strip("\n")
    if "No symbol matches" in out:
        #Trying all symbol_file
        out2=out
        for s in SYMBOL_FILES_TABLE.items():
            st=s[1]
            out=st.decode_addr(addr.a)
            if out!=None:
                return out
            out=st.decode_addr_from_elf(addr)
            if out!=None:
                return out
        return "UKN"
        #Stack anlysis:
        fp=stack_botom_detect()
        d=fp-int(addr)
        if d<0:
            return "UKN"
        return f"stack(0x{fp:x})? + 0x{d:x}"
    else:   
        return out

def dump_cache(target="0,l2"):
    """dump cache

        return a list [paddr,set,way]
    Args:
        cache entry example:
            Addr: 0x80f80080, Block: state: 6 (E) writable: 1 readable: 1 dirty: 0 prefetched: 0 | tag: 0x80f8 secure: 0 valid: 1 | set: 0x2 way: 0x1
    """
    out=gdb.execute("monitor dumpCacheRaw:"+target,to_string=True)
    time=gdb.execute("monitor tick",to_string=True)
    
    blocks=[]
    for l in out.split("\n"):
            m=re.search("^\tAddr: (0x[a-f|\d]*).+ set: (0x[a-f|\d]*) way: (0x[a-f|\d]*)",l)
            if m:
                blocks.append((m.group(1),m.group(2),m.group(3)))
            m=re.search("^\tAddr: (0x[a-f|\d]*).+VA=([a-f|\d]*)",l)
            if m:
                TRANSLATION_TABLE[m.group(1)]="0x"+m.group(2)
    return blocks