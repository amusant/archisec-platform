import re

def fix_param_path(path):
    return re.sub("\[(\d)(?:,.*?)\]","[\g<1>]",path)
class ReproParam:
        def __init__(self,explorer,i,name,paths:list,accessW, accessR,value_type):
            self.paths=paths
            self.name=name
            self.accessW=accessW
            self.accessR=accessR
            self.value_type=value_type
            self._value=None
            self._i=i
            self._stalled=False
            self._in_plateau=False
            self._curr_explore_dir=0
            self._last_explore_dirs=0,0
            self.explorer=explorer
        def to_dict(self):
            return {
                "value": self._value,
                "i":self._i,
                "stalled":self._stalled,
                "in_plateau":self._in_plateau,
                "dirs":[self._curr_explore_dir,]+list(self._last_explore_dirs)
            }
        def from_dict(self,d):
            self._value=d["value"]
            self._in_plateau=d["in_plateau"]
            self._stalled=d["stalled"]
            self._curr_explore_dir=d["dirs"][0]
            self._last_explore_dirs=d["dirs"][1:]
        def __str__(self) -> str:
            return f"{self.name}={self._value}"
        def __repr__(self):
            return str(self)
        def read_path(self):
            added="."+self.accessR if len(self.accessR)>0 else ""
            out_path=self.paths[0]+added
            return fix_param_path(out_path)
        def write_paths(self):
            added="."+self.accessW  if len(self.accessW)>0 else ""
            return [p+added for p in self.paths]
        def set_value(self,v):
            self._value=v
        def get_value(self):
            return self._value
        def clamp_value(self,minv,maxv):
            if self._value>maxv:
                self._value=maxv
            if self._value<minv:
                self._value=minv
        def _inc_dec_int(self,dir):
            self._value=int(self._value)
            self._last_value=int(self._last_value)#fixing last_value
            self._value=self._value+dir
            self.clamp_value(self.value_type[0],self.value_type[1])
        def _inc_dec_2pow(self,dir):
            self._value=int(self._value)
            self._last_value=int(self._last_value)#fixing last_value
            v=self._value=self._value
            if dir>0:
                self._value=v<<dir
            elif dir<0:
                self._value=v>>(-dir)
            self.clamp_value(self.value_type[0],self.value_type[1])
        def _inc_dec_minus(self,dir):
            #invert both direction
            self._inc_dec_int(-dir)
        def _inc_dec_decode(self,dir):
             if self.value_type[2]=="MHZ":
                self._inc_dec_suffix(dir,"MHz")
             elif self.value_type[2]=="ns":
                 self._inc_dec_suffix(dir,"ns")
             elif self.value_type[2]=="2pow":
                 self._inc_dec_2pow(dir)
             elif self.value_type[2]=="minus":
                 self._inc_dec_minus(dir)
             else:
                raise BaseException(f"unkown value code:{self.value_type[2]}")
        def _suffix_inc(self):
            if len(self.value_type)>3:
                return int(self.value_type[3])
            return 1
        def _inc_dec_suffix(self,dir,suff):
            m=re.match(f"^(\d+){suff}",str(self._value))
            value_nosuff=int(m.group(1))
            value_nosuff+=dir*self._suffix_inc()
            self._value=value_nosuff
            self.clamp_value(self.value_type[0],self.value_type[1])
            self._value=f"{self._value}{suff}"
        def go_best_dir(self):
            """go in the best direction and return it
            """
            self.decrease()
            if  self._last_value!=self._value:
                return -1
            #param did not change so we go in the other direction
            #we have nothing to revert
            self.increase()
            return +1
        def valid_dir(self):
            return self._last_value!=self._value and self._curr_explore_dir!=0
        def reverse_dir(self):
            self._last_explore_dirs=self._curr_explore_dir,self._last_explore_dirs[0]
            if self._curr_explore_dir>0:
                self._curr_explore_dir=-1
            else:
                self._curr_explore_dir=+1
            self.stop_test()
        def increase(self):
            self._last_value=self._value
            self.explorer.log(f"increasing {self}\n")
            if len(self.value_type)==2:
                #integer bound
                self._inc_dec_int(+1)
            else:
                self._inc_dec_decode(+1)
            self.explorer.log(f">>{self}\n")
        def decrease(self):
            self._last_value=self._value
            self.explorer.log(f"decreasing {self}\n")
            if len(self.value_type)==2:
                #integer bound
                self._inc_dec_int(-1)
            else:
                self._inc_dec_decode(-1)
            self.explorer.log(f">>{self}\n")
        def revert(self):
            self.explorer.log(f"reverting {self}\n")
            self._value=self._last_value
        def update_dir(self,dir):
            self._last_explore_dirs=self._curr_explore_dir,self._last_explore_dirs[0]
            self._curr_explore_dir=dir
        def stop_test(self):
            #stop test
            if (abs(self._curr_explore_dir)==abs(self._last_explore_dirs[0]) and
                    abs(self._last_explore_dirs[0])==abs(self._last_explore_dirs[1]))==1:
                    self.explorer.log(f"Stoping for {self}\n")
                    #we never went in a specific direction
                    #we are stopping
                    self._last_explore_dirs=0,0#ensuring next time this param is pickup
                    #it is not abandon immediately
                    self._curr_explore_dir=0
                    self._stalled=True
                    
        def assess_exploration(self,new_met,old_met):
            dir=self._curr_explore_dir
            if dir==0:#exploration successfull
                return False #no change to revert
            _reverting_change=False
            if new_met<=old_met:#progressing
                dir+=dir/abs(dir)
                #continue in the same direction
                self.update_dir(dir)
            else:#regression
                #reverting last update
                _reverting_change=True
                self.revert()
                if dir<0:
                    #changing dir
                    dir=+1
                elif dir>0:
                    dir=-1
                self.update_dir(dir)
                #should we stop
                self.stop_test()
                #dir set to 0 if needed
            return _reverting_change
        def exploration_finished(self):
            return self._curr_explore_dir==0
        def explore_next(self,):
            """Update value according to current explore direction
            """
            dir=self._curr_explore_dir
            if dir==0:#choosing the best direction
               self._stalled=False
               self._in_plateau=False#avoid inconsitant states
               self._last_explore_dirs=0,0
               dir=self.go_best_dir()
            elif dir>0:
                self.increase()
            elif dir<0:
                self.decrease()
            self._curr_explore_dir=dir