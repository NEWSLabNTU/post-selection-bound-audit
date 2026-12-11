import pathlib,json,hashlib,importlib.util,csv
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2'
print('NUMPY_SPEC',str(importlib.util.find_spec('numpy')))
print('TORCH_SPEC',str(importlib.util.find_spec('torch')))
snap=json.loads((out/'snapshots_before.json').read_text());manifest=json.loads((out/'source_manifest.json').read_text())
for rel in ['confirmation_assets_v1/projects/skillformer/Wayformer/wf_dataset.py',
 'confirmation_assets_v1/projects/skillformer/Wayformer/wayformer.py',
 'confirmation_assets_v1/projects/skillformer/Wayformer/wayformer_config.py',
 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/wf_dataset.py',
 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/wayformer.py',
 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/wayformer_config.py']:
 p=base/rel;raw=p.read_bytes();dest=out/'sources'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
 manifest.append(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),copy=str(dest),copy_sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
 print('SOURCE',str(p),'SHA256',hashlib.sha256(raw).hexdigest())
 if p.name=='wf_dataset.py':
  lines=raw.decode().splitlines(); keep=set()
  terms=['def __init__','past_time_horizon','future_time_horizon','num_future_poses','num_past_poses','def collect_agents','def sort_agents','def get_map_features','def collect_future','rot =','input_map','matrix','polygons','return agents','NUM_AGENTS']
  for i,line in enumerate(lines):
   if any(t in line for t in terms):keep.update(range(max(0,i-2),min(len(lines),i+22)))
 elif p.name=='wayformer.py':
  lines=raw.decode().splitlines();keep=set()
  for i,line in enumerate(lines):
   if any(t in line for t in ['mapping','agents','interact','def forward','def predict']):keep.update(range(max(0,i-2),min(len(lines),i+8)))
 else:lines=raw.decode().splitlines();keep=range(len(lines))
 for i in sorted(keep):print(f'{i+1:4}: {lines[i]}')
for name in ['counts.json','recordings.csv','db_metadata.csv','windows.csv']:
 p=base/'composition_meta_v1/out'/name;raw=p.read_bytes()
 manifest.append(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest()))
 if name.endswith('.json'):
  data=json.loads(raw);print('COUNTS_KEYS',list(data));print('COUNTS_MODEL_A',json.dumps({m:data['models'][m]['A'] for m in ['SF','WF']}))
 else:print('CSV_PREVIEW',name,raw.decode().splitlines()[:3])
plan=json.loads((base/'data_size_learning_curve_v1/plan.json').read_text())
for name in ['SF','WF']:
 p=base/'data_size_learning_curve_v1/feature_index'/name/(plan['queue'][0]['scene_id']+'.json')
 obj=json.loads(p.read_text());print('FEATURE_INDEX_PREVIEW',name,json.dumps(obj))
 manifest.append(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
(out/'source_manifest.json').write_text(json.dumps(manifest,indent=2))
for rel in ['envs']:
 d=base/rel;items=[]
 for p in sorted(d.iterdir()):
  s=p.lstat();items.append(dict(name=p.name,directory=p.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
 snap[str(d)]=items;print('ENV_DIRECTORY',json.dumps(items))
(out/'snapshots_before.json').write_text(json.dumps(snap,indent=2))
