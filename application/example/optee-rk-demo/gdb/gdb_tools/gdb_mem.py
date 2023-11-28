import gdb
import re
import os


TRANSLATION_TABLE={}
def my_addr_printer(addr):
    if addr in TRANSLATION_TABLE.keys():
        vaddr=TRANSLATION_TABLE[addr]
        return vaddr +f"[{addr}]:" + resolve_address(vaddr)
    else:
        return addr + ":" + resolve_address(addr)

SYMBOL_FILES_TABLE={}
def add_symbol_file(filename,offset=0):
    SYMBOL_FILES_TABLE[os.path.realpath(filename)]=offset

def resolve_address(addr):
    out=gdb.execute("info symbol "+addr,to_string=True).strip("\n")
    if "No symbol matches" in out:
        if not gdb.current_progspace().filename in SYMBOL_FILES_TABLE:
           return out
        #Other Symbole file
        f=gdb.current_progspace().filename
        o=SYMBOL_FILES_TABLE[f]
        out2=out
        for s in SYMBOL_FILES_TABLE.items():
           gdb.execute(f"symbol-file -o {s[1]} {s[0]}")
           out2=gdb.execute("info symbol "+addr,to_string=True).strip("\n")
           if not "No symbol matches" in out2:
                gdb.execute(f"symbol-file -o {o} {f}")
                return out2
        gdb.execute(f"symbol-file -o {o} {f}")
        #Stack anlysis:
        frame=gdb.selected_frame()
        depth=0
        while frame.older()!=None:
            frame=frame.older()
            depth+=1
            if depth>100:
                break
        if frame.older()!=None:
            return out
        fp=int(frame.read_register("fp"))
        addr=int(addr,16)
        if fp-addr>0:
            return f"stack? + {fp-addr}"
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