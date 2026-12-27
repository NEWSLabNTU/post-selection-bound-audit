"""Only generated arrays. Actual push/loss, band functions and commit ordering.
Host construction, private commit and predictions are stand-ins, never deploy."""
import csv, hashlib, json, random, sys, types
from collections import Counter
from pathlib import Path
import numpy as np
assert not sys.flags.optimize and sys.flags.isolated and sys.dont_write_bytecode
here=Path(__file__).resolve().parent
w=here.parent
t=w.parents[4]
sha=lambda b:hashlib.sha256(b).hexdigest()
b=(w/'preseal13_22/FILES.tsv').read_bytes()
assert sha(b)=='4ba3316dd8bd42048304f9046d1f2b9faf0140a1f2b922cf74fb5822f7b13eff'
pins={r['t5_relative']:r['sha256'] for r in csv.DictReader(b.decode().splitlines(),delimiter='\t')}
pkg=types.ModuleType('wfdelta')
pkg.__path__=[]
sys.modules[pkg.__name__]=pkg
def load(path):
    p=path.resolve()
    src=p.read_bytes()
    if p.parent==here:
        assert sha(src)=='598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624'
    else:
        assert sha(src)==pins[p.relative_to(t).as_posix()]
    m=types.ModuleType('wfdelta.'+p.stem)
    sys.modules[m.__name__]=m
    m.__package__='wfdelta'
    m.__file__=str(p)
    setattr(pkg,p.stem,m)
    exec(compile(src,str(p),'exec'),vars(m))
    return m
for name in ('day_bands','stat_inference','postlabel_analysis','adapter','inpass'):
    load(w/'r2'/(name+'.py'))
fp=load(w/'audit22/fullpass.py')
post=load(t/'cl1330_keyan10/wf/approval22/addenda/after_host22.py')
ch=load(here/'choice_r2.py')
ad=pkg.adapter
day=ad.day
systems=day.SYSTEMS
NS=types.SimpleNamespace
def fixture(X,Y,A,F,days=None,recs=None):
    n=len(A)
    days=[0]*n if days is None else days
    recs=days if recs is None else recs
    m=NS(n=n,next=n,keys=tuple(map(str,range(n))),rows={},packages={},data={},issues={},
         complete=True,blocked=True,coverage={'totals':{'qualified':n}})
    for j,s in enumerate(systems):
        x,y=np.array(X,dtype=float),np.array(Y,dtype=float)
        if x.ndim==2:x=x[j]
        if y.ndim==2:y=y[j]
        m.rows[s]=[dict(key=str(i),city=day.CITIES[d%5],vehicle_day='day'+str(d),
             vehicle='v'+str(d%13),date='date'+str(d%19),recording='rec'+str(recs[i]),
             L=1,window_id=str(i),s_acted=bool(A[i])) for i,d in enumerate(days)]
        m.packages[s]={'private':{k:{'acted':np.asarray(a,bool).copy()} for k,a in [('S',A),('N6',F)]}}
        m.issues[s]=[None]*n
        m.data[s]={'C-med':np.full(n,50.),'N6':50.-y,'S':50.-x}
    return NS(main=m,spent=True)
def run(h):
    x=ch.after_commit(h,ad)
    json.dumps(x,allow_nan=False)
    return x['results']
a=[1,1,0,0]
f=[1,0,1,0]
y=[3,0,-1,0]
for x,want in [([8,-2,0,0],[-.5,1.25,.5]),([-2,8,0,0],[2.,-1.25,2.])]:
    tab=run(fixture(x,y,a,f))
    for r in tab.values():
        assert list(r['points_mm'].values())==want
        assert all(item['population_weight']==.25 for item in r['coverage'].values())
        assert r['D_I_vs_zero']['direction'] is None
    print('four windows B_S D_I G_U',*want)
h=fixture([0,0],[0,0],[1,0],[0,1])
z=run(h)['average']
assert z['points_mm']['D_I']==0 and z['D_I_vs_zero']['reason']=='no common action support'
assert z['coverage']['U']['windows']==1 and z['coverage']['Z']['days']==1
h=fixture([0],[0],[1],[1])
assert run(h)['average']['coverage']['I']['population_weight']==1
h.main.data[systems[1]]['S'][0]=np.nan
z=run(h)
assert z['average']['points_mm']['D_I'] is None and z[str(systems[0])]['points_mm']['D_I']==0
assert z['average']['coverage']['I']['windows']==1
h.main.packages[systems[1]]['private']['N6']['acted']=np.array([None])
assert run(h)['average']['status']=='unavailable'
h=fixture([4,0,0,0],[0]*4,[1,0,0,0],[0]*4,[0,0,0,1],[0,0,1,2])
z=run(h)['average']
assert z['points_mm']['B_S']==.5 and z['coverage']['U']['population_weight']==.125
h.main.rows[systems[-1]][0]['key']='mismatch'
assert run(h)['average']['status']=='unavailable'
print('empty I, zero acted, nonfinite, missing flag, unequal recording weights, misaligned key OK')
# Real original FullSink.push on generated replacement rows and six ordered modes.
x=[8,-2,0,0]
h=fixture(x,y,a,f)
m=h.main
m.next=0
m.spent=False
m.full_actions=None
m.processed=Counter()
m.losses={s:{} for s in systems}
def xy(x):
    v=np.zeros((len(x),30,2))
    v[:,:,0]=np.asarray(x)[:,None]/1000
    return v
