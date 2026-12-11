import tarfile,json,hashlib,math,zipfile,importlib.util,ast
from pathlib import Path

out=Path('outputs/cutoff_full106_v1')
with tarfile.open(r'C:/Users/12254/Downloads/skillformer_r2_results_backup.tar.gz') as t:
    old={m.name:t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
with tarfile.open(r'C:/Users/12254/Downloads/skillformer_cutoff_sensitivity_backup.tar.gz') as t:
    new={m.name:t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
ids=json.loads(old['diagnostic_r2_full_ids.json'])
panelids=set(json.loads(new['cutoff_sensitivity_v1/scene_ids.json']))
rows=[]
for sid in sorted(ids):
    m=json.loads(old['diagnostic_pools_val_v1/'+sid+'.json'])
    if m['N']<=40: continue
    path='diagnostic_r2_cutoff_sensitivity_v1/'+sid+'/result.json'
    rows.append(dict(scene_id=sid,N=m['N'],K=m['K'],pool_sha256=m['npz_sha256'],
        r2_full=math.comb(m['K'],2)*math.comb(m['N']-m['K'],2),
        completed_reference_sha256=hashlib.sha256(new[path]).hexdigest() if path in new else None))
assert len(rows)==106 and sum(bool(r['completed_reference_sha256']) for r in rows)==12
assert max(r['r2_full'] for r in rows)<=500000
remaining=[r['scene_id'] for r in rows if not r['completed_reference_sha256']]
manifest=dict(scopes='All 106 r2-feasible scenes with N>40, preserving completed 12-scene panel; no outcome-based selection.',
    run_manifest=json.loads(new['diagnostic_r2_cutoff_sensitivity_v1/run_manifest.json']),
    total_scenes=106,previously_complete=12,initial_remaining=94,
    total_full_subsets=sum(r['r2_full'] for r in rows),
    initial_remaining_full_subsets=sum(r['r2_full'] for r in rows if not r['completed_reference_sha256']),scenes=rows)
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
(out/'initial_remaining_ids.json').write_text(json.dumps(remaining,indent=2)+'\n',encoding='utf-8')

# Validate read-only checks using actual archived pools/results in a test fixture.
fixture=Path('work/full106_validation_fixture')
for name,contents in old.items():
    if name.startswith('diagnostic_pools_val_v1/') and name.endswith('.npz'):
        dest=fixture/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(contents)
for name,contents in new.items():
    if name.startswith('diagnostic_r2_cutoff_sensitivity_v1/'):
        dest=fixture/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(contents)
spec=importlib.util.spec_from_file_location('full106check',out/'check.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
done,rest=module.inspect(fixture,manifest,verify_pools=True)
assert len(done)==12 and rest==remaining
ast.parse((out/'check.py').read_text())
for f in out.iterdir():
    if f.suffix=='.sh':
        f.write_bytes(f.read_bytes().replace(b'\r\n',b'\n'))
with zipfile.ZipFile('outputs/cutoff_full106_v1.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(out.iterdir()):
        if f.is_file(): z.write(f,'cutoff_full106_v1/'+f.name)
print('Validation passed: completed=12 remaining=94; exact maximum=',max(r['r2_full'] for r in rows))
print('Remaining combinations:',manifest['initial_remaining_full_subsets'])
print('Remaining hours using sensitivity actual:',manifest['initial_remaining_full_subsets']/2513178*(599*60+52.985)/3600)
print('Package:',Path('outputs/cutoff_full106_v1.zip').stat().st_size,'bytes')
