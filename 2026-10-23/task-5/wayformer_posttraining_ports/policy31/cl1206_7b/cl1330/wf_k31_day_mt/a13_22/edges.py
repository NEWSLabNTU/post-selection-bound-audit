"""Only 5's synthetic graph and constructed arithmetic edge cases."""
import sys,json,types,hashlib,statistics
from pathlib import Path
from collections import defaultdict
D=Path(__file__).resolve().parent
T=D.parents[5]
src=D.parents[1]/'split/pc22/sources/site241/a13_pc'
assert sys.flags.optimize==0
def read(f,h):
    b=f.read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b
def load(name,p,h):
    m=types.ModuleType('wfday.'+name)
    m.__package__='wfday'
    sys.modules[m.__name__]=m
    setattr(wf,name,m)
    exec(compile(read(p,h),str(p),'exec'),m.__dict__)
    return m
wf=sys.modules['wfday']=types.ModuleType('wfday')
wf.__path__=[]
for line in read(D.parent/'audit22/BINDINGS.tsv','7a46237f55d9a969d131169a591144d35e0598312ead7d03bf2229b006f6f408').decode('utf8').splitlines()[1:]:
    scope,h,p=line.split('\t')
    if (T/p).parent==D.parent/'r2':
        if 'r2' not in globals():r2={}
        r2[Path(p).stem]=(T/p,h)
for k in ('stat_inference','day_bands','postlabel_analysis','adapter'):load(k,*r2[k])
stats=load('join_stats',T/'cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py','fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1')
a=load('a13_r2',D/'a13_r2.py','a404e831c864c3e16a11dc0c73ac124dbbde6d1f995926f3d2c1687bebb3dc38')
five=load('source13',src/'source13.py','c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad')
roster=json.loads(read(src/'SYNTHETIC_DAYS.json','87bd24c008bf4b721c254bebec69c6b96fb60942fb2f8ab1e144bba6b77b7a37'))
check=json.loads(read(src/'CHECK.json','848add45255fe910a5e27924b361149770440838d30f9fa1319c9e614e498a97'))
assert five.graph_status(roster,stats.connected_blocks)==check['graph']
assert [a.state(d,t) for d in (True,False,None) for t in (True,False,None)]==['seen']*4+['unseen','unknown','seen','unknown','unknown']
rows=[]; losses={}; truth={}
def add(day,value,rec,skip=False):
    k=str(len(rows))
    f=roster[day]
    row=dict(key=k,recording=day+str(rec),vehicle_day=day,arms={'S0':'S0'},p_del=None,g_direct=None,
             **{n:f[n] for n in ('city','vehicle','date')})
    lab={}
    if not skip:
        menu=['a:'+str(i+1) for i in range(31)]
        row['p_del']=dict(action='a:1',menu=menu)
        row['g_direct']=dict(action='a:32',deletion='a:1',same_slot_swaps=['a:32','a:33'])
        lab={k:21. for k in menu}
        lab.update({'S0':20.+value,'a:1':20.,'a:31':22.,'a:32':16.,'a:33':22.})
    rows.append(row)
    losses[k]=lab
for i,d in enumerate(roster):
    v=1 if i%2 else -1
    add(d,v,0,i==242)
    truth[d]=0 if i==242 else v
    if i==0:
        add(d,3,0)
        add(d,5,1)
        truth[d]=3
r,g=a.validate(roster,rows)
groups=a.partition(r,g)
assert not g['reason'] and tuple(map(len,groups['block'].values()))==(150,92,1)
def get(name):return a.describe(r,groups,rows,losses,name)
for name,v in zip(a.pa.THETA,(4,242,726,968)):
    x=get(name)
    assert x['total']['point_mm']==v/243 and x['total']['windows']==245 and x['total']['recordings']==244
    assert x['trim_per_side']==12
z=get('theta1')
assert z['window_equal_mm']==8/245 and z['windows_per_active_day']=={1:242,3:1}
assert z['median_mm']==statistics.median(truth.values())
assert z['trimmed_mm']==statistics.mean(sorted(truth.values())[12:-12])
assert [v['vehicle_day'] for v in z['influential']]==sorted(truth,key=lambda d:(-abs(truth[d]-4/243),d))[:5]
for k,f in [('days',None),('vehicles','vehicle'),('dates','date')]:
    by=defaultdict(list)
    for d,v in truth.items():by[roster[d][f] if f else d].append(v)
    assert z['positive'][k]['denominator']==len(by) and z['positive'][k]['positive']==sum(sum(t)>0 for t in by.values())
assert z['strata']['city'][a.day.CITIES[-1]]['days']==22
losses['0']['a:31']=float('nan')
assert get('theta2')['total']['point_mm'] is None and get('theta1')==z
del rows[0]['g_direct']
assert get('theta3')['total']['status']=='missing reference'
invalid={d:dict(v,block=None) for d,v in r.items()}
d=next(d for d,v in invalid.items() if v['block'] is None and r[d]['block']==1)
invalid[d]['date']=next(v['date'] for v in r.values() if v['block']==2)
for item in rows:
    if item['vehicle_day']==d:item['date']=invalid[d]['date']
r,g=a.validate(invalid,rows)
assert g['status']=='NA' and g['actual_sizes']!=(150,92,1)
groups=a.partition(r,g)
assert set(groups)=={'city','date_seen'} and get('theta1')['total']==z['total']
print('PASS synthetic source13 full graph 150/92/1, 243/27/86 units, uncertified 22, OR9, hierarchical vs window mean, tie5, trim12, structural zero, nonfinite nonselected, absent ref, block-only NA',g['actual_sizes'])
