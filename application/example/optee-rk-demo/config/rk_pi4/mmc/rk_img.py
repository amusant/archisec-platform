import shutil
import m5
import os
class RK_img:
    _MODE_LIST=["virtual","copy","original"]
    def __init__(self,path,mode="virtual"):
        """
        possible mode:
        * virtual
        * copy
        * original
        """
        self._path=None
        self._orig_path=path
        self._file_handle=None
        self._open_mode=None
        self._size=None
        self._data=None
        if mode=="virtual":
           self.open_virtual()
        elif mode=="copy":
            self.copy()
            self.size_from_handle()
        else:
            self.size_from_handle()
    def open_virtual(self):
        self.open("rb")
        self._data=list(self._file_handle.read())
        self._size=len(self._data)
        print("initialize Virtual disk",self._size)
    def close_virtual(self):
        self._data=None
    def size(self):
        if not self._size:
            self.size_from_handle()
        return self._size
    def path(self):
        if self._path:
            return self._path
        else:
            return self._orig_path
    def write(self,offset:int,data:list):
        if self._data:
            self._data[offset:offset+len(data)]=data
        else:
            f=self.open("rb+")
            f.seek(offset,0)
            f.write(bytes(data))
            f.flush()
            
    def read(self,offset:int,bytes_len:int):
        if self._data:
            return self._data[offset:offset+bytes_len]
        else:
            f=self.open("rb+")
            f.seek(offset,0)
            return f.read(bytes_len)
    def close(self):
        if self._file_handle:
            self._file_handle.close()
            self._file_handle=None
            self._open_mode=None
    def copy(self):
        self._path=m5.options.outdir+os.path.basename(self._path)
        shutil.copy(self._orig_path,self._path)
    def open(self,open_mode):
        if self._file_handle:
            if self._open_mode!=open_mode:
                self.close()
        if self._file_handle==None:
            self._file_handle=open(self.path(),open_mode)
            self._open_mode=open_mode
        return self._file_handle
    def size_from_handle(self):
        f=self.open("rb")
        self._size=f.seek(0,2)
        self.close()
    def __del__(self):
        self.close_virtual()
        self.close()
