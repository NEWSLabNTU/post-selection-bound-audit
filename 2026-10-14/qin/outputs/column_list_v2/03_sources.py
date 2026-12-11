import os, json, pathlib, hashlib
base = pathlib.Path('/root/autodl-tmp')
out = base / 'column_list_v2'
snap = {}
for rel in ['composition_meta_v1','data_size_learning_curve_v1',
 'confirmation_assets_v1/projects/skillformer/Wayformer',
 'confirmation_assets_v1/projects/skillformer/diagnostics',
 'selector_selection_conditioned_v1/direct_wayformer/Wayformer',
 'selector_selection_conditioned_v1/dev_vendor/cross_backbone']:
    d = base/rel
    if not d.is_dir():
        print('MISSING_DIRECTORY',str(d)); continue
    items = []
    for p in sorted(d.iterdir()):
        s = p.lstat()
        items.append({'name':p.name,'directory':p.is_dir(),'size':s.st_size,'mtime_ns':s.st_mtime_ns})
    snap[str(d)] = items
    print('DIRECTORY',str(d),json.dumps(items))
(out/'snapshots_before.json').write_text(json.dumps(snap,indent=2))
files = ['confirmation_assets_v1/projects/skillformer/Wayformer/utils.py',
 'confirmation_assets_v1/projects/skillformer/diagnostics/extract.py',
 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py',
 'selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py',
 'data_size_learning_curve_v1/data.py']
manifest=[]
for rel in files:
    p=base/rel
    if not p.is_file():
        print('MISSING_SOURCE',str(p)); continue
    raw=p.read_bytes(); digest=hashlib.sha256(raw).hexdigest()
    dest=out/'sources'/rel
    dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(raw)
    manifest.append({'path':str(p),'sha256':digest,'copy':str(dest),'copy_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
    print('SOURCE',str(p),'SHA256',digest)
    for i,line in enumerate(raw.decode().splitlines(),1):
        print(f'{i:4}: {line}')
p=base/'data_size_learning_curve_v1/plan.json'
raw=p.read_bytes(); plan=json.loads(raw)
manifest.append({'path':str(p),'sha256':hashlib.sha256(raw).hexdigest()})
print('PLAN_SHA256',hashlib.sha256(raw).hexdigest())
print('PLAN_KEYS',list(plan))
print('QUEUE_TYPE',type(plan.get('queue')).__name__)
queue=plan.get('queue')
print('QUEUE_PREVIEW',json.dumps(queue[:3] if isinstance(queue,list) else queue))
print('QUEUE_LENGTH',len(queue))
(out/'source_manifest.json').write_text(json.dumps(manifest,indent=2))
