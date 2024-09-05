import gdb
import gdb_mem
from gdb_mem import GdbAddr
import re
class CacheDumpHelper:
    class CacheEntry:
        def __init__(self,cset:int,cway:int,addr:GdbAddr,in_out=True) -> None:
            self.cset=cset
            self.cway=cway
            self.addr=addr
            self.in_out=in_out
        def IN(self):
            return self.in_out
        def OUT(self):
            return not self.in_out
        def secure(self):
            return self.addr.secure
        def __eq__(self,oth):
            return (self.cset==oth.cset and self.cway==oth.cway and self.addr==oth.addr
            and self.in_out==oth.in_out)
    def __init__(self,assoc=16) -> None:
        self.assoc=assoc
    def __test_already_cache_entries(self, obj):
        try:
            if type(obj)==list:
                if type(obj[0])==CacheDumpHelper.CacheEntry:
                    return obj
        except:
            pass
        return []
    def dump_to_entries(self,dump:str):
        """dump cache

        return a list if CacheEntry
        cache entry example:
            Addr: 0x80f80080, Block: state: 6 (E) writable: 1 readable: 1 dirty: 0 prefetched: 0 | tag: 0x80f8 secure: 0 valid: 1 | set: 0x2 way: 0x1
        """
        if type(dump)!=str:
           return self.__test_already_cache_entries(dump)
        entries=[]
        for l in dump.split("\n"):
                m=re.search("Addr: (0x[a-f|\d]*).+secure: (\d).+set: (0x[a-f|\d]*) way: (0x[a-f|\d]*)",l)
                if m:
                    #[paddr,set,way,secure]
                    paddr=m.group(1)
                    cset=int(m.group(3),16)
                    cway=int(m.group(4),16)
                    secure=bool(int(m.group(2)))
                    entries.append(CacheDumpHelper.CacheEntry(cset,cway,GdbAddr(paddr,secure)))
                m=re.search("Addr: (0x[a-f|\d]*).+secure: (\d).+MMU_info:(.+)",l)
                if m:
                    gdb_mem.register_translation(m.group(1),m.group(3),bool(int(m.group(2))))
        return entries
    def tracker_to_entries(self,dump:str):
        """
        format: 
         "%s way:0x%x set:0x%x secure:%i pa:0x%llx info:%s\n",
                (e.inserted)?"IN":"OUT",e.way,e.set,e.secure,
        """
        if type(dump)!=str:
           return self.__test_already_cache_entries(dump)
        entries=[]
        for l in dump.split("\n"):
            m=re.search(r"^(IN|OUT) way:(0x[a-f|\d]*) set:(0x[a-f|\d]*) secure:(\d) pa:(0x[a-f|\d]*)",l)
            if m:
                #IN/OUT, paddr, set,way,secure
                cset=int(m.group(3),16)
                cway=int(m.group(2),16)
                in_out=(m.group(1)=="IN")
                addr=GdbAddr(m.group(5),bool(int(m.group(4))))
                entry=CacheDumpHelper.CacheEntry(cset,cway,addr,in_out)
                entries.append(entry)
            else:
                pass
                #print("unknown:",l)
            #Adding translation
            m=re.search("secure:(\d) pa:(0x[a-f|\d]*) info:(.+)",l)
            if m:
                gdb_mem.register_translation(m.group(2),m.group(3),bool(int(m.group(1))))
        return entries
    def diff_dump(self, before,after):
        bef_ce=self.dump_to_entries(before)
        aft_ce=self.dump_to_entries(after)
        return self.diff_cachentries(bef_ce,aft_ce)
    def diff_cachentries(self,before,after):
        out=[]
        for e in after:
            for f in before:
                if f==e:
                    break
            else:#no break
                out.append(e)
        return out
    def update_state(self,state:dict,e:CacheEntry):
        if e.cset not in state:
            state[e.cset]=[None]*self.assoc
        if e.IN():
            state[e.cset][e.cway]=e.addr
        else:
            state[e.cset][e.cway]=None
        return state
    def entries_to_state(self,list_entry):
        state={}
        for e in list_entry:
            self.update_state(state,e)
        return state
