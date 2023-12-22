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
            pass
    def __str__(self):
        return self.hex()
    def __repr__(self):
        return ("S#" if self.secure else "")+self.hex()
    def s(self):
        return self.secure
    def __int__(self):
        return self.a
    def hex(self):
        return hex(self.a)
    def __eq__(self, __value) -> bool:
        return self.a==__value.a
    def __hash__(self) -> int:
        return self.a.__hash__()
    

TRANSLATION_TABLE={}
def my_addr_printer(addr:GdbAddr):
    if addr.hex() in TRANSLATION_TABLE.keys():
        vaddr=TRANSLATION_TABLE[addr.hex()]
        if type(vaddr)==str:
            return vaddr +f"[{addr.__repr__()}]:" + resolve_address(addr)
        else:
            return vaddr.__repr__() +f"[{addr.__repr__()}]:" + resolve_address(vaddr)
    else:
        return addr.__repr__() + ":" + resolve_address(addr)

SYMBOL_FILES_TABLE={}
def add_symbol_file(filename,offset=0):
    SYMBOL_FILES_TABLE[os.path.realpath(filename)]=offset

def register_translation(pa:str,info:str,secure:bool):
    #Possibilities:
    #info=>hex = va
    #info=>TLBDesc
    #info=>NoMMU
    try:
        if hex(int(pa,16))!=pa:
            raise BaseException("error")
    except:
        print("Conversion error:",pa)
    m=re.search("VA=(0x[a-f\d]+)",info)
    if m:
        TRANSLATION_TABLE[pa]=GdbAddr(m.group(1),secure)
    else:
        TRANSLATION_TABLE[pa]=info
def resolve_address(addr:GdbAddr):
    out=gdb.execute("info symbol "+str(addr),to_string=True).strip("\n")
    if "No symbol matches" in out:
        if not gdb.current_progspace().filename in SYMBOL_FILES_TABLE:
           print(gdb.current_progspace().filename, "unknown")
           return "UKN"
        #Other Symbole file
        f=gdb.current_progspace().filename
        o=SYMBOL_FILES_TABLE[f]
        out2=out
        for s in SYMBOL_FILES_TABLE.items():
           gdb.execute(f"symbol-file -o {s[1]} {s[0]}")
           out2=gdb.execute("info symbol "+str(addr),to_string=True).strip("\n")
           if not "No symbol matches" in out2:
                gdb.execute(f"symbol-file -o {o} {f}")
                return out2
        gdb.execute(f"symbol-file -o {o} {f}")
        
        #Stack anlysis:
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
        d=fp-int(addr)
        if d<0:
            return "UKN"
        fp=int(frame.read_register("fp"))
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