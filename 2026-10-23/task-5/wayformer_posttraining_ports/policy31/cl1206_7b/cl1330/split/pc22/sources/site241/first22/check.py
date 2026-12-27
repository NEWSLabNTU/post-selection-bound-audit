"""PC only, synthetic memory and cold archive. No live service or phase calls."""
import ast,collections,hashlib,json,io,zipfile
from pathlib import Path
p=Path(__file__).resolve().parent
def need(ok):
    if not ok:raise ValueError('synthetic')
def pinned(f,h):
    b=(p/f).read_bytes()
    need(hashlib.sha256(b).hexdigest()==h)
    return b
with zipfile.ZipFile(io.BytesIO(pinned('COLD.zip','22840e443ccc961eb727284f1ff27177b794735097328ed74d4924293bbfc561'))) as z:
    entries={r.split('\t')[1]:r.split('\t')[0] for r in pinned('COLD.tsv','8e36938c5fc4cc664dd1cfd7a40d29ac36890147bf42633994ff7b91537ea05c').decode().splitlines()}
    need(len(entries)==len(z.namelist())==59 and all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in entries.items()))
    import types
    c=types.ModuleType('census')
    exec(compile(z.read('code/census.py'),'census.py','exec'),vars(c))
    core=z.read('code/port241.py').decode()
    cfg=json.loads(pinned('RECIPE.json','cd11277a8b242308a4216da0806d19997f6fbb52ad828cc4dcb951561782f70b'))
    need(cfg['state']=='UNBOUND' and cfg['selected_csv']['path'] is None and 'roster' not in cfg)
    need(cfg['sources']=={n[5:]:v for n,v in entries.items() if n.startswith('code/')})
    need(all(h==entries['writer/'+Path(cfg['writer_static'][k]['path']).name] for k,h in
      [(k,cfg['writer_static'][k]['sha256']) for k in ('guard','wf_entry','wf_native','read_config','provenance_base_dataset')]))
    need(entries['writer/run_wf_dev_h5_v1.py']==cfg['writer']['sha256'])
a=pinned('port241.py','222b86ee903766f73702dcfeb372571d4d75cc498b3dcc7dfd51c7d476870566').decode()
need(a.split('    try:\n        checks,city=finish')[0]==core.split('    checks,city=finish')[0])
need(a.split('        raise\n    details=')[1].split('\ndef rejected(')[0].rstrip()==core.split('    details=')[1].rstrip())
node=ast.parse(a)
scope={'json':json}
exec(compile(ast.Module(body=[node.body[-1]],type_ignores=[]),'pc-diagnostic','exec'),scope)
roster=[dict(recording_id=str(i),city=str(i%5)) for i in range(243)]
left=[dict(key=c.key(str(i),i,'ego'),sid=str(i),start=i,bits=[1]*30) for i in range(243)]
right=[dict(r,eligible=True,scene_bits=[1]*30) for r in left]
right[0]=dict(right[0],bits=[0]+[1]*29)
right[1]=dict(right[1],eligible=False)
right[2]=dict(right[2],start=99)
right.pop(3)
right.append(right[3])
right.append(dict(right[4],key=c.key('foreign',7,'ego')))
res=scope['rejected'](c,left,right,roster,{'sha256':'left'},{'sha256':'right'})
t=res['checks']
need(res['status']=='STOP' and res['foreign_rows']==1 and not t['pass'])
need(all(t[k]==1 for k in ('expected_only','built_only','identity_mismatch','duplicate_built','bit_differences')))
need(len(res['cities'])==5 and all(v['failed']==1 and sum(v['reasons'].values())==1 and v['qualified'] is None for v in res['cities'].values()))
need(res['cities']['0']['partial']==res['cities']['1']['ineligible']==1)
module=pinned('trust241.py','a58cc3142eeb25bbd8fb3acf9cf67333e2636b6a26ebf262cabf385c897f2f00')
compile(module,'trust241.py','exec')
out=dict(pc_only=True,cold_readback=59,unbound=True,synthetic_diagnostics=True,failed=5,foreign=1,phase_run=False)
with (p/'check.json').open('xb') as f:f.write((json.dumps(out,sort_keys=True)+'\n').encode())
print(out)
