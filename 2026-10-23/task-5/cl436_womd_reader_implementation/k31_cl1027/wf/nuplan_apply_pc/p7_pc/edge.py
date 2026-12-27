"""Fabricated metrics only. Exercise five strata, unequal clusters and isolated faults."""
from pathlib import Path
import math,sys,types,json,hashlib
import numpy as np
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
from p7 import P7,POL,R,SEEDS
pkg=sys.modules['days']=types.ModuleType('days')
pkg.__path__=[str(d.parents[4]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/r2')]
from days import adapter
assert hashlib.sha256(Path(adapter.stat.__file__).read_bytes()).hexdigest()=='f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'
rows=[]
for i in range(32):
    t=max(i-2,0)
    rec=str(t) if i!=2 else 'other'
    rows.append(dict(key=str(i),city=adapter.day.CITIES[t%5],vehicle='v',date=str(t),
                     day=str(t),recording=rec,excess=0 if i==31 else 2))
w=[]
for i,r in enumerate(rows):
    L=r['excess']
    n=31 if L else 1
    a=[dict(kind='S0',slot=-1,candidate=-1)]
    a.extend(dict(kind='D',slot=o,candidate=-1) for o in range(1,n+1))
    a.extend(dict(kind='R',slot=o,candidate=c) for o in range(1,n+1) for c in range(L))
    w.append(dict(actions=a,window_id=str(i),slot_ids=list(range(n+1))+[None]*(31-n),candidate_ids=list(range(L))))
packages={}
for s in SEEDS:
    maps={}
    for k in POL:
        g=np.arange(32)<31
        if k=='H_cv_tau0':g[:]=False
        h=k.startswith('H_cv')
        score=np.full(32,-1. if h else 2.)
        t=0. if k=='H_cv_tau0' else -math.inf if k in ('G_direct_forced','H_cv') else 1.
        maps[k]=dict(acted=g,slot=np.where(g,2,0),action_index=np.where(g,2 if k=='P_del' else 35,-1),
                     candidate_index=np.where(g,1,-1),T=np.full(32,0 if h else 1000),score=score,
                     tau=np.full(32,t),source_grid=11,source='synthetic')
    packages[s]=dict(system=s,metadata=dict(rows=rows),windows=w,
                     private=dict(first_round=maps,v0=np.zeros(32),window_id=[r['window_id'] for r in w]))
sink=P7(packages,adapter)
def refuse(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('bad fixture accepted')
bad=maps['G_direct_forced']['action_index']
bad[1]=34
refuse(lambda:P7(packages,adapter))
bad[1]=35
refuse(sink.finish)
for i,r in enumerate(rows):
    for j,s in enumerate(SEEDS):
        a=np.full((len(w[i]['actions']),3),1000.)
        a[1]=0.
        if i!=31:
            a[2]-=[i+1.,2.,4.]
            a[34]-=[-5.,-6.,-7.]
            a[35]-=[i+j+1.,7.,2.]
            if j==2 and i==4:a[35,2]=np.nan
        a.setflags(write=False)
        sink(s,i,r['key'],a,None)
out=sink.finish(coverage={'cities':{'aggregate':dict(qualified=32,active_days=30,no_eval_days=3)}})
json.dumps(out,allow_nan=False)
def arm(k,s=SEEDS[0]):
    return out['policies'][k]['per_system'][str(s)]['statistics']
def avg(k):
    return out['policies'][k]['mean_of_systems']
g=arm('G_direct')
expected=[2.25]+[float(i+1) for i in range(3,31)]+[0.]
assert math.isclose(g['all.U']['value'],sum(expected)/30)
assert math.isclose(g['replaceable.U']['value'],sum(expected)/29)
assert g['all.F']['value']==0 and g['all.regret']['value']==0
assert g['secondary.pw']['value']==7*29/30 and g['secondary.min6']['value']==2*29/30
assert avg('G_direct')['secondary.min6']['value'] is None
assert avg('G_direct')['secondary.min6']['missing_systems']==[SEEDS[-1]]
assert avg('G_direct')['all.U']['band']['usable']
assert 'band' not in avg('G_direct')['MSE.realized']
assert g['B11.spearman']['no_evaluable_days']==3 and np.isclose(g['B11.spearman']['value'],1.)
assert g['acted.min']['value']==1 and g['acted.q0.5']['value']==16
assert g['L1-19.U']['value']==g['replaceable.U']['value'] and 'L0.U' not in g
assert math.isclose(arm('P_del')['all.oracle']['value'],1000*29/30)
assert arm('H_cv_tau0')['concentration.top1']['zero_denominator']==1
assert arm('H_cv_tau0')['acted.min']['value'] is None
assert arm('H_cv_tau0')['all.U']['value']==0
rr=arm(R)
assert math.isclose(rr['event.negative']['value'],29/30/62)
assert math.isclose(rr['all.U']['value'],(sum(expected)-5*29)/30/62)
assert rr['all.F_excess']['value']==0
assert arm('G_direct')['rate.raw']['value']==31/32
assert arm('G_direct')['rate.day']['value']==29/30
print('PASS five cities 30 active days plus 3 absent, unequal windows/recordings, 10000 replicates, physical row 35, zero extension, random shares, isolated min6 fault, strict gate, suppression, rejected wrong row and partial finish')
