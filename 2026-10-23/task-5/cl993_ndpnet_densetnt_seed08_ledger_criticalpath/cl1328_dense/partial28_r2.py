import os
os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']=os.environ['MKL_NUM_THREADS']='1'
import numpy as np,hashlib,time
from pathlib import Path
from functools import lru_cache
from types import SimpleNamespace as NS
p=Path('cl1324_keyan10/dense/numeric_a02_r2/k6r3/refit19.py')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='e24dafdb8d20774ec25ce4048a435971403dc2e5ee4b315f5bc3bc53243acd1e'
src=p.read_text().splitlines(True)
def check(v):
 if not v: raise ValueError()
exec(''.join(src[5:29]))
# Time L46-85 and 87-110 only; independent synthetic inputs, no D or comparison calls.
exec('def partial(f,ok,speed,residual,tier,X,k9):\n'+''.join(src[45:85]+src[86:110])+'''
            for lam in k9.LAM8:
                rank(swaps,lam,al,sim[tr],inc[tr],tr,outer)
    med.cache_clear()
    model.cache_clear()
''')
k9=NS(ALPHAS=(.1,10.,1e3,1e5,1e7),KAPPAS=(.05,.1,.2,.3,.5,.75,1.),LAM8=(.1,.2,.3,.5,.7,1.,1.5,2.))
r=NS(cl259_core=k9) # original L81 needs namespace
rng=np.random.default_rng(2500)
n=5858
ok=np.arange(n)<3247
f=np.arange(n)%5
for dim in [29,36]*3:
 speed=rng.uniform(0,10,n)
 tier=np.digitize(speed,[.5,5.])
 X=rng.normal(size=(n,dim))
 res=rng.normal(size=(n,30,2))
 sim,inc=rng.normal(size=(2,n))
 t=time.monotonic_ns()
 partial(f,ok,speed,res,tier,X,k9)
 print(dim,(time.monotonic_ns()-t)/1e9)
