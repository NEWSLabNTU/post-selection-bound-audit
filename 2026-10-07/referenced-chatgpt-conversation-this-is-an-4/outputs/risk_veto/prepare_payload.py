from pathlib import Path
import json,zipfile,hashlib
ROOT=Path(__file__).absolute().parent;W=ROOT.parents[1]
out=ROOT/'assets.zip';manifest={}
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,6) as z:
    def add(q,n):
        data=q.read_bytes();z.writestr(n,data);manifest[n]=hashlib.sha256(data).hexdigest()
    a=W/'work/nested_assets'
    for q in a.rglob('*'):
        if q.is_file() and (q.relative_to(a).parts[0] in ('prepared','native_inputs') or q.name in ('motion_protocol.json','vae_weights.pt','z_stats.pt')):add(q,'assets/'+q.relative_to(a).as_posix())
    a=W/'outputs/nested_early_stopping/results/motion'
    for q in a.rglob('*'):
        if q.is_file() and ('descriptors' in q.parts or q.name in ('model.json','complete.json')):add(q,'existing_motion/'+q.relative_to(a).as_posix())
    for pkg in ['skill_context_selector_v2','skill_future_selector_v1_1']:
        a=W/'outputs/cross_backbone_validation/legacy'/pkg
        for q in a.glob('*.py'):add(q,'vendor/'+pkg+'/'+q.name)
    a=W/'outputs/cross_backbone_validation/cross_backbone'
    for n in ['common.py','features.py','legacy_core.py','__init__.py']:add(a/n,'vendor/cross_backbone/'+n)
    z.writestr('ASSETS_MANIFEST.json',json.dumps(manifest,indent=2))
print('ASSETS_BYTES',out.stat().st_size)
