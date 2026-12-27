"""PC-only synthetic profile column cost. Preserve original single-column reductions."""
import sys,time,hashlib
from pathlib import Path
import numpy as np
p=next(Path("cl1324_keyan10/dense/numeric_a02_r2").rglob("womdr/draws.py"))
assert hashlib.sha256(p.read_bytes()).hexdigest()=="526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85"
sys.path.insert(0,str(p.resolve().parents[1]))
from womdr import draws
class Local(draws.Draws):
    def __init__(self,m):
        super().__init__(m)
        self.cache={}
    def counts(self,i,j):
        if (i,j) not in self.cache:
            c=super().counts(i,j)
            c.flags.writeable=False
            self.cache[i,j]=c
        return self.cache[i,j]
n=5858
tick=time.monotonic
m=draws.build_matrix(n)
m.flags.writeable=False
d=draws.Draws(m)
c=Local(m)
rng=np.random.default_rng(2500)
print(sys.version,np.__version__,m.shape,draws.CHUNK,flush=True)
for i in range(6):
    x=rng.normal(size=n)
    x[::(2+i)]=np.nan
    ans=[None,None]
    tm=[None,None]
    for k in ((0,1) if i%2==0 else (1,0)):
        start=tick()
        r=draws.mean_draws((d,c)[k],x,len(m))
        z=draws.strict_band(r[0],"A95")
        tm[k]=tick()-start
        ans[k]=[a.tobytes() for a in r]+[z]
    assert ans[0]==ans[1]
    print(i,*tm,sum(a.nbytes for a in c.cache.values()),'equal',flush=True)
