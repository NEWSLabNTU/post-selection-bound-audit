"""CL1286 source extract, no 06 loader or runtime import."""
import math
import numpy as np
from downstream import need as require
def schema(x,n):
    # M2 06. adapter.read_shard validates uint8 vector side_json before popping it.
    spec={"traj":("<f4",(n,64,30,2)), "probs":("<f4",(n,64)), "kept_ids":("<i8",(n,6)),
          "kept_traj":("<f4",(n,6,30,2)), "top1":("<i2",(n,)),
          "a_type":("|i1",(n,)), "o_slot":("<i2",(n,)), "i_index":("<i4",(n,)),
          "w_center_objects_world":("<f4",(10,)), "w_map_center":("<f4",(3,)),
          "w_track_index_to_predict":("<i8",())}
    require(set(x)==set(spec),"field set")
    for k,(d,shape) in spec.items():
        require((x[k].dtype.str,x[k].shape)==(d,shape),"dtype or shape "+k)

def stat(v):
    return [len(v),float(v.max()*1000) if len(v) else None,int((v>1.e-4).sum()),int((v>1.e-3).sum())]
def compare(x,y):
    n=len(x["top1"])
    r=np.arange(n)
    p,q=x['top1'].astype(int),y['top1'].astype(int)
    i,j=x['kept_ids'].astype(int),y['kept_ids'].astype(int)
    require(i.min()>=0 and i.max()<64 and j.min()>=0 and j.max()<64,'kept')
    a=x['traj'].astype(np.float64)
    t=y['traj'].astype(np.float64)
    d=np.abs(a-t).max((2,3))
    u=a[r,p]-t[r,q]
    wm=np.linalg.norm(u,axis=2).mean(1)*1000
    w=stat(np.abs(u).max((1,2)))
    o=stat(np.abs(a[r[:,None],i]-t[r[:,None],j]).max((1,2,3)))
    same=(i[:,:,None]==j[:,None,:]).any(2)
    cross=np.where(same,d[r[:,None],i],-1).max(1)
    order=int((i!=j).any(1).sum())
    sets=int((np.sort(i,axis=1)!=np.sort(j,axis=1)).any(1).sum())
    def gap(z,l):
        a=np.sort(z['probs'][l].astype(np.float64))
        return float(a[-1]-a[-2])
    flips=[[int(l),int(p[l]),int(q[l]),gap(x,l),gap(y,l)] for l in np.flatnonzero(p!=q)]
    return dict(all64=stat(d.max(1)),winner=w,ordered=o,shared=stat(cross[cross>=0]),flips=flips,
                order=order,sets=sets,event=int(bool(flips or order or w[3] or o[3])),Wmax=float(wm.max()),Asum=float(wm.sum()))

def outliers(x,y):
    q=x['traj'].astype(np.float64)
    s=y['traj'].astype(np.float64)
    d=np.abs(q-s)
    ans=[]
    for j in np.flatnonzero(d.max(axis=(1,2,3))>1e-3):
        w1,w2=int(x['top1'][j]),int(y['top1'][j])
        r1,r2=x['kept_ids'][j],y['kept_ids'][j]
        mode,t,coord=(int(v) for v in np.unravel_index(d[j].argmax(),d[j].shape))
        hits=np.flatnonzero(d[j].max((1,2))>1e-3).tolist()
        ans.append(dict(action0=int(j),key=[int(x[u][j]) for u in ('a_type','o_slot','i_index')],
            peak_mm=1000*float(d[j,mode,t,coord]),mode0=mode,t0=t,xy='xy'[coord],affected=hits,
            touches_top=any(v in (w1,w2) for v in hits),touches_six=any(v in r1 or v in r2 for v in hits),
            winner_mm=1000*float(np.max(np.abs(q[j,w1]-s[j,w2]))),
            six_mm=1000*float(np.max(np.abs(q[j,r1]-s[j,r2])))))
    return ans

def total(rows):
    z=dict(windows=len(rows),actions=sum(r['all64'][0] for r in rows),
           winner_changes=sum(len(r['flips']) for r in rows),
           order_changes=sum(r['order'] for r in rows),set_changes=sum(r['sets'] for r in rows))
    for k in ('winner','ordered','shared','all64'):
        z[k]=[sum(r[k][0] for r in rows),max((r[k][1] for r in rows if r[k][0]),default=None),
              sum(r[k][2] for r in rows),sum(r[k][3] for r in rows)]
    z.update(A_mm=math.fsum(r['Asum'] for r in rows)/z['actions'],
             W_mm=math.fsum(r['Wmax'] for r in rows)/z['windows'])
    return z
