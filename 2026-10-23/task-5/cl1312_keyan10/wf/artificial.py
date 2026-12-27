"""Proposed reproducible unit fixture. Entirely invented. Not a formal run.
No thresholds for empirical effects. Bind the exact review version before use.
"""
import hashlib
from types import SimpleNamespace as NS
import numpy as np

def build(tolerance):
    # 5 outer folds x 10 speed groups x 20 replicates. Grouped scramble
    # maps each sign equally often to both recipient signs, without fixed points.
    bins=[[] for _ in range(5)]
    i=0
    while min(map(len,bins))<200:
        key='CL1312-invented-%05d'%i;i+=1
        lane=int(hashlib.sha256(('womd-fold-v1|'+key).encode()).hexdigest(),16)%5
        if len(bins[lane])<200:bins[lane].append(key)
    ids=tuple(x for b in bins for x in b)
    rank={s:k for k,s in enumerate(sorted(ids,key=str.encode))}
    g=np.arange(1000)//20%10
    speed=np.arange(1,11,dtype=float)[g]
    sign=np.where(np.arange(1000)%20<10,-1.,1.)
    q=(np.arange(1000)//20)*20+(np.arange(1000)+5)%20
    z=np.zeros((1000,30,2));z[:,:,0]=.15+speed[:,None]*.007
    z[:,:,1]=.02*np.sin(np.arange(1000)[:,None]*1.137+np.arange(30)[None,:]*.37)
    d=np.zeros_like(z);d[:,:,0]=sign[:,None]*.08
    table=np.zeros((10,30,2));table[:,:,0]=-.05
    train=(np.arange(1.5,11.,1.),table)
    def generate():
        for i,s in enumerate(ids):
            a=np.zeros((32,21,37),np.float32);mask=np.ones((32,21),bool)
            a[:,:,6]=a[:,:,34]=1
            a[1:,:,0]=np.arange(1,32)[:,None]
            a[1:,:,1]=sign[i]
            a[0,:,0]=(np.arange(21)-20)*speed[i]/10
            a[0,:,35]=speed[i]
            slots=['ego']+['agent%02d'%j for j in range(1,32)]
            outs=['out0','out1']
            def obj(k,name):
                return dict(rank=k,current_valid=True,current_distance=float(np.hypot(k,1)),
                            track_id=name,history_valid_frames=21,object_type='VEHICLE')
            stage=dict(context=[obj(k,slots[k]) for k in range(1,32)],
                       outside=[obj(32+j,name) for j,name in enumerate(outs)])
            menu=[(0,-1,-1,None,None)]+[(1,k,-1,slots[k],None) for k in range(1,32)]
            menu.extend((2,k,j,slots[k],u) for k in range(1,32) for j,u in enumerate(outs))
            m=NS(sid=s,superset_index=i,lexical=rank[s],slots=slots,outs=outs,ego='ego',physical=menu,
                 stage=stage,objects=stage,selected_ids={slots[2],'out0'},
                 history=dict(s0_obj_trajs=a,s0_obj_trajs_mask=mask))
            n=len(menu)
            y=np.zeros((n,6,60,5),np.float32)
            y[:,:,:,1]=np.arange(6)[None,:,None]*.05
            for k in range(32,n):
                y[k,:,:,0]=(.08 if k%2 else -.08)+(k//2-25)*.0001
            p=np.tile(np.asarray([.50,.20,.12,.09,.06,.03],np.float32),(n,1))
            f=dict(top1=np.zeros(n,np.int16),trajectory=y,probability=p)
            cv=np.arange(1,31)[:,None]*(a[0,20,:2].astype(float)-a[0,19,:2].astype(float))
            yield m,f,cv,np.zeros((31,30,2),float)
    rng=np.random.Generator(np.random.PCG64(20261115))
    draws=np.vstack([rng.integers(0,len(ids),size=(n,len(ids))) for n in (2000,18000)])
    return NS(ids=ids,origin=tuple(range(len(ids))),seed=20261006,cuts=(21,21),
              tolerance=tolerance,background=z,increment=d,permutation=q,
              train=train,draws=draws,new_artificial_rows=generate)
