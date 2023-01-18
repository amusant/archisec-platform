import gdb
import re

TRANSLATION_TABLE={}
def my_addr_printer(addr):
    if addr in TRANSLATION_TABLE.keys():
        vaddr=TRANSLATION_TABLE[addr]
        return vaddr +f"[{addr}]:" + gdb.execute("info symbol "+vaddr,to_string=True).strip("\n")
    else:
        return addr + ":" + gdb.execute("info symbol "+addr,to_string=True).strip("\n")



def dump_cache():
    """dump cache

    Args:
        cache entry example:
            Addr: 0x80f80080, Block: state: 6 (E) writable: 1 readable: 1 dirty: 0 prefetched: 0 | tag: 0x80f8 secure: 0 valid: 1 | set: 0x2 way: 0x1
    """
    out=gdb.execute("monitor dumpCacheRaw:0,l2",to_string=True)
    time=gdb.execute("monitor tick",to_string=True)
    
    blocks=[]
    for l in out.split("\n"):
            m=re.search("^\tAddr: (0x[a-f|\d]*).+ set: (0x[a-f|\d]*) way: (0x[a-f|\d]*)",l)
            if m:
                blocks.append((m.group(1),m.group(2),m.group(3)))
            m=re.search("^\tAddr: (0x[a-f|\d]*) .+VA=([a-f|\d]*)")
            if m:
                TRANSLATION_TABLE[m.group(1)]="0x"+m.group(2)
    return blocks