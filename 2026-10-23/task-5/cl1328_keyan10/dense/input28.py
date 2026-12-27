# Size-correct synthetic only. Time the retained input check and world
# reduction. No labels or native files. Feature generation not included.
from pathlib import Path
from contextlib import ExitStack
from types import SimpleNamespace as NS
import math,ast,time,sys,os,fcntl,ctypes,hashlib,json
import numpy as np
base=Path("cl1324_keyan10/dense/numeric_a02_r2")
pins=json.loads((base/'FILES.json').read_bytes())
def require(x,*a):
    if not x:raise ValueError(a)
check=need=require
def use(n,names):
    f=next(base.rglob(n))
    assert hashlib.sha256(f.read_bytes()).hexdigest()==pins[f.relative_to(base).as_posix()]
    a=ast.parse(f.read_bytes())
    b=[i for i in a.body if getattr(i,'name','') in names.split()]
    assert len(b)==len(names.split())
    exec(compile(ast.Module(body=b,type_ignores=[]),str(f),'exec'),globals())
use('reader_r2.py','menu finite prepare_scene')
use('main_candidate_CL1318.py','reconcile')
use('bank19.py','Bank')
model=NS(slots=31,features=(),order=True,modes=6,adapter='sqlite')
tick=time.monotonic_ns
print(sys.version,np.__version__)
for L in (29,30,31):
    data=np.random.default_rng(2500)
    m=dict(slots=list(range(32)),outside=list(range(32,32+L)),origin=np.zeros(2),heading=.2)
    keys=list(menu(m['slots'],m['outside'],model))
    n=len(keys)
    tm=[0]*6
    with ExitStack() as stack:
        bank=Bank(stack)
        idx=[]
        for _ in range(15):
            Y=data.normal(size=(n,6,30,2))
            scores=data.uniform(size=(n,6))
            idx.append(bank.add([(key,p,q,int(q.argmax())) for key,p,q in zip(keys,Y,scores)]))
        check(bank.size==15*n*367*8)
        fcntl.fcntl(bank.fd,1033,15)
        for loc in idx:
            start=tick()
            rows=[(k,row[:360].reshape(6,30,2),row[360:366],int(row[366])) for k,row in zip(keys,bank.get(loc))]
            pack=prepare_scene(m,rows,model)
            tm[0]+=tick()-start
            rows,o,rot,*_=pack
            gt=data.normal(size=(30,2))
            start=tick()
            aa=[float(1000*np.linalg.norm(xy[top]-gt,axis=1).mean()) for _,xy,_,top in rows]
            bb=[(1000*np.linalg.norm(x[1]-gt,axis=2).mean(axis=1)).tolist() for x in rows]
            tm[1]+=tick()-start
            start=tick()
            points=np.stack([x[1] for x in rows])
            top_idx=[x[-1] for x in rows]
            a2=(1000*np.linalg.norm(points[np.arange(n),top_idx]-gt,axis=2).mean(axis=1)).tolist()
            b2=(1000*np.linalg.norm(points-gt,axis=3).mean(axis=2)).tolist()
            tm[2]+=tick()-start
            check(np.asarray(aa).tobytes()==np.asarray(a2).tobytes() and np.asarray(bb).tobytes()==np.asarray(b2).tobytes())
            s=dict(actions=list(map(list,keys)),top1=top_idx,action_ade=aa,mode_ade=bb,minADE6=list(map(min,bb)))
            start=tick()
            check(reconcile(s,pack,gt)==n)
            tm[3]+=tick()-start
            start=tick()
            out=[]
            for k,(key,xy,scores,_) in enumerate(rows):
                top=max(range(6),key=scores.__getitem__)
                need(list(key)==s["actions"][k] and top==s["top1"][k],"key")
                j=[math.fsum(map(math.hypot,dx.tolist(),dy.tolist()))*1000/30 for dx,dy in (xy-gt).transpose(0,2,1)]
                for p,q in zip(j+[j[top],min(j)],s["mode_ade"][k]+[s["action_ade"][k],s["minADE6"][k]]):
                    need(math.isclose(p,q,rel_tol=1e-12,abs_tol=1e-8),"independent ADE")
                out.append(j)
            tm[4]+=tick()-start
            literal=[[math.fsum(math.hypot(a-b,c-d) for (a,c),(b,d) in zip(mode,gt))*1000/30 for mode in xy] for _,xy,_,_ in rows]
            check(np.asarray(out).tobytes()==np.asarray(literal).tobytes())
            start=tick()
            paths=np.array([(xy[top]-o)@rot for key,xy,_,top in rows if key[0]!='O'])
            tm[5]+=tick()-start
    print(json.dumps(dict(L=L,actions=15*n,ns=tm,full=[x*3*3299254/(15*n)/1e9 for x in tm],equal=True)),flush=True)
