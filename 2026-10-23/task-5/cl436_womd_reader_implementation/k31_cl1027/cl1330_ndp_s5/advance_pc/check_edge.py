"""Only administrative control flow. Real bucket loop, no reader fit or input."""
from pathlib import Path
from types import SimpleNamespace as NS
from hashlib import sha256
from time import monotonic_ns
import sys,json,os
p=Path(__file__).resolve().parent
repo=p.parents[3]
q=repo/'cl1330_keyan10/ndp'
sys.path[:0]=[str(p),str(p.parent/'conditional_a02/code'),str(p.parent),str(q)]
from first_bucket import Claim,headroom,Limits,Hold,first,BUCKETS,READER,P0
assert sha256((q/'s5_buckets_pc.py').read_bytes()).hexdigest()==BUCKETS
assert sha256((p.parent/'retained107/FILES.sha256').read_bytes()).hexdigest()==READER
import s5_buckets_pc as b
from retained107 import engine as e

def exercise(mode,room,priority):
    calls=[]; receipts=[]
    def stub(main,boundary,f,cfg,ordered,dbs,plants,g,base,evidence,eps):
        calls.append(g)
        if g==P0:
            base.update(draw=1,passing=e.SEEDS)
            for s in e.SEEDS:
                for v in e.VIEWS:base[s,v]=NS(identity=(s,v,1))
        f.seen=list(e.SEEDS)
        f.targets={s:NS(y={}) for s in e.SEEDS}
        return dict(views=6,passing=e.SEEDS,retained=dict.fromkeys(e.SEEDS))
    eng=NS(one=stub,**{k:getattr(e,k) for k in ('groups','SPEC','DIRECTED','SEEDS','VIEWS')})
    s=NS(base={},results={},failed=False,dbs=dict.fromkeys(e.SEEDS),plan=e.groups(),evidence=NS(finished=False),
         main=NS(identity=lambda v:sha256(json.dumps(v,sort_keys=True).encode()).hexdigest()),
         ordered=None,plants={seed:NS(desc={}) for seed in e.SEEDS},eps=1.e-6,boundary=None)
    def advance(f,cfg):
        r=stub(None,None,f,cfg,None,None,None,P0,s.base,None,None)
        s.results[P0]=r
        return P0,r
    s.next=advance
    bound=NS(series=s,host=NS(scope='E9'),fixed=dict(model='NDPNet',scope='E9'))
    def confirm(stage):
        assert calls==[P0] and tuple(s.results)==(P0,)
        receipts.append(stage)
        return stage.context,stage.pid,stage.first_pin,room,priority
    try:
        r=first(eng,b,bound,Limits('mock',mode,monotonic_ns(),10**10,200),lambda:125,confirm)
    except Hold:
        assert mode=='integrated' and (room<0 or not priority) and s.failed and calls==[P0]
    else:
        if mode=='integrated':
            assert tuple(calls)==b.partition(e)[1] and len(r[1])==12 and priority and room>=0
        else:assert r is None and calls==[P0]
    assert len(receipts)==calls.count(P0)==1

exercise('integrated',0,True)
exercise('integrated',-1,True)
exercise('integrated',1,False)
exercise('standalone',0,False)
assert headroom(50,[Claim('live',30,(('anon',20),)),Claim('future',40)])==(0,{'live':10,'future':40})
assert headroom(30,[Claim('current',20,(('anon',23),))])[0]==30
try:headroom(50,[Claim('x',20,(('shared',18),)),Claim('y',20,(('shared',18),))])
except ValueError:pass
else:raise AssertionError('duplicate credit')
print('PC control only: one P0, continue/shortfall/priority stop/standalone; dynamic headroom checked')
