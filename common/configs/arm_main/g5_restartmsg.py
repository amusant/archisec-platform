

import m5
import m5.debug
from m5.objects import *
from m5.options import *
import re
import os

import m5.options

#"Set a SimObject parameter relative to the root node. "
#"An extended Python multi range slicing syntax can be used "
#"for arrays. For example: "
#"'system.cpu[0,1,3:8:2].max_insts_all_threads = 42' "
#"sets max_insts_all_threads for cpus 0, 1, 3, 5 and 7 "
#"Direct parameters of the root object are not accessible, "
#"only parameters of its children."
def parse_and_apply_restart_msg(cl_args,root:Root,msg:str):
    if msg==None:
        return
    #eachline in the message starting with param
    lines=msg.splitlines()
    params=[]
    for l in lines:
        m=re.match(r"^param:(.+)",l)
        if m:
            params.append(m.group(1))
            continue
        m=re.match(r"^cpt:(.+)",l)
        if m:
            cpt=m.group(1)
            cpt_dir=m5.options.outdir+"/"+cpt
            if os.path.exists(cpt_dir):
                root._cpt=cpt_dir
                print(">registering restart cpt:",cpt_dir)
            continue
        

        #GDB
        m=re.match(r"^gdb_port:(.+)",l)
        if m:
            m5.debug.setRemoteGDBPort(int(m.group(1)))
            continue
        print(">unknown restart config arg:",l)

    #applying params
    root.apply_config(params)