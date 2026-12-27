"""PC synthetic-only. No service, actual windows, execution ticket or persistence."""
from pathlib import Path
import hashlib,types,sys
import numpy as np
assert sys.flags.optimize==0
root=Path(__file__).resolve().parents[2]
def load(p,h):
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    m=types.ModuleType(p.stem)
    exec(compile(raw,str(p),'exec'),vars(m))
    return m
A=load(Path(__file__).with_name('donor_r3.py'),'2fa8bcbb53e094675088f3d542e3d52f3dcb55784c561a19239ec4b9e2718772')
C=load(root/'wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl240_core.py',
       'bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e')
keys=tuple(x*64 for x in 'faebcd0')
days=('A','A','B','C','D','E','F')
speed=[.5,1.,1.,1.,1.,5.,.49]
n=len(keys)
target=np.zeros((n,30,2))
by={}
for j,s in enumerate(A.SEEDS):
    six=np.zeros((n,6,30,2),np.float32)
    top=np.array([2,1,3,5,0,4,0],np.int16)
    for i,e in enumerate([1,-1,1,-1,0,1,1]):
        six[i,top[i],:,0]=e
        six[i,(top[i]+1)%6,:,0]=2*e
    swaps=[np.zeros((k,30,2),np.float32) for k in [155,0,31,31,31,0,31]]
    swaps[0][-1,:,0]=2.
    swaps[2][:,:,0]=2.
    by[s]=six,top,swaps
out=A.compute(C,keys,days,speed,target,by)
for j,s in enumerate(A.SEEDS):
    r=out[s]
    assert set(r)=={'H','H_nat','pool'}
    assert r['pool'].dtype==bool and r['pool'].tolist()==[True]*5+[False]*2
    six,top,swaps=by[s]
    y0=six[np.arange(n),top].astype(float)
    for i in range(n):
        # Independent scalar reference: constant 1D errors, all donors equally distant in ADE.
        eligible=[d for d in range(5) if d!=4 and days[d]!=days[i]] if i<5 else []
        seq=sorted(eligible+[i],key=lambda k:(abs(y0[k,0,0]),keys[k].encode()))
        pool=sorted(eligible,key=lambda k:(abs(seq.index(k)-seq.index(i)),seq.index(k)))
        rank=sorted(keys,key=str.encode).index(keys[i])
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261208,7,j,rank])))
        x=y0[i,0,0]
        ys=[0.]+([x-y0[pool[k],0,0]*abs(x) for k in rng.integers(0,len(pool),size=20)] if pool else [])
        for arm,actions in [('H',swaps[i]),('H_nat',six[i])]:
            h,hp=r[arm]
            assert h.dtype==hp.dtype==np.float64 and h.shape==hp.shape==(n,)
            values=[1000*max([0.]+[abs(x-u)-abs(float(a)-u) for a in actions[:,0,0]]) for u in ys]
            assert h[i]==values[0]
            if pool:assert hp[i]==sum(values[1:])/20
            else:assert np.isnan(hp[i])
    assert r['H'][0][1]==r['H'][1][1]==0 and r['H'][1][0]==1000
    assert r['H'][0][2]==0 and 0<r['H'][1][2]<1000
for wrong in [keys[:6]+(keys[0],),tuple(str(i) for i in range(n)),keys[:5]]:
    try:A.compute(C,wrong,days,speed,target,by)
    except ValueError:pass
    else:raise AssertionError()
print('PASS synthetic 3 x 7 x 2; scalar reference; reselect per draw, full key ranks, P3 edges, same-day exclusion, zero J, L=0, empty pool, multiple action blocks, duplicate/short support refused.')

N=types.SimpleNamespace
main=N(complete=True,next=n,n=n,keys=[str(i) for i in range(n)],v0=speed,
       packages={},rows={},issues={},data={})
kept=[(y,{}) for y in target]
for s,(six,top,swaps) in by.items():
    main.packages[s]=dict(windows=[])
    main.rows[s]=[];main.issues[s]=[None]*n;main.data[s]=dict(H=out[s]['H'][0])
    for i,r in enumerate(swaps):
        L=len(r)//31
        kinds=['S0']+['D']*(31 if L else 2)+['R']*len(r)
        main.packages[s]['windows'].append(dict(window_id=keys[i],vehicle_day=days[i],
            actions=[dict(kind=k) for k in kinds],candidate_ids=list(range(L))))
        main.rows[s].append(dict(key=str(i),L=L,window_id=keys[i],vehicle_day=days[i]))
        a=len(kinds)
        t=np.zeros((a,6,30,2),np.float32)
        t[0]=six[i];t[32:,4]=r
        u=np.full(a,4,np.int16);u[0]=top[i]
        p=np.eye(6,dtype=np.float32)[u]
        for v in (t,p,u):v.flags.writeable=False
        kept[i][1][s]=t,p,u
mapped=A.from_buffers(main,kept,C)
for s in A.SEEDS:
    for arm in ('H','H_nat','pool'):
        assert np.array_equal(mapped[s][arm],out[s][arm],equal_nan=True)
print('PASS separate retained buffer bridge: ledger ID order differs from metadata order, original physical order preserved.')
