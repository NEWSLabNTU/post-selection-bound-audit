"""Local review source. Table check on the same authorized, in-memory per-record stream.
No opener, target access, execution authority, or cross-model use of another model's records.
"""
import math
from statistics import median
import numpy as np

def require(ok):
    if not ok:raise ValueError('MTR training calibration mismatch')

def dual_table(rows,main,cut_atol,value_atol):
    for v in (cut_atol,value_atol):require(math.isfinite(v) and v>=0)
    keys=set(); records=[]
    def collect():
        for r in rows:
            k,v,e=r[:3]
            require(k not in keys and math.isfinite(v) and v>=0)
            keys.add(k)
            x=np.array(e,dtype=np.float64,copy=True)
            require(x.shape==(30,2) and np.isfinite(x).all())
            if v>=0.5:records.append((float(v),x))
            yield r
    cuts,values,count=main.table(collect())
    speeds=sorted(v for v,_ in records)
    require(len(speeds)>=50)
    def linear(q):
        pos=(len(speeds)-1)*(q/10)
        i=int(pos);frac=pos-i
        a,b=speeds[i:i+2]
        return a+(b-a)*frac if frac<.5 else b-(b-a)*(1-frac)
    checkcuts=[linear(j) for j in range(1,10)]
    require(np.shape(cuts)==(9,) and np.shape(values)==(10,30,2) and np.shape(count)==(10,))
    require(np.isfinite(cuts).all() and np.isfinite(values).all())
    require(all(abs(float(x)-y)<=cut_atol for x,y in zip(cuts,checkcuts)))
    bins=[[] for _ in range(10)]
    for v,x in records:
        j=sum(v>=t for t in checkcuts)
        require(j==int(np.searchsorted(cuts,v,side='right')))
        bins[j].append(x)
    for j,group in enumerate(bins):
        require(len(group)==count[j] and len(group)>=5)
        for t in range(30):
            for d in range(2):
                ref=median(float(x[t,d]) for x in group)
                require(abs(ref-float(values[j,t,d]))<=value_atol)
    return cuts,values,count
