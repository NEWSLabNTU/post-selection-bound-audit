import pathlib,json,hashlib
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2'
snap=json.loads((out/'snapshots_before.json').read_text());manifest=json.loads((out/'source_manifest.json').read_text())
# Deterministic Python module resolution under the observed vendors() sys.path entry.
d=base/'confirmation_experiment_v1';paths=[d/'confirmation_experiment_v1/extract.py',d/'confirmation_experiment_v1/extract/__init__.py']
found=[p for p in paths if p.is_file()]
if len(found)!=1:
 print('STOP_RUNTIME_PATH_RESOLUTION',list(map(str,found)))
else:
 p=found[0]
 for folder in [d,p.parent]:
  if str(folder) not in snap:
   items=[]
   for q in sorted(folder.iterdir()):
    s=q.lstat();items.append(dict(name=q.name,directory=q.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
   snap[str(folder)]=items
 raw=p.read_bytes();rel=p.relative_to(base);dest=out/'sources'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
 manifest.append(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),copy=str(dest),copy_sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
 print('RUNTIME_SOURCE',str(p),'SHA256',hashlib.sha256(raw).hexdigest())
 for i,l in enumerate(raw.decode().splitlines(),1):print(f'{i:4}: {l}')
(out/'snapshots_before.json').write_text(json.dumps(snap,indent=1));(out/'source_manifest.json').write_text(json.dumps(manifest,indent=1))
