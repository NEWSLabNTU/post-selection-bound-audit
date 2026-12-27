"""CL1327 PC synthetic timing only. Run from T5 in local Linux with python3 -IB.
Reuses CL1325 verify25 menu/action pattern and cross25 normal-array fixture.
No host connection, data provider, table, model, or production run.
"""
from pathlib import Path
import hashlib, contextlib, os, sys, time, importlib.util, json, fcntl
from types import SimpleNamespace as NS
import numpy as np

root=Path('cl1324_keyan10/dense/numeric_a02_r2')
here=Path(__file__).resolve().parent
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def check(b):
    if not b: raise ValueError('input, seal or paired output mismatch')
pins={'fixed19.py':'9e3993808f289501776247d7820c321ec05bc0972ca74f13bfad7fbb22730553',
      'targets19.py':'7991b369a54f8d492a67325eed0dc20221ff74d89fea9219e2c8b08ff2f1db8b',
      'bank19.py':'8c8aca011b5de95f48ab8ddf290e669f4180df668e71181c5a2eb6ee2fab84b1',
      'k6_method18.py':'57c284483f060090ea76d1bbbccf59bb528010d48d519e8c6041aea3643a39bb'}
for name,h in pins.items():check(sha(root/'k6r3'/name)==h)
candidate=here/'k6r3/fixed19.py'
check(sha(candidate)=='b177bca95ed7159073c696d2b664f1cb39f0b886d7409c34603ec9fd760fbff7')
sys.path.insert(0,str(root.resolve()))
from k6r3 import fixed19 as old
from k6r3.bank19 import Bank
from k6r3.targets19 import Window
spec=importlib.util.spec_from_file_location('k6r3.fixed27',candidate)
new=importlib.util.module_from_spec(spec)
spec.loader.exec_module(new)
def emit(**kw):print(json.dumps(kw,sort_keys=True),flush=True)
emit(scope='synthetic capture only',script=sha(Path(__file__)),python=sys.version,numpy=np.__version__,
     system=os.uname().release,prior=pins,candidate=sha(candidate))
rng=np.random.default_rng(2500)
N=5858
class CountBank(Bank):
    calls=0
    consumed=0
    def get(self,index):
        self.calls+=1
        self.consumed+=index[1]
        return super().get(index)
class Sample:
    local=Window.local
    def __init__(self,i,bank,z,d):
        self.bank=bank
        self.origin=np.array([2.,-3.])
        self.rot=np.array([[.8,-.6],[.6,.8]])
        l=1+(i%2) if i<13 else 0
        self.keys=[('S0',-1,-1)]+[('D',u,-1) for u in range(1,32)]+[('R',u,j) for u in range(1,32) for j in range(l)]+[('O',u,-1) for u in range(1,32)]
        self.pick=0 if i%2 and l else -1
        self.kinds=np.array([2 if k[0]=='R' else 0 for k in self.keys])
        rows=[]
        for r,key in enumerate(self.keys):
            top=(i+r)%6
            scores=np.zeros(6)
            scores[top:top+2]=1.
            xy=np.zeros((6,30,2))
            xy[top]=(z+(d if r==32 else 0.))@self.rot.T+self.origin
            rows.append((key,xy,scores,top))
        self.index=bank.add(rows)
        self.xy=np.stack([(xy[top]-self.origin)@self.rot for _,xy,_,top in rows])
        self.menu=[list(k) for k in self.keys]
def run(seed,view,order):
    with contextlib.ExitStack() as stack:
        bank=CountBank(stack)
        y,r,c,d=rng.normal(size=(4,N,30,2))
        c[::3]=0;d[::5]=0
        templates=[Sample(i,bank,y[i]+r[i],d[i]) for i in range(15)]
        # Small synthetic memfd, not the production-sized bank. Apply all four Linux seals.
        check(fcntl.fcntl(bank.fd,1033,15)==0 and fcntl.fcntl(bank.fd,1034)==15)
        lookup={i:templates[i%15] for i in range(N)}
        scenes=[dict(id=i,fold=i%5,index=i,lexical=i,actions=t.menu) for i,t in lookup.items()]
        actions=[dict(kind=t.kinds,Y=t.xy) for t in lookup.values()]
        picks=np.array([t.pick for t in lookup.values()])
        acted=picks>=0
        delta=np.stack([t.xy[32]-t.xy[0] if t.pick>=0 else np.zeros((30,2)) for t in lookup.values()])
        ade=lambda z:1000*np.linalg.norm(z,axis=2).mean(1)
        res=NS(s_choice=picks,acted={'S|F0':acted,'N6|F0':np.any(c!=0,axis=(1,2))},baseline=ade(r),
               totals={'N6|F0':ade(r-c),'S|F0':ade(r+delta)})
        debug=dict(Rout=r,c6_out=c,act6=res.acted['N6|F0'])
        times={};results={};counts={};sizes={}
        for label in order:
            cap={'old':old,'new':new}[label].Capture(seed,lookup)
            bank.calls=bank.consumed=0
            start=time.monotonic_ns()
            cap(view,debug,res,scenes,actions,y)
            times[label]=time.monotonic_ns()-start
            counts[label],sizes[label]=bank.calls,bank.consumed
            results[label]=cap.fixed[view]
        a,b=results['old'],results['new']
        check((a.key,a.acted)==(b.key,b.acted))
        check(counts=={'old':N+a.acted,'new':N})
        digest=hashlib.sha256()
        for field in ['y','r','c','d','other','diag']:
            left,right=(getattr(obj,field) for obj in (a,b))
            check(left.shape==right.shape and left.dtype==right.dtype and left.tobytes()==right.tobytes())
            digest.update(left.tobytes())
        emit(seed=seed,view=view,windows=N,acted=a.acted,order=order,elapsed_ns=times,reads=counts,bytes=sizes,
             template_bytes=bank.size,byte_equal=True,joined_sha256=digest.hexdigest())
        return times
total={'old':0,'new':0}
for ix,view in enumerate(('F0-29','F0-36-weight6')):
    for si,seed in enumerate((20261006,20261007,20261008)):
        pair=run(seed,view,['old','new'] if (ix+si)%2==0 else ['new','old'])
        for k,v in pair.items():total[k]+=v
emit(pairs=6,total_ns=total,saved_ns=total['old']-total['new'],ratio=total['old']/total['new'])
