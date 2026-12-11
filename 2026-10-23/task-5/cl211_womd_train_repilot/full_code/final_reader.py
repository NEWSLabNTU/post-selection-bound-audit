import json,copy,hashlib,pathlib,sys,os,random
from config_pilot import config,sha
from paths_cl208 import ROOT,LOGROOT
import cl133_guard
cl133_guard.install([str(LOGROOT)],True)
E,O,orig,values,old,cfg=config()
statuses=json.loads((LOGROOT/'full_status.json').read_text())
assert len(statuses)==100 and all(x['status']=='DONE' for x in statuses)
roots=[]
for shard in json.loads((LOGROOT/'full_code/shards.json').read_text()):
 v=json.loads((LOGROOT/'shards'/shard/'womd_values_bound_to_cache.json').read_text())
 roots.extend(v['train_roots'])
values['train_roots']=roots
rt=type('Runtime',(),{'OmegaConf':O})
cfg=E.resolve_model_config(rt,values)
E.check_read_layout(values)
_,build,_=E.load_autobot_route(values)
import numpy as np,torch,entry_determinism,entry_samples
random.seed(values['seed']);np.random.seed(values['seed']);torch.manual_seed(values['seed'])
with entry_determinism.ShuffleTrace(np) as trace:dataset=build(cfg,val=False)
assert len(dataset)==sum(s['samples'] for s in statuses)
assert not entry_determinism.verify_shuffle_trace(trace.calls,[r['h_count'] for r in roots])
mapped=entry_samples.map_h5_paths(dataset,roots,values['h5_path_map'])
assert mapped is None or not mapped['problems']
rows=entry_samples.build_manifest(dataset,roots)
p=LOGROOT/'full_sample_identity_manifest.jsonl'
with p.open('xb') as f:f.write(entry_samples.manifest_bytes(rows))
diffs=[dict(key=k,before=orig.get(k),after=v) for k,v in values.items() if orig.get(k)!=v]
assert all(d['key'] in {'cache_path','train_roots','h5_path_map','run_identity','exp_name','output_dir','write_domain'} for d in diffs)
(LOGROOT/'full_reader_result.json').write_text(json.dumps(dict(samples=len(dataset),roots=len(roots),identity_manifest_sha256=sha(p),configuration_differences=diffs,shuffle_trace=trace.calls,status='PASS'),indent=2))
print('FULL_READER_PASS',len(dataset),sha(p))
