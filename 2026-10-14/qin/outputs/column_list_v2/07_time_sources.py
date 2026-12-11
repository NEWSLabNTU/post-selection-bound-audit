import os,sys,pathlib,json,hashlib,importlib.util
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2'
print('INTERPRETER',sys.executable)
for name in ['torch','numpy','nuplan']:
 spec=importlib.util.find_spec(name);print('MODULE_SPEC',name,str(spec))
 if name=='nuplan' and spec:
  roots=list(spec.submodule_search_locations or [])
  root=pathlib.Path(roots[0]) if len(roots)==1 else None
  if root is None:raise RuntimeError('STOP: ambiguous nuplan package')
  snap=json.loads((out/'snapshots_before.json').read_text());manifest=json.loads((out/'source_manifest.json').read_text())
  rels=['planning/scenario_builder/nuplan_db/nuplan_scenario.py',
   'planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py',
   'database/nuplan_db/nuplan_scenario_queries.py',
   'planning/scenario_builder/scenario_utils.py']
  for rel in rels:
   p=root/rel
   if not p.is_file():print('MISSING_SOURCE',str(p));continue
   d=p.parent
   if str(d) not in snap:
    items=[]
    for q in sorted(d.iterdir()):
     s=q.lstat();items.append(dict(name=q.name,directory=q.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
    snap[str(d)]=items
   raw=p.read_bytes();dest=out/'sources/nuplan'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
   manifest.append(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),copy=str(dest),copy_sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
   print('TIME_SOURCE',str(p),'SHA256',hashlib.sha256(raw).hexdigest());lines=raw.decode().splitlines();keep=set()
   terms=['def get_past_timestamps','def get_future_timestamps','def get_ego_future_trajectory','def get_past_tracked_objects',
    'def _find_matching','def get_sampled_lidarpcs','def sample_indices','def get_ego_state_for_lidarpc','def get_lidarpc','def get_lidarpc_tokens','def get_sampled_sensor_tokens','database_interval','get_sampled_lidarpcs_from_db','sample_indices_with_time_horizon']
   for i,line in enumerate(lines):
    if any(t in line for t in terms):keep.update(range(max(0,i-2),min(len(lines),i+75)))
   for i in sorted(keep):print(f'{i+1:4}: {lines[i]}')
  (out/'source_manifest.json').write_text(json.dumps(manifest,indent=1));(out/'snapshots_before.json').write_text(json.dumps(snap,indent=1))
