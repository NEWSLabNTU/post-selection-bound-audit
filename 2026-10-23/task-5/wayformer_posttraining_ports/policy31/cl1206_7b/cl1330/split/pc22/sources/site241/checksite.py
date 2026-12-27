"""Check immutable source map and synthetic metadata routing only."""
import csv, hashlib, json, sys, copy
from pathlib import Path
from types import SimpleNamespace
P=Path(__file__).resolve().parent
def ok(x):
    if not x: raise ValueError('fixture refused')
def digest(b):return hashlib.sha256(b).hexdigest()
def encoded(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
manifest=P/'SOURCES.tsv'
ok(digest(manifest.read_bytes())=='e3254f837fefc5c80ffc8fd520d9d08efb86feee90d39f6b499cd29575e034bf')
with manifest.open(encoding='utf8') as f:
    entries=list(csv.DictReader(f,delimiter='\t'))
ok(len({v['relative_to_code'] for v in entries})==len(entries)==50)
for v in entries:
    path=Path(v['candidate_on_PC'])
    data=path.read_bytes()
    ok(digest(data)==v['sha256'])
    compile(data,v['relative_to_code'],'exec',dont_inherit=True)
sys.path[:0]=[str(P),str(P.parents[1]),str(P.parents[2]),str(P.parents[4]/'host142r2')]
import attach241
from census import key
r=[dict(recording_id='mock'+str(i),city='fixture',day='d'+str(i),
        vehicle_day='d'+str(i),vehicle='v'+str(i),date='date'+str(i)) for i in range(3)]
g=dict(recordings=r,list_sha256=digest(b'fixture'),verified_mapping_sha256=digest(b'helper'))
pin=dict(sha256=digest(encoded(g)),path='synthetic')
def save(k,v):
    ok(k=='batch')
    return v
ctx=SimpleNamespace(permit=dict(phase='project'),config=dict(selected_csv=dict(sha256=g['list_sha256']),
      grouping_sha256=g['verified_mapping_sha256'],recordings=3),bound=lambda path:pin,
      root=P,read=lambda ref:g,save=save)
attach241.restore(ctx,dict(build=dict(roster=pin)))
w=[dict(key=dict(recording_id=r[i]['recording_id'],anchor_us=t,center_id='ego'),
        vehicle_day=r[i]['vehicle_day'],candidate_ids=list(range(i))) for t,i in enumerate((2,0,1,0))]
p=dict(cache_sha256=digest(b'c'),common={'sha256':digest(b'k')},windows=4)
def build(ws):return attach241.batch(ctx,p,dict(windows=ws))
b=build(w)
ok(b['schema']=='wf-apply-metadata-proposal-2' and b['keys']==p['common']['sha256']
   and b['cache']==p['cache_sha256'] and b['roster']==pin['sha256'])
for i,k in enumerate((2,0,1,0)):
    a=r[k]
    ok(b['rows'][i]==dict(key=key(a['recording_id'],i,'ego'),recording=a['recording_id'],
       city=a['city'],day=a['vehicle_day'],vehicle=a['vehicle'],date=a['date'],excess=k))
neg=[]
for fault in ('repeat','foreign_day','center','lost_recording','foreign_proof'):
    z=copy.deepcopy(w)
    if fault=='repeat':z[3]=z[1]
    if fault=='foreign_day':z[3]['vehicle_day']='other'
    if fault=='center':z[1]['key']['center_id']='other'
    if fault=='lost_recording':z[0]=copy.deepcopy(z[1]);z[0]['key']['anchor_us']=99
    if fault=='foreign_proof':ctx.config['grouping_sha256']='0'*64
    try:build(z)
    except ValueError:neg.append(fault)
    else:raise RuntimeError(fault)
report=dict(scope='PC only, compile and synthetic grouping to batch, no site or apply',sources=len(entries),
            rows=len(w),rejected=neg,passed=True)
with (P/'check01.json').open('xb') as f:f.write(encoded(report))
print(json.dumps(report))
