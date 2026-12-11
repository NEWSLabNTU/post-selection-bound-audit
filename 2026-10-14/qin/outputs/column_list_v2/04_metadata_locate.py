import pathlib,json,hashlib
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2'
snap=json.loads((out/'snapshots_before.json').read_text())
for rel in ['composition_meta_v1/code','composition_meta_v1/out','data_size_learning_curve_v1/feature_index',
 'data_size_learning_curve_v1/feature_index/SF','data_size_learning_curve_v1/feature_index/WF']:
 d=base/rel
 if not d.is_dir(): print('MISSING_DIRECTORY',str(d));continue
 items=[]
 for p in sorted(d.iterdir()):
  s=p.lstat();items.append(dict(name=p.name,directory=p.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
 snap[str(d)]=items
 print('DIRECTORY',str(d),json.dumps(items) if len(items)<30 else json.dumps({'total':len(items),'first':items[:4]}))
 if rel=='composition_meta_v1/code':
  for p in sorted(d.iterdir()):
   if p.suffix=='.py':
    raw=p.read_bytes();dest=out/'sources'/rel/p.name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
    print('SOURCE',str(p),'SHA256',hashlib.sha256(raw).hexdigest())
    for i,line in enumerate(raw.decode().splitlines(),1):print(f'{i:4}: {line}')
(out/'snapshots_before.json').write_text(json.dumps(snap,indent=2))
