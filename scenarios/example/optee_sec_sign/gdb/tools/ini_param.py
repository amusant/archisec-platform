
#None group is the prop outside group at the start
import re
import traceback,sys,os
class IniFile:
    """Ini file handler
        [] can return None
        () Can't
    Returns:
        _type_: _description_
    """
    class IniProp:
        def __init__(self,name):
            self.name=name
            self._value=None
            self.comment=None
            self.check_func=lambda x: True
            self.translate_func=lambda x: x
            self.default=None
            self.source=None #"user","ini","default","python"
            self.accepted_sources=["ini","user","python"]#this are the sources that doesn't trigger an autocomplete
        def set(self,v,source):
            self._value=v
            self.source=source
        def __call__(self,):#real resolve function (normally it can't return None)
            if self.source not in self.accepted_sources:
                self.complete()
            if self._value==None:
                self.complete()
            return self._value
        def __str__(self):
            return self._value
        def __eq__(self,o):
            return self._value==o
        def __lshift__(self,v):
            if self._value==None:
                self.set(v,"python")
        def __setattr__(self, __name: str, __value) :
            super().__setattr__(__name, __value)
        def __repr__(self):
            c=self.comment
            p=self.name
            v=self._value
            return f"{p}={'' if v==None else v}#{'' if c==None else c}"
        def _acquire_and_check(self):
            if self.comment!=None:
                print(self.comment)
            s=input(f"{self.name}=")
            if self.check_func(s):
                return self.translate_func(s)
            return None
        def complete(self):
            v=None
            while v==None:
                try:
                    v=self._acquire_and_check()
                except KeyboardInterrupt:
                    v=self.default
                except:
                    traceback.print_exc(file=sys.stdout)
                    print("recovering") 
            self.set(v,"user")
            return v
    class IniGroup:
        def __init__(self):
            self.prop_dict={}
        def new_prop(self,prop):
            if not self.exists(prop):
                self.prop_dict[prop]=IniFile.IniProp(prop)
            return self.prop_dict[prop]
        def get_prop(self,prop):
            if prop not in self.prop_dict.keys():
                return None
            return self.prop_dict[prop]
        def exists(self,prop):
            return prop in self.prop_dict.keys()
        #only return value
        def __getitem__(self,prop):
            if not prop in self.prop_dict.keys():
                return None
            return self.prop_dict[prop]()
        def __setitem__(self,prop,value):
            self.new_prop(prop)
            self.prop_dict[prop].set(value,"python")
        def __call__(self,prop):
            self.new_prop(prop)
            return self.prop_dict[prop]
        def items(self):
            return [(k,self.prop_dict[k]._value) for k in self.prop_dict.keys()]
        def keys(self):
            return self.prop_dict.keys()
    def __init__(self,name=None):
        self.prop_map={None:IniFile.IniGroup()}
        if name!=None:
            if os.path.exists(name):
                self.open_file(name)
            else:
                print("INI:",name,"doesn't exist")
    def group(self,group):
        if not group in self.prop_map.keys():
            self.prop_map[group]=IniFile.IniGroup()
        return self.prop_map[group]
    def new_prop(self,group,prop):
        self.group(group).new_prop(prop)
    def prop(self,group,prop):
        if not group in self.prop_map.keys():
            return None
        return self.prop_map[group].get_prop(prop)
    def exits(self,group,prop):
        if not group in self.prop_map.keys():
            return False
        return self.prop_map[group].exists(prop)

    #enfore existence of specified property and get them
    def __call__(self,group,prop=None)-> IniProp:
        if prop==None:
            self.group(group)
            return self.prop_map[group]
        else:
            self.group(group)
            return self.prop_map[group](prop)
    
    #
    def __getitem__(self,group) -> IniGroup:
        """return group without enforcing it existence
        Args:
            group (str): ini group you want to get

        Returns:
            IniGroup: return the corresponding IniGroup or False otherwise
        """
        if not group in self.prop_map.keys():
            return None
        return self.prop_map[group]
    def items(self):
            return [(k,self.prop_map[k]) for k in self.prop_map.keys()]
    #FILE FUNCTION
    def open_file(self,file):
        self.file_name=file
        print("opening",file)
        with open(self.file_name,"r") as f:
            g=None
            for l in f.readlines():
                m=re.search("^\[([a-zA-Z][\w_\-$µ@\\\/£§]*)\]",l)
                if m:
                    g=m.group(1)
                    self.group(g)
                m=re.search("^([a-zA-Z][\w_\-$µ@\\\/£§]*)[ ]*=[ ]*([^=;#\n]*)[ ]*([;#].*)?$",l)
                if m:
                    p=m.group(1)
                    v=m.group(2)
                    c=m.group(3)
                    self(g,p).set(v,"ini")
                    if c!=None:
                        self(g,p).comment=c[1:]
    def save(self,file:str,force=False):
        """Save to file.

        Args:
            file (str): filename
            force (bool, optional): Save only if the ini propeties are complete. Defaults to False.

        Returns:
            _type_: return True if sucessful, False otherwise.
        """
        if not self.check_complete() and not force:
            print("incomplete not saving")
            return False
        with open(file, 'w') as f:
            if None in self.prop_map.keys():
                for p,v in self.prop_map[None].items():
                    if v!=None:
                        f.write(f"{g(p).__repr__()}\n")
            for gname,g in self.prop_map.items():
                if gname ==None:
                    continue
                f.write(f"[{gname}]\n")
                for p,v in g.items():
                    if v!=None:
                        f.write(f"{g(p).__repr__()}\n")
        return True
    
    #complete FUNCTION
    def complete(self,group,prop):
        if not self.exits(group,prop):
            return None
        return self(group,prop)()
    def auto_complete(self,force=False):
        for gname,g in self.items():
            for pname,p in g.items():
                if p==None or force:
                    self(gname,pname).complete() 
    def add_completing_prop(self,group,prop,default=None,comment=None,check_lambda=lambda x: True,translate_lambda=lambda x:x):
        self(group,prop).comment=comment
        self(group,prop).check_func=check_lambda
        self(group,prop).translate_func=translate_lambda
        self(group,prop).default=default

    def check_complete(self):
        """
            Check if there is a undefined property
        Returns:
            _type_: True if the ini is complete, False otherwise
        """
        for gname,g in self.prop_map.items():
            for p,v in g.items():
                if v==None:
                    return False
        return True
    

if __name__ == '__main__':
    ini=IniFile()
    ini.add_completing_prop(None,"VICTIM_FILE",comment=";victim_file")
    ini.add_completing_prop("m5env","attack_args",comment="; attack args")
    ini.add_completing_prop("m5env","victim_args",comment="; victim args")
    ini["m5env"]["victim_args"]="abc"
    ini["m5env"]["victim_args"]<"abc"
    print(ini["m5env"]["attack_args"])
    ini.save("test.ini")
    