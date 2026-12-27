"""Isolated scalar consistency. No target, model or synthetic fit."""
from types import SimpleNamespace as NS
from readers39 import main,three
from paired_r3 import ordinary
import numpy as np
def view(seed):
    rows=[]
    for i in range(5):
        x=0 if i==0 else 1
        slots=['e']+list(map(str,range(1,32)))
        outs=['x']*x
        k=main.native.menu(slots,outs)
        values=np.full(len(k),100.)
        if not x:values[1]=1
        if x:values[32]=50
        rows.append((str(i),slots,outs,k,values))
    return NS(seed=seed,passed=True,rows=rows,ids=tuple(str(i) for i in range(5)))
q=np.random.Generator(np.random.PCG64(20261115))
idx=np.vstack([q.integers(0,5,size=(n,5)) for n in (2000,18000)])
answer=ordinary(NS(core=main,three=three),view(20261006),view(20261007),idx,1e-9)
assert answer.deletion is None and answer.swap==1 and np.nanmin(answer.prefix)==np.nanmax(answer.prefix)==1
print('PASS. 5 manufactured scalar rows. L=0 deletion excluded; legal Hdel=0 missing ratio; swap prefix preserved.')
