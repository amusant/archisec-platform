import gdb
from gdb_tools.tools import *
import gdb_tools.my_commands as my_commands
class AttackResExtracter():
    def __init__(self,file,detectable_st) -> None:
        self.detectable_st=detectable_st
        self.extract_file=file
        self._on_fly_i="fres_it"
        self._on_fly_fres="i"
        self._res_array="res_array"
        self._res_array_i="i"
        self._older_frame_i=1
        #f=open(self.extract_file,"w")
        #f.close()
        my_commands.SimpleCommand("extractAllNow",lambda arg: self.extract_all_cmd(arg)) 
    def generate_out_str(self,res_it,i,id):
        out=""
        if i>=0:
            v=res_it.dereference()
            v.fetch_lazy()
            if v["start"]==0:
                print(f"error@{i}: entry not filled")
            start=int(v["start"])
            time_length=int(v["time_length"])
            end=start+time_length
            count=int(v["count"])
            t=[]
            out=f'[{i}]{id}:[{start},{end}]:{count}>'
            for i in range(count):
               r=int(v["res"][i])
               out+=f"{r}, " 
            
        return out
    def res_id(self,i):
        return self.detectable_st[i%len(self.detectable_st)]
    def extract_on_fly(self):
        if self.res_it!=None:
            res_id=self.res_id(self.i)
            out=self.generate_out_str(self.res_it, self.i,res_id)
            #print(out,end='\n')
            print("extract:",self.i,end='\r')
            with open(self.extract_file,"a") as f:
                f.write(out+"\n")
        for i in range(self._older_frame_i):
            gdb.selected_frame().older().select()
        self.res_it=gdb.parse_and_eval(self._on_fly_fres)
        self.i=gdb.parse_and_eval(self._on_fly_i)
        
        return BP_CONTINUE
        #gdb.selected_frame().newer().select()
    def extracter_from_output_message(self,bp,m5_exit):
        #Output_to_file function
        for i in range(5):
            try:
                gdb.parse_and_eval("res_array")
                gdb.parse_and_eval("last_i")
                break
            except:
                gdb.selected_frame().older().select()
        return self.extract_all_and_stop(bp,m5_exit)
    def extracter_from_on_fly_stop(self):
        def_frame=gdb.selected_frame()
        array,i=None,None
        for i in range(5):
            try:
                array=gdb.parse_and_eval(self._res_array)
                i=int(gdb.parse_and_eval(self._res_array_i))
                break
            except:
                gdb.selected_frame().older().select()
        def_frame.select()
        self.extract_all(array,i)
    def extract_all_cmd(self,args):
        _args=args.split(",")
        res_table=gdb.parse_and_eval(_args[0])
        last_i=gdb.parse_and_eval(_args[1])
        self.extract_all(res_table,last_i)
    def extract_all(self,res_table,last_i):
        clear_line="\033[K"
        print(f"extract:{0}/{last_i}",end='\n')
        f=open(self.extract_file,"w")
        f.close()
        all_out=""
        for i in range(last_i):
            res_it=res_table+i
            res_id=self.res_id(i)
            out=self.generate_out_str(res_it, i,res_id)+"\n"
            all_out+=out
            
            if(i%1000==0):
                print(f"{clear_line}extract:{i}/{last_i}",end=f'\r')
                print("",end="\n")
                with open(self.extract_file,"a") as f:
                    f.write(all_out)
                all_out=""
                
        with open(self.extract_file,"a") as f:
            f.write(all_out)
    def extract_all_and_stop(self,bp):
        res_table=gdb.parse_and_eval("res_array")
        last_i=gdb.parse_and_eval("last_i")
        self.extract_all(res_table,last_i)
        if hasattr(bp,'enabled'):
            bp.enabled=False
        return BP_STOP
    def resolve_entry(self,array:gdb.Value,i:int):
        v=(array+i).dereference()
        v.fetch_lazy()
        return {"i":i,"res":[int(v["res"][j]) for j in range(int(v["count"]))],
                "start":int(v["start"]),"timel":int(v["time_length"]),"id":self.res_id(i)}
    def curr_entry(self):#extract current entry
        def_frame=gdb.selected_frame()
        array,i=None,None
        for i in range(5):
            try:
                array=gdb.parse_and_eval(self._res_array)
                i=int(gdb.parse_and_eval(self._res_array_i))
                break
            except:
                gdb.selected_frame().older().select()
        def_frame.select()
        if array is not None and i is not None:
            i-=1
            if(i<0):
                return {"i":-1}
            return self.resolve_entry(array,i)
        else:
            return {"i":-2,}