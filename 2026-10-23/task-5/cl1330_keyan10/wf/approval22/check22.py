"""Exercise the registered public helper on synthetic buffers. No split or archive IO."""
from __future__ import annotations
import ast, csv, io, sys, json
from pathlib import Path
from copy import deepcopy
here=Path(__file__).resolve().parent
T=here.parents[2]
sys.path.insert(0,str(here))
import roster22 as r, archive22 as a
from desk22 import check, raw, HASH, DUMP
rules=T/'cl139_b_coverage_validation'
spec=raw(rules/'PROMPT_CL139_b_coverage_validation.md','31688d96bbbcc701077397e67929a4042c7d5a987be4596b3fec8f288f46bdc8').decode()
path=Path(spec.splitlines()[14].split(chr(96))[1])
check(path.name=='synthetic_validation.py' and r.HELPER in spec and r.SELECTED in spec)
src=raw(path,r.HELPER)
nodes=[n for n in ast.parse(src).body if (isinstance(n,ast.Assign) and n.lineno==23)
       or (isinstance(n,ast.FunctionDef) and n.name=='read_confirmation_structure')]
check(len(nodes)==2)
m={'Path':Path,'csv':csv}
exec(compile(ast.Module(body=nodes,type_ignores=[]),'CL139-native','exec'),m)
check(m['CITY_COUNTS']==r.CITY)
proof=dict(schema='wf-241-grouping-v1',source_sha256=r.SELECTED,source='original signed list of 243, after authorization only',
           helper_sha256=r.HELPER,helper_lines=[23,28,44],source_authority=HASH(spec.encode()),
           grouping_sha256=HASH(raw(here/'roster22.py')),project='recording_id joined by unique vehicle_day',
           counts=dict(days=243,vehicles=27,dates=86),city_counts=r.CITY,
           origin='same registered source, no inference from recording ID',scope='mapping recipe only',approval=False)
pin=HASH(DUMP(proof))
def ser(rows):
    t=io.StringIO(newline='')
    w=csv.writer(t)
    w.writerow(['recording_id','vehicle_day','city'])
    w.writerows(rows)
    return t.getvalue().encode('utf-8-sig')
rows=[]
for c,n in r.CITY.items():
    for _ in range(n):
        i=len(rows)
        rows.append(['test-%d'%i,'day-%d_veh-%d'%(i%86,i%27),c])
b=ser(rows[::-1])
native=m['read_confirmation_structure']
def reject(call):
    try:call()
    except (ValueError,KeyError,TypeError):return 1
    raise RuntimeError('not rejected')
# Use a private test namespace to substitute a fixture digest. Production pins unchanged.
scope={}
exec(compile(raw(here/'roster22.py'),'<fixture>','exec'),scope)
scope['SELECTED']=HASH(b)
opts=dict(native=native,verified_helper_sha=r.HELPER,approved_proof_sha256=pin)
out=scope['project'](b,**opts)
check(len(out['recordings'])==243 and out['verified_mapping_sha256']==pin)
check({(i['recording_id'],i['vehicle_day'],i['city']) for i in out['recordings']}==set(map(tuple,rows)))
bad=reject(lambda:r.project(b,**opts))+reject(lambda:scope['project'](b+b' ',**opts))
bad+=reject(lambda:scope['project'](b,**dict(opts,verified_helper_sha='0'*64)))
bad+=reject(lambda:scope['project'](b,**dict(opts,native=lambda f:native(f)[::-1])))
for col,val in [(0,rows[0][0]),(1,rows[0][1]),(1,'no_vehicle'),(2,'unknown'),(0,'')]:
    q=deepcopy(rows)
    q[3][col]=val
    bad+=reject(lambda:r._map(ser(q)))
print('Synthetic roster / native CL139 243 days 27 vehicles 86 dates, refusals',bad)
print('Mapping recipe',pin)
desk=raw(here/'desk22.json',a.PIN)
h=lambda z:HASH(('unit-test-only-'+z).encode())
for seed in a.SEEDS:
    row=a.inspect(desk,seed)
    e=dict(desk=a.PIN,kind=row['evidence'],scope='Wayformer-nuPlan-7b-apply-only',
           item13=h('13'),attestation=h(str(seed)),**{k:row[k] for k in ('closed','first','terminal')})
    q=dict(grant_receipt=h('token'),confirmation=e['attestation'],
           **{k:row[k] for k in ('system','launch_id','receipt','handoff','binding','manifest')})
    def test(query=q,evidence=e):
        return a.matches(desk,query=query,verified_token=h('token'),verified_item13=h('13'),authenticated_evidence=evidence)
    check(test())
    fails=sum(reject(lambda:test(query=dict(q,**{k:h('bad')}))) for k in q)
    fails+=sum(reject(lambda:test(evidence=dict(e,**{k:h('bad')}))) for k in e)
    fails+=reject(lambda:test(dict(q,confirmation=row['handoff']),dict(e,attestation=row['handoff'])))
    print(seed,'synthetic matching only, refusals',fails)
if sys.argv[1:]==['--recipe']:
    with (here/'mapping22.json').open('xb') as f:check(f.write(DUMP(proof))==len(DUMP(proof)))
else:check(not sys.argv[1:])
