if __name__ == "__main__":
    import re
    memories=[]
    devices=[]
    with open("rk_pi4.py") as f:
        for l in f:
            #print(l,end='')
            m=re.search("(.)[ ]+(0x[a-fA-F\d_]+)-(0x[a-fA-F\d_]+): (.+) \(\d+.\)",l)
            if m:
                c=m.group(1)
                st=m.group(2).replace("_","")
                end=m.group(3).replace("_","")
                name=re.sub("-|~|/|\.| ","_",m.group(4)).lower()
                if name !="reserved":
                    if c=="M":
                        memories.append(name)
                        print(f"{name}=SimpleMemory(range=AddrRange(start={st},end={end}),conf_table_reported=False)")
                    else:
                        devices.append(name)
                        size=int(end,16)-int(st,16)
                        print(f"{name}=fakePioDevice(pio_addr={st},pio_size={hex(size)})")
    print("mem",memories)
    print("dev",end=' ')
    for d in devices:
        print(f"self.{d}",end=',\n')
    exit(0)