"""Inactive in-domain component. No file access or forwarding. Rows and target keys stay private."""
from collections import Counter
from math import isfinite
def need(b):
    if not b:raise ValueError("diagnostic identity")
def choose(seed,rows):
    """Caller verifies original fingerprints and supplies each original diagnostic in order, once."""
    totals={'06':1615,'07':1442}
    selected=[None,None,None]
    frames=[0]*30
    modes=[0]*64
    touched=Counter()
    total=actions=0
    for k,d in zip(range(5858),rows,strict=True):
        need(d['k']==k)
        count,max_mm,_,above=d['counts']['all64']
        actions+=count
        need(type(count) is int and count>0 and len(d['above1'])==above)
        last=-1
        maximum=0
        for a in d['above1']:
            j,p,m,t=a['action0'],a['peak_mm'],a['mode0'],a['t0']
            need(type(j) is int and last<j<count and isfinite(p) and p>1)
            last=j
            need(0<=m<64 and m in a['affected'] and 0<=t<30 and a['xy'] in ('x','y'))
            maximum=max(maximum,p)
            total+=1;frames[t]+=1;modes[m]+=1
            top,six=a['touches_top'],a['touches_six']
            need(type(top) is type(six) is bool)
            touched[(top,six)]+=1
            for i,take in enumerate((True,top,six and not top)):
                if take and (selected[i] is None or p>selected[i][0]):
                    selected[i]=(p,k,j,tuple(a['key']),count,m,t)
        need(not above or maximum==max_mm)
    need(actions==3150786 and total==totals[seed])
    # First in window / action order wins an exact tie. Dedup before batching.
    batches={}
    for role,hit in enumerate(selected):
        if hit is None:continue
        p,k,j,key,n,m,t=hit
        start=128*(j//128)
        batch=(k,start,min(start+128,n))
        v=batches.setdefault(batch,{}).setdefault(j,dict(key=key,mode=m,frame=t,roles=[]))
        v['roles'].append(role)
    need(1<=len(batches)<=sum(map(len,batches.values()))<=3)
    public=dict(actions=actions,over=total,peak_frame=frames,peak_mode=modes,
                touches_top=sum(v for (a,b),v in touched.items() if a),
                touches_six=sum(v for (a,b),v in touched.items() if b),
                touches_both=touched[True,True],groups=len(batches),
                targets=sum(map(len,batches.values())))
    return public,batches

