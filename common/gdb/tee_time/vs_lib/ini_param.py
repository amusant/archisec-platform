
#None group is the prop outside group at the start
import re
import traceback,sys,os

def _flag_translate(v):
    #implcit conversion to True/False
    if v in ["true","True"]:
        return True
    if v in ["false","False"]:
        return False
    return None
def _hex_translate(v):
    #implcit conversion to True/False
    try:
        return int(v,16)
    except:
        return None
def _int_translate(v):
    #implcit conversion to True/False
    try:
        return int(v)
    except:
        return None
class IniFile:
    """Ini file handler
        [] can return None
        () Can't
    Returns:
        _type_: _description_
    """
    class IniProp:
        def __init__(self,name):
            self._name=name
            self._value=None
            self._comment=None
            #check func is applied to self._value to test its legality
            self._check_func=lambda x: True
            #translate func is applied on self._value to resolve and produce the get() result
            self._translate_func=lambda x: x
            #user entry ffunc is applied to user entry to convert it to the ini sourced self._value
            #this value is then checked
            self._user_entry_func=lambda x: x
            self._default=None
            self._source=None #"user","ini","default","python"
            self._accepted_sources=["ini","user","python"]#this are the sources that doesn't trigger an autocomplete

        def set(self,v,source):
            self._value=v
            self._source=source
        def __call__(self,):
            #real resolve function (normally it can't return None)
            return self.get()
        def get(self,defaut_complete=False):
            #real resolve function (normally it can't return None)
            if self._value==None:
                if defaut_complete:
                    self.default_complete(source="python")
            if self._source not in self._accepted_sources:
                self.complete()
            if self._value==None:
                self.complete()
            return self._translate_func(self._value)
        def __bool__(self):
            return _flag_translate(self._value)
        def flag(self,default=None,default_complete=False)->bool:
            #confiure and extract property as a flag (bool)
            if default!=None:
                self._default=str(default).lower()
            self._translate_func=_flag_translate
            self._check_func=lambda x: _flag_translate(x)!=None
            if self._comment==None:
                self._comment="[true/false]"
            return self.get(default_complete)
        def hex(self,default=None,default_complete=False)->int:
            #confiure and extract property as a hex int
            if default!=None:
                self._default=str(default)
            self._translate_func=_hex_translate
            self._check_func=lambda x: self._translate_func(x)!=None
            if self._comment==None:
                self._comment="[hex value]"
            return self.get(default_complete)
        def int(self,default=None,default_complete=False)->int:
            #confiure and extract property as a decimal int
            if default!=None:
                self._default=str(default)
            self._translate_func=_int_translate
            self._check_func=lambda x: self._translate_func(x)!=None
            if self._comment==None:
                self._comment="[int decimal value]"
            return self.get(default_complete)
        def string(self,default=None,default_complete=False)->str:
            #confiure and extract property as a decimal int
            if default!=None:
                self._default=str(default)
            self._translate_func=lambda x:x#identity
            self._check_func=lambda x: self._translate_func(x)!=None
            if self._comment==None:
                self._comment="[string value]"
            return self.get(default_complete)
        def __str__(self):
            return self._value
        def __eq__(self,o):
            return self._value==o
        def __lshift__(self,v):
            #Only set value if undefined
            if self._value==None:
                self.set(v,"python")
        def __setattr__(self, __name: str, __value) :
            super().__setattr__(__name, __value)
        def __repr__(self):
            c=self._comment
            p=self._name
            v=self._value
            return f"{p}={'' if v==None else v}#{'' if c==None else c}"
        def _acquire_and_check(self):
            if self._comment!=None:
                print(self._comment)
            s=self._user_entry_func(input(f"{self._name}="))
            if self._check_func(s):
                return s
            return None
        def default_complete(self,source="default"):
            if self._value is not None:
                return
            if self._default is not None:
                v=self._default
                self.set(v,source)
        def complete(self):
            v=None
            while v==None:
                try:
                    v=self._acquire_and_check()
                except KeyboardInterrupt:
                    v=self._default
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
        def __getitem__(self,prop)->str:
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
        def __dict__(self):
            return{k:self.prop_dict[k]._value for k in self.prop_dict.keys()}
        def set_from_dict(self,_dict):
            for k in _dict:
                self[k]=_dict[k]
    def __init__(self,name=None):
        self.prop_map={None:IniFile.IniGroup()}
        if name!=None:
            if os.path.exists(name):
                self.open_file(name)
            else:
                print("INI:",name,"doesn't exist")
    def __del__(self):
        pass
    def __enter__(self):
        return self
    def __exit__(self,type, value, tb):
        self.__del__()
        
    def group(self,group):
        if not group in self.prop_map.keys():
            self.prop_map[group]=IniFile.IniGroup()
        return self.prop_map[group]
    def remove_group(self,group):
        if not group in self.prop_map.keys():
            return False
        del self.prop_map[group]
    def new_prop(self,group,prop):
        self.group(group).new_prop(prop)
    def prop(self,group,prop):
        if not group in self.prop_map.keys():
            return None
        return self.prop_map[group].get_prop(prop)
    def exists(self,group,prop):
        if not group in self.prop_map.keys():
            return False
        return self.prop_map[group].exists(prop)

    #enforce existence of specified property and get them
    def __call__(self,group,prop=None):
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
    def __setitem__(self,groupname,value):
        in_d=None
        if type(value)==self.IniGroup:
            in_d=value.__dict__()
        elif type(value)==dict:
            in_d=value
        if in_d is not None: 
            grp=self(groupname)
            grp.set_from_dict(in_d)
    def items(self):
            return [(k,self.prop_map[k]) for k in self.prop_map.keys()]
    #FILE FUNCTION
    def open_file(self,file):
        self.file_name=file
        print("opening",file)
        with open(self.file_name,"r") as f:
            g=None
            for l in f.readlines():
                m=re.search("^\[([a-zA-Z][\w_\.\-$µ@\\\/£§]*)\]",l)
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
                        self(g,p)._comment=c[1:]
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
            #First writing properties from IniGroup None
            if None in self.prop_map.keys():
                for p,v in self.prop_map[None].items():
                    if v!=None:
                        f.write(f"{g(p).__repr__()}\n")
            for gname,g in self.prop_map.items():
                #writing properties from IniGroup which are not None
                if gname ==None:
                    continue
                f.write(f"[{gname}]\n")
                for p,v in g.items():
                    if v!=None:
                        f.write(f"{g(p).__repr__()}\n")
        return True
    
    #complete FUNCTION
    def complete(self,group,prop):
        if not self.exists(group,prop):
            return None
        return self(group,prop)()
    def auto_complete(self,force=False):
        for gname,g in self.items():
            for pname,p in g.items():
                if p==None or force:
                    self(gname,pname).complete() 
    def add_completing_prop(self,group,prop,default=None,comment=None,check_lambda=lambda x: True,translate_lambda=lambda x:x)->IniProp:
        self(group,prop)._comment=comment
        self(group,prop)._check_func=check_lambda
        self(group,prop)._translate_func=translate_lambda
        self(group,prop)._default=default
        return self(group,prop)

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
    