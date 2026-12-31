"""Only local, new wholly artificial teacher worlds. No external data API."""
from pathlib import Path
import hashlib
import numpy as np
D=Path(__file__).resolve().parent
R=D/'records'
ID='K11W4-28C-P4000-Z3-20261228'
SEEDS=(280721113,280721139,280721177)
PERM=280721091
BANK=280721243
DRAW=280721291
N=4000
COUNT=2000
WORLDS=('binary','continuous','positive_scale')
def rng(seed):
    return np.random.Generator(np.random.PCG64(seed))
def sha(a):
    return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()
def source():
    # 5 folds x 10 speed tiers x 40 prototypes x 2 scenes per pair.
    perm=rng(PERM).permutation(N//2)
    group=np.repeat(perm//40,2)
    fold=group//10
    speed=group%10
    sign=np.tile([-1.,1.],N//2)
    proto=np.array([[[3.,4.],[-4.,3.]]*15])
    scenes=np.arange(N,dtype=np.int64)
    z=[]; g=[]
    for s in SEEDS:
        r=rng(s)
        z.append(np.repeat(r.uniform(-1.,1.,N//2),2))
        g.append(sign*np.repeat(1.-r.random(N//2),2))
    draws=rng(DRAW).integers(0,N,(COUNT,N),dtype=np.int32)
    return dict(identifier=np.array(ID),scenes=scenes,pair=perm,fold=fold,speed=speed,
                sign=sign,proto=proto,z=np.stack(z),gate=np.stack(g),draws=draws)
def build(d,w,k):
    assert w in WORLDS
    z=d['z'][k]
    g=d['gate'][k] if w=='continuous' else d['sign']
    f0=np.zeros((N,29))
    f0[:,0]=g; f0[:,1]=z
    ps=np.broadcast_to(d['proto'].reshape(1,60),(N,60))
    x=np.column_stack((f0,ps,d['speed']))
    length=1.+.75*z if w=='positive_scale' else np.ones(N)
    teacher=d['proto']*((g>0)*length)[:,None,None]
    return x,teacher,teacher.copy()
if __name__=='__main__':
    from datetime import datetime,timezone
    d=source()
    print('created',datetime.now(timezone.utc).isoformat(),ID,'PCG64',PERM,SEEDS,BANK,DRAW)
    with (R/'sample28c.npz').open('xb') as f:np.savez(f,**d)
    for name,a in d.items():print('input',name,a.shape,a.dtype,sha(a))
    for w in WORLDS:
        for k in range(3):
            x,y,u=build(d,w,k)
            print('input',w,k,sha(x),sha(y),sha(u))
    print('sample_sha256',hashlib.sha256((R/'sample28c.npz').read_bytes()).hexdigest())
