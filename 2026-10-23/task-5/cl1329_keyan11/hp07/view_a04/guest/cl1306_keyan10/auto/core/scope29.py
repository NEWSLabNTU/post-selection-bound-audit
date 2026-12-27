"""Offline candidate only. Limit the thread change to a forked child's ridge application."""
from pathlib import Path
import ctypes,os,hashlib
LIB='libscipy_openblas64_-56d6093b.so'
PIN='0bd815d04b6b54990e3cccc7528fbb696456d09569f533d0390c13f0cdc4dd4a'
def require(v):
 if not v:raise RuntimeError('CPU binding')
class ScopedRidge:
 def __init__(self,parent,child,ridge,path):
  self.parent=parent
  self.child=child
  self.check()
  self.ridge=ridge
  p=Path(path)
  require(p.is_absolute() and p.resolve(strict=True)==p and p.name==LIB)
  require(hashlib.sha256(p.read_bytes()).hexdigest()==PIN)
  s=p.stat()
  maps=[t.split(None,5) for t in Path('/proc/self/maps').read_text().splitlines() if 'openblas' in t.lower()]
  require(maps and all(len(t)==6 and t[5]==str(p) and int(t[4])==s.st_ino and tuple(int(x,16) for x in t[3].split(':'))==(os.major(s.st_dev),os.minor(s.st_dev)) for t in maps))
  self.lib=ctypes.CDLL(str(p),mode=os.RTLD_NOLOAD|os.RTLD_LOCAL)
  self.get=self.lib.scipy_openblas_get_num_threads64_
  self.get.argtypes=[];self.get.restype=ctypes.c_int
  self.set=self.lib.scipy_openblas_set_num_threads64_
  self.set.argtypes=[ctypes.c_int];self.set.restype=None
  require(self.get()==1)
 def check(self):
  require(os.getpid()==self.child and self.child!=self.parent and os.getppid()==self.parent)
  require(all(os.environ.get(k)=='1' for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')))
 def __call__(self,a,arm,F):
  self.check()
  require(arm in ('n6','s') and self.get()==1)
  for x,shape in ((F,(4081,36)),(a[arm+'.beta'],(36,60))):
   require(x.shape==shape and x.dtype.str=='<f8' and x.flags.c_contiguous)
  try:
   self.set(4)
   require(self.get()==4)
   return self.ridge(a,arm,F)
  finally:
   self.set(1)
   require(self.get()==1)
