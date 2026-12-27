# Same synthetic menus as compare28, no loader or production objects.
import ast,hashlib,sys,math,time
from pathlib import Path
import numpy as np
base=Path('cl1324_keyan10/dense/numeric_a02_r2')
src=next(base.rglob('main_candidate_CL1318.py'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c'
def need(v,k):
    if not v:raise ValueError(k)
a,=[n for n in ast.parse(src.read_text()).body if getattr(n,'name','')=='reconcile']
exec(compile(ast.Module(body=[a],type_ignores=[]),str(src),'exec'))
print(sys.version,np.__version__)
for L in (29,30,31):
    rng=np.random.default_rng(2500)
    n=32+31*L
    menus=rng.normal(size=(15,n,30,2))
    truth=rng.normal(size=(15,30,2))
    elapsed=[0]*4
    for i in range(15):
        Y=np.stack([menus[(i+j)%15] for j in range(6)],axis=1)
        y=truth[i]
        rows=[(('R',j),xy,[.1,.1,.2,.1,.2,.3],5) for j,xy in enumerate(Y)]
        start=time.monotonic_ns()
        aa=[float(1000*np.linalg.norm(x[1][5]-y,axis=1).mean()) for x in rows]
        bb=[(1000*np.linalg.norm(x[1]-y,axis=2).mean(axis=1)).tolist() for x in rows]
        elapsed[0]+=time.monotonic_ns()-start
        scene=dict(actions=[list(x[0]) for x in rows],top1=[5]*n,action_ade=aa,mode_ade=bb,minADE6=list(map(min,bb)))
        start=time.monotonic_ns()
        assert reconcile(scene,(rows,),y)==n
        elapsed[1]+=time.monotonic_ns()-start
        start=time.monotonic_ns()
        yy=y.tolist()
        fast=[]
        for k,(key,xy,scores,_) in enumerate(rows):
            top=max(range(6),key=scores.__getitem__)
            need(list(key)==scene["actions"][k] and top==scene["top1"][k],"key")
            j=[math.fsum(map(math.hypot,dx.tolist(),dy.tolist()))*1000/30 for dx,dy in (xy-y).transpose(0,2,1)]
            for p,q in zip(j+[j[top],min(j)],scene["mode_ade"][k]+[scene["action_ade"][k],scene["minADE6"][k]]):
                need(math.isclose(p,q,rel_tol=1e-12,abs_tol=1e-8),"independent ADE")
            fast.append(j)
        elapsed[2]+=time.monotonic_ns()-start
        if i==0:
            literal=[[math.fsum(math.hypot(a-b,c-d) for (a,c),(b,d) in zip(mode,y))*1000/30 for mode in xy] for xy in Y]
            assert np.array(literal).tobytes()==np.array(fast).tobytes()
        start=time.monotonic_ns()
        a2=(1000*np.linalg.norm(Y[:,5]-y,axis=2).mean(axis=1)).tolist()
        b2=(1000*np.linalg.norm(Y-y,axis=3).mean(axis=2)).tolist()
        elapsed[3]+=time.monotonic_ns()-start
        assert np.array(a2).tobytes()==np.array(aa).tobytes() and np.array(b2).tobytes()==np.array(bb).tobytes()
    print(L,n*15,elapsed,'sec at 3x3299254', [round(x*3*3299254/(15*n)/1e9,3) for x in elapsed],flush=True)
