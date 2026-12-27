"""Anonymous, sealed staging of unlabelled six-mode rows only. No private table or Y."""
import os,sys,fcntl,ctypes,hashlib
import numpy as np
from .fixed19 import check

class Bank:
    def __init__(self,stack):
        check(sys.platform=='linux' and os.uname().machine=='x86_64')
        make=ctypes.CDLL(None,use_errno=True).memfd_create
        make.argtypes=ctypes.c_char_p,ctypes.c_uint
        make.restype=ctypes.c_int
        fd=make(b'k6-rows',3)
        if fd<0: raise OSError(ctypes.get_errno(),'memfd_create')
        stack.callback(os.close,fd)
        check(fd>2 and not os.get_inheritable(fd) and fcntl.fcntl(fd,1034)==0)
        self.fd=fd
        self.size=0
    def add(self,rows):
        data=np.array([(*xy.reshape(-1),*scores,int(top)) for _,xy,scores,top in rows],dtype='<f8')
        check(data.shape==(len(rows),367))
        raw=data.tobytes()
        here=self.size
        check(os.write(self.fd,raw)==len(raw))
        self.size+=len(raw)
        return here,len(raw),hashlib.sha256(raw).digest()
    def seal(self):
        check(self.size==3299254*367*8==os.fstat(self.fd).st_size)
        check(fcntl.fcntl(self.fd,1033,15)==0 and fcntl.fcntl(self.fd,1034)==15)
    def get(self,index):
        pos,n,digest=index
        check(fcntl.fcntl(self.fd,1034)==15)
        raw=os.pread(self.fd,n,pos)
        check(len(raw)==n and hashlib.sha256(raw).digest()==digest)
        return np.frombuffer(raw,dtype='<f8').reshape(-1,367)
