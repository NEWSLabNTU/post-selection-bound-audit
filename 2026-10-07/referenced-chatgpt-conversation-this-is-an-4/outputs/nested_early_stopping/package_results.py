from bootstrap import *
import zipfile,json
plan=read(HERE/'plan.json');root=Path(plan['run_root']);assert read(root/'audit/final_protocol_audit.json')['passed']
path=HERE.parent/'cross_backbone_nested_early_stopping_results_v1.zip';checks={}
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for q in HERE.rglob('*'):
        if not q.is_file() or '__pycache__' in q.parts or q.name=='DELIVERY_MANIFEST.json' or q.suffix=='.partial':continue
        name='nested_early_stopping/'+str(q.relative_to(HERE)).replace('\\','/');data=q.read_bytes();checks[name]=sha(q);z.writestr(name,data)
    # Small original frontend assets permit replay of the repaired and legacy donors.
    for q in ASSETS.rglob('*'):
        if not q.is_file() or '__pycache__' in q.parts:continue
        name='replay_inputs/nested_assets/'+str(q.relative_to(ASSETS)).replace('\\','/')
        checks[name]=sha(q);z.writestr(name,q.read_bytes())
    z.writestr('SHA256_MANIFEST.json',json.dumps(checks,indent=2))
with zipfile.ZipFile(path) as z:
    import hashlib
    for name,h in checks.items():assert hashlib.sha256(z.read(name)).hexdigest()==h
write(HERE/'DELIVERY_MANIFEST.json',dict(completed=True,CPU_only=True,strict_nested_domains=True,repair_folds=[3,4],
    independent_choices=10,inner_selector_trajectories=120,scratch_refits=30,archive=path.name,bytes=path.stat().st_size,
    sha256=sha(path),files=len(checks),old_cache_controls_not_mixed=True))
print('STRICT_NESTED_RESULT_ARCHIVE_COMPLETE',path.stat().st_size)
