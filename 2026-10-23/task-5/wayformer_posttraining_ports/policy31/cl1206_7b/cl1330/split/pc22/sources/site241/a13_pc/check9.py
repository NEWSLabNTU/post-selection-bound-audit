"""Only new revision join. Reuse the sealed, artificial 2100-day fixture."""
import ast,hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
from collections import defaultdict
p=Path(__file__).resolve().parent
def load(f,h):
    b=f.read_bytes()
    need(hashlib.sha256(b).hexdigest()==h)
    return b
def need(x):
    if not x:raise ValueError('interface')
sys.path.insert(0,str(p))
load(p/'source13.py','c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad')
import source13 as s
def subset(b,functions,scope):
    f=[n for n in ast.parse(b).body if isinstance(n,ast.FunctionDef) and n.name in functions]
    need(len(f)==len(functions))
    exec(compile(ast.Module(body=f,type_ignores=[]),'r2_join_test','exec'),scope)
    return SimpleNamespace(**scope)
out=json.loads(load(p/'SYNTHETIC_DAYS.json','87bd24c008bf4b721c254bebec69c6b96fb60942fb2f8ab1e144bba6b77b7a37'))
orig=subset(load(p.parents[8]/'cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py',
     'fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1'),{'connected_blocks'},dict(defaultdict=defaultdict))
r=load(p.parents[5]/'cl1330/wf_k31_day_mt/a13_22/a13_r2.py','a404e831c864c3e16a11dc0c73ac124dbbde6d1f995926f3d2c1687bebb3dc38')
const={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(r).body
       if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('SIZES','HISTORY','FIELDS')}
nine=subset(r,{'validate','state','partition'},dict(need=need,stats=orig,day=SimpleNamespace(CITIES=tuple(s.CITIES)),**const))
def check(z):
    roster,g=nine.validate(z,[dict(vehicle_day=d,**v) for d,v in list(z.items())[:-2]])
    part=nine.partition(roster,g)
    need((g['status']=='ok')==('block' in part)==s.graph_status(z,orig.connected_blocks)['used'])
    need(all(sum(map(len,part[k].values()))==243 for k in ('city','date_seen')))
    return g
normal=check(out)
rows=[dict(vehicle_day=d,recording_id=str(i),**v) for i,(d,v) in enumerate(out.items())]
for item in rows:
    if item['vehicle_day']=='2100.01.01_veh-9000':
        item.update(vehicle='9015',vehicle_day='2100.01.01_veh-9015')
changed=s._graph(rows)
for r in rows:
    changed[r['vehicle_day']].update({k:r[k] for k in ['date_seen_dev','date_seen_training']})
na=check(changed)
need(normal['status']=='ok' and na['status']=='NA' and na['reason'] and na['actual_sizes']==(242,1))
receipt=dict(scope='synthetic 9 r2 component interface only',normal=normal,moved_edge=na,city_date_retained=True)
with (p/'CHECK9.json').open('xb') as f:f.write(s.encode(receipt))
print(receipt)