for s in systems:
    pp=m.packages[s]['private']
    cm=xy([50]*4)
    pp.update(C_med=cm,S0=cm,M1={'output':cm},M2={'output':cm},N6_1se=None)
    for name in ('S','N6'):pp[name]['output']=xy(m.data[s][name])
    m.packages[s]['windows']=[]
    m.data[s]={k:np.full(4,np.nan) for k in fp.names+('C-med','N6','S','N6-1se','Hdel')}
    for i,r in enumerate(m.rows[s]):
        r.update(arms={'S0':'S0','C-med':'C-med','S':'b:32' if a[i] else 'C-med','N6':'N6'},
                 s_menu=['b:32'] if a[i] else [])
        m.packages[s]['windows'].append(dict(window_id=str(i),actions=[dict(kind=k) for k in ['S0']+['D']*31+['R']*31]))
for i in range(4):
    traj=np.zeros((63,6,30,2))
    traj[0,0]=cm[i]
    traj[32,0]=xy([50-x[i]])[0]
    for s in systems:
        if a[i]:m.packages[s]['private']['S']['output'][i]=cm[i]+(traj[32,0]-traj[0,0])
    fp.FullSink.push(m,str(i),{s:(traj,np.full((63,6),1/6),np.zeros(63,dtype=int)) for s in systems},np.zeros((30,2)),True)
assert m.next==4 and set(m.processed.values())=={252}
np.testing.assert_allclose(list(run(h)['average']['points_mm'].values()),[-.5,1.25,.5],atol=1.e-12)
print('FullSink.push 3 x 4 generated windows x 63 actions OK')
# Original resampler on the paired, within-day mean including zero contributions.
n=100
X=[[1+(j+1)*(i%17)/50 for i in range(n)] for j in range(3)]
h=fixture(X,[0]*n,[1]*n,[1]*n,list(range(n)))
events=[]
primary={'sealed':123,'windows':h.main.n,'S-N6':[float(np.mean(v['N6']-v['S'])) for v in h.main.data.values()]}
primary_sha=[]
def digest(z):return sha(json.dumps(z,sort_keys=True,allow_nan=False).encode())
receipt=object()
def commit(r):
    assert r is primary
    events.append('commit')
    primary_sha.append(digest(r))
    return receipt
def finish():
    events.append('finish')
    return primary
def check(r):
    assert r is primary
    events.append('prediction')
    return 9
h.finish=finish
pred=NS(check=check)
def rng():return random.getstate(),repr(np.random.get_state())
before=rng()
base=post.complete(h,commit,pred)
events.clear()
ret,side=ch.complete(h,commit,pred,post,ad)
assert base==ret and ret[0] is receipt and events==['finish','commit','prediction'] and primary_sha==[digest(primary)]*2
print('primary mock commit hash before/after',*primary_sha)
assert rng()==before
days=[day.Day(r['city'],r['vehicle_day'],r['vehicle'],r['date'],1+2*(i%17)/50)
      for i,r in enumerate(h.main.rows[systems[0]])]
bind=day.allocate([days],ad.stat)[day.signature(days)]
out=side['results']['average']['D_I_vs_zero']
assert out['direction']=='positive'
assert all(r['status']=='ok' for r in side['results'].values())
for name,ref in [('day',day.call(days,ad.stat,bind)),('cluster',ad.pa.two_way(days))]:
    assert out[name]['usable'] and ref['usable']
    for key in ('low','high'):assert abs(out[name][key]-ref[key])<1.e-11
assert {r['D_I_vs_zero']['day']['index_sha256'] for r in side['results'].values()}=={bind.bundle.sha256}
assert rng()==before
print('paired 100 days 5 cities 10000 draws, two bands match, RNG unchanged',bind.bundle.sha256)
events.clear()
try:ch.complete(h,lambda _:None,pred,post,ad)
except RuntimeError:pass
else:raise AssertionError
assert events==['finish']
h.main.coverage=None
assert ch.complete(h,commit,pred,post,ad)==(base,dict(status='unavailable',reason='supplement unavailable'))
print('primary identity and order, refusal before supplement, isolation OK. Synthetic only.')
