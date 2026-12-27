"""Inside the authenticated F/C stream only. No file access. Call once per ordered
pair AFTER verifying the production action menu, index, shapes, metadata and arm order.
Use the original union_witness_for_future_windows, or None to derive the three masks.
Leave segment=None if no authenticated checkpoint boundaries. No per-window export.
"""
import numpy as np

def need(b):
    if not b: raise ValueError('MT30 integrity')

class Audit:
    def __init__(self):
        self.out={k:0 for k in ('windows','replaceable_windows','actions','unique_max_actions','outside','S0_outside','S0_replaceable_outside','outside_unique_max')}
        self.gaps=[]
        self.totals={}
    def push(self,ordinal,x,y,batches,*,s0,rep,segment=None,union=None):
        need(ordinal==self.out['windows'] and segment in (None,'before','after','at'))
        n=len(x['probs'])
        need(n>0 and list(batches)==[128]*(n//128)+([n%128] if n%128 else []))
        need(x['a_type'][0]==s0 and np.count_nonzero(x['a_type']==s0)==1)
        for f in ('a_type','o_slot','i_index'):need(np.array_equal(x[f],y[f]))
        replaceable=bool(np.any(x['a_type']==rep))
        r=np.arange(n)
        for z in (x,y):
            p=z['probs'];i=z['kept_ids']
            need(p.shape==(n,64) and i.shape==(n,6) and z['traj'].shape==(n,64,30,2))
            need(np.isfinite(p).all() and np.min(p)>=0 and np.allclose(p.sum(1),1,rtol=0,atol=1e-6))
            need(i.dtype.kind in 'iu' and np.min(i)>=0 and np.max(i)<64)
            need(np.all(np.diff(np.sort(i.astype(int),axis=1),axis=1)>0))
            need(np.array_equal(p.argmax(1),z['top1']))
            need(np.array_equal(z['traj'][r[:,None],i],z['kept_traj']))
        a,b=x['top1'],y['top1']
        i,j=x['kept_ids'],y['kept_ids']
        p,q=x['probs'].astype(np.float64),y['probs'].astype(np.float64)
        miss=~(i==a[:,None]).any(1)
        uniq=(p==p.max(1,keepdims=True)).sum(1)==1
        v=[1,int(replaceable),n,uniq.sum(),miss.sum(),miss[0],miss[0] and replaceable,(miss&uniq).sum()]
        for key,num in zip(self.out,v):self.out[key]+=int(num)
        flip=a!=b;order=(i!=j).any(1)
        sets=(np.sort(i,axis=1)!=np.sort(j,axis=1)).any(1)
        gaps=[]
        for l in np.flatnonzero(flip):
            fg,cg=[float(np.diff(np.sort(arr[l])[-2:])[0]) for arr in (p,q)]
            dp=float(np.max(np.abs(p[l]-q[l])))
            need(fg<=2*dp and cg<=2*dp)
            gaps.append([fg,cg,dp])
        self.gaps.extend(gaps)
        if union is None:
            f=x['traj'].astype(np.float64);c=y['traj'].astype(np.float64)
            need(np.isfinite(f).all() and np.isfinite(c).all())
            above=np.column_stack([np.max(np.abs(f[r,a]-c[r,b]),axis=(1,2)),
                np.max(np.abs(f[r[:,None],i]-c[r[:,None],j]),axis=(1,2,3)),
                np.max(np.abs(f-c),axis=(1,2,3))])>0.001
        else:
            above=np.zeros((n,3),bool);seen=set()
            for l,vals in union:
                need(0<=l<n and l not in seen and len(vals)==3 and np.isfinite(vals).all() and max(vals)>1)
                seen.add(l); above[l]=np.array(vals)>1
        u,v,w=above.T
        pos=r%128
        flags=np.stack([u,v,w,flip,order,sets,u&~flip,v&~order,w&~order,w&~sets,w&flip,w&order,w&sets],axis=1)
        def group(key,mask):
            acc=self.totals.setdefault(key,np.zeros(14,dtype=np.int64))
            acc[0]+=int(mask.sum());acc[1:]+=flags[mask].sum(0)
        group('all',r>=0)
        group('segment.'+(segment or 'unknown'),r>=0)
        group('tail',r>=n-n%128);group('full',r<n-n%128)
        for l in np.unique(pos):group('position.'+str(l),pos==l)
    def finish(self,windows=5858,actions=3150786):
        d=self.out
        need(d['windows']==windows and d['actions']==actions==int(self.totals['all'][0]))
        need(len(self.gaps)==int(self.totals['all'][4]))
        return dict(**d,hold_N4=bool(d['S0_replaceable_outside'] or d['outside_unique_max']),
          columns='n winner ordered all64 flips reorder sets winner_same ordered_same all64_same_order all64_same_set all64_flip all64_order all64_set'.split(),
          counts={k:v.tolist() for k,v in self.totals.items()},gap_F_C_maxdiff=self.gaps)

class Census(Audit):
    def __init__(self,segments=None):
        super().__init__()
        self.segments=segments
        need(segments is None or len(segments)==5858)
    def push(self,k,item,w,x,u,y,v):
        need(w['formal_batches']==u['batches'] and v['batches']==[1]*w['n_actions'])
        need(w['n_actions']==len(x['a_type'])==len(y['a_type']))
        need(bool(item['meta']['cand_ids'])==bool(np.any(x['a_type']==2)))
        super().push(k,x,y,u['batches'],s0=0,rep=2,segment=None if self.segments is None else self.segments[k])
