import fdt
import re
import os
DTB="../../../../../plat/optee-rk/linux/arch/arm64/boot/dts/rockchip/rk3399-rock-pi-4b.dtb"

def print_subnode(r:fdt.Node,indent=0):
    tabs="".join(["\t"]*indent)
    if hasattr(r,"pair"):
        print(tabs,r.pair)
    else:
        print(tabs,"no_pair")
    for p in r.props:
            print(tabs,p)
    for n in r.nodes:
        print(tabs,n)
        print_subnode(n,indent+1)
            
class PlatformDevice:
    def __init__(self,py_line,py_line_nb):
        self.py_line_nb=py_line_nb
        self.py_line=py_line
        self.parse()
    def parse(self):
        m=re.search("[ ]+(.+)=(.+)\(pio_addr=(0x[a-fA-F\d]+),pio_size=(0x[a-fA-F\d]+).*\)",self.py_line)
        self.py_name=m.group(1)
        self.py_class=m.group(2)
        self.pio_addr=int(m.group(3),16)
        self.pio_size=int(m.group(4),16)
        self.py_file=self.find_file("../")
        m=re.search("amba_id=(0x[a-fA-F\d]+)",self.py_line)
        if m:
            self.amba_id=m.group(1)
        m=re.search("interrupt=(0x[a-fA-F\d]+)",self.py_line)
        if m:
            self.interupt=m.group(1)
    def __repr__(self):
        return f"{self.py_name}:{self.py_class}@{self.pio_addr:x}"
    def try_node_pair(self,node:fdt.Node):
        reg=node.get_property("reg")
        if reg!=None:
            if len(reg.data)>3:
                node_addr=reg.data[1]
                node_size=reg.data[3]
                if node_addr==self.pio_addr:
                    print(node,"<=>",self)
                    self.node=node
                    node.pair=self
                    return True
                
        return False
    def find_node(self,root):
        if self.try_node_pair(root):
            return 
        for n in root.nodes:
            if self.find_node(n):
                return
    def fun_generateDeviceTree(self):
        fun=""
        
        if hasattr(self,"node"):
            if self.node.parent.name!="/":
                print(self,self.node,"error")
            fun=f"""
def generateDeviceTree(self, state):#from {DTB}
    node = FdtNode("{self.node.name}@%x" % int(self.pio_addr))
    node.append(FdtPropertyWords('reg', state.addrCells(self.pio_addr) + state.sizeCells(pio.size))
    node.appendPhandle(self)
"""
            for p in self.node.props:
                if p.name=="reg":
                    continue
                if type(p)==fdt.PropStrings:
                    fun+=f"    node.append(FdtPropertyStrings('{p.name}','{p.value}'))\n"
                elif type(p)==fdt.PropWords:
                    fun+=f"    node.append(FdtPropertyWords('{p.name}',{p.data}))\n"
                elif type(p)==fdt.PropBytes:
                    fun+=f"    node.append(FdtPropertyBytes('{p.name}',{p.data}))\n"
                elif type(p)==fdt.Property:
                    fun+=f"    node.append(FdtProperty('{p.name}'))\n"
                elif type(p)==fdt.PropIncBin:
                    fun+=f"    node.append(FdtPropertyBytes('{p.name}',{p.data}))\n"
            fun+="yield node\n"
        else:
            fun=f"""
def generateDeviceTree(self, state):
    node = FdtNode("{self.py_name}@%x" % int(self.pio_addr))
    node.append(FdtPropertyWords('reg', state.addrCells(self.pio_addr) + state.sizeCells(pio.size))
    node.appendPhandle(self)
    
    yield node
            """
        return fun
    def find_file(self,dir):
        paths=os.listdir(dir)
        for e in paths:
            if e=="__pycache__":
                continue
            p=os.path.join(dir,e)
            if os.path.isfile(p) and ".py" in p:
                with open(p,"r") as f:
                    for l in f.readlines():
                        if re.search(f"class[ ]*{self.py_class}",l):
                            return p
            elif os.path.isdir(p):
                p_out=self.find_file(p)
                if p_out!=None:
                    return p_out
        return None
    def write_generateDeviceTree(self,):
        if self.py_file!="../rk_realview.py":
            print(self.py_file)
        #find func
        func_line=0
        with open(self.py_file,"r") as f:
            lines=f.readlines()
            for i in range(len(lines)):
                if re.search("def generateDeviceTree",lines[i]):
                    func_line=i
                    break
        
def generate_platform_py_table():
    tab=[]
    with open("../rk_pi4.py", "r") as f:
        lines=f.readlines()
        for i in range(len(lines)):
            l=lines[i]
            m=re.search("(.+)=(.+)\(pio_addr=0x[a-fA-F\d]+,pio_size=0x[a-fA-F\d]+.+\)",l)
            if m:
                tab.append(PlatformDevice(l,i))
                
    return tab
def print_incomplete(tab):
    for d in tab:
        if not hasattr(d,"node"):
            print("incompete",d)


dtb_data = None
with open(DTB, "rb") as f:
      dtb_data = f.read()
      
dt1 = fdt.parse_dtb(dtb_data)

py_table=generate_platform_py_table()
for d in py_table:
    d.find_node(dt1.root)
print_incomplete(py_table)
print_subnode(dt1.root)

for d in py_table:
    d.fun_generateDeviceTree()
    d.write_generateDeviceTree()