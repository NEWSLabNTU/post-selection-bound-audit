"""Invented axes only. No storage or conversion from an old sample."""
from hashlib import sha256
import numpy as np

def artificial(w,live_each=2,shift=0):
    wf=w.wf_modules()[0]
    buckets=[[] for _ in range(5)]
    for i in range(5000):
        k='local-29i-%d-%05d'%(shift,i)
        g=int(sha256(('womd-fold-v1|'+k).encode()).hexdigest(),16)%5
        if len(buckets[g])<live_each+int(g==0):buckets[g].append(k)
        if sum(map(len,buckets))==5*live_each+1:break
    keys=tuple(buckets[g][j] for j in range(live_each) for g in range(5))+(buckets[0][-1],)
    def make(i,j):
        live=i<len(keys)-1
        slots=tuple(range(32)) if live else (0,1)
        outside=(51,) if live else ()
        a=(('S0',None,None),)+tuple(('D',x,None) for x in slots[1:])+tuple(('R',x,y) for x in slots[1:] for y in outside)
        top=np.full((len(a),30,2),float(j*4+i)/8.)
        top[1:32,:,1]+=32.
        top[32:,:,0]-=(j+1)/8.
        x=np.zeros(36)
        x[18:21]=(.32 if live else .01,.01 if live else 0.,1.+(i//5)%2)
        x[23]=float(i+1+j)/32.
        return dict(key=keys[i],fold=wf.fold_of(keys[i]),slots=slots,outside=outside,actions=a,top_m=top,x=x)
    data=dict(cell='Wayformer',columns=wf.COLUMNS,axis=keys,
              seeds=tuple((tag,tuple(make(i,j) for i in range(len(keys)))) for j,tag in enumerate(('06','07','08'))))
    view=w.link.View('Wayformer','F0',wf.COLUMNS,keys,tuple('local-anchor-'+k for k in keys))
    return data,view
