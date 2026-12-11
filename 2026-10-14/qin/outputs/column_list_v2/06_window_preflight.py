import pathlib,json,hashlib,zipfile,numpy as np
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2';src=base/'data_size_learning_curve_v1'
snap=json.loads((out/'snapshots_before.json').read_text());manifest=json.loads((out/'source_manifest.json').read_text())
plan=json.loads((src/'plan.json').read_text());queue=plan['queue'];data={};chosen={}
for name,expected in [('SF',474),('WF',459)]:
 rows=[]
 for q in queue:
  p=src/'feature_index'/name/(q['scene_id']+'.json');raw=p.read_bytes();fi=json.loads(raw)
  assert fi['scene_id']==q['scene_id'] and fi['group']==q['group'] and fi['K']==plan['K'][name]
  rows.append(dict(model=name,scene_id=q['scene_id'],recording=q['group'],file=q['file'],timestamp_us=q['timestamp_us'],N=fi['N'],K=fi['K'],target=fi['N']>fi['K']))
  manifest.append(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),fields_accessed=['scene_id','group','K','N']))
 assert sum(x['target'] for x in rows)==expected
 data[name]=rows;chosen[name]=sorted((x for x in rows if x['target']),key=lambda x:x['scene_id'])[:3]
 targets={r['recording'] for r in rows if r['target']};allrecs={r['recording'] for r in rows}
 print('CLASSIFICATION',name,json.dumps(dict(windows=len(rows),targets=expected,non_targets=len(rows)-expected,recordings=len(allrecs),target_recordings=len(targets),only_non_target=sorted(allrecs-targets))))
 for row in chosen[name]:
  d=src/'data'/name/row['scene_id'];items=[]
  for p in sorted(d.iterdir()):
   s=p.lstat();items.append(dict(name=p.name,directory=p.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
  snap[str(d)]=items
  p=d/'native.npz'
  print('SAMPLE',name,row['scene_id'],'FILES',json.dumps(items))
  with zipfile.ZipFile(p) as z:print('NPZ_MEMBERS',z.namelist())
  with np.load(p,allow_pickle=False) as a:
   print('POOL_SHAPE',a['pool'].shape,'MATRIX_SHAPE',a['matrix'].shape)
  if name=='SF':
   pd=d/'pools';items=[]
   for p in sorted(pd.iterdir()):
    s=p.lstat();items.append(dict(name=p.name,directory=p.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
   snap[str(pd)]=items
   meta=json.loads((pd/(row['scene_id']+'.json')).read_text())
   allowed=['original_indices','first_seen_ids','torch_version','numpy_version','history_horizon','history_samples','future_horizon','future_samples','ordering','agent_tokens']
   print('SF_POOL_META_SELECTED',json.dumps({k:meta[k] for k in allowed if k in meta}))
for env in ['skillformer','confirmation']:
 d=base/'envs'/env
 print('ENV',env,'PYTHON_EXECUTABLES',[str(p) for p in (d/'bin').glob('python*')])
 for p in d.glob('lib/python*/site-packages/nuplan'):
  print('NUPLAN_PACKAGE',str(p))
(out/'window_classification.json').write_text(json.dumps(data,indent=1))
(out/'sample_windows.json').write_text(json.dumps(chosen,indent=2))
(out/'source_manifest.json').write_text(json.dumps(manifest,indent=1))
(out/'snapshots_before.json').write_text(json.dumps(snap,indent=1))
