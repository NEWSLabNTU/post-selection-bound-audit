"""Incremental reproducible bundle; references the preserved previous frozen archive."""
from core import *
import zipfile

def main():
    assert read(RESULT/'final_audit.json')['passed'] and read(RESULT/'postfit_complete.json')['passed'] and read(ROOT/'development/final_audit.json')['passed']
    path=ROOT/'selection_conditioned_results.zip';manifest={};top='selector_selection_conditioned_v1/'
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,6) as z:
        def add(q,name):
            assert name not in manifest
            b=q.read_bytes();z.writestr(name,b);manifest[name]=hashlib.sha256(b).hexdigest()
        for q in sorted(ROOT.rglob('*')):
            if not q.is_file() or q==path or q.suffix=='.zip' or q.name=='DELIVERY_MANIFEST.json' or '__pycache__' in q.parts or q.name.endswith('.partial'):continue
            rel=q.relative_to(ROOT)
            if rel.parts[:2]==('results','policy_features'):continue
            add(q,top+rel.as_posix())
        # Native SF inference can be replayed from prepared inputs without nuPlan raw DB.
        spec=read(ROOT/'development/plan.json')['models']['SF'];project=Path(spec['project_root'])
        for q in sorted(project.rglob('*')):
            if q.is_file() and (q.suffix in ['.py','.json'] or q in [Path(spec['vae_weights']),Path(spec['z_stats'])]) and '__pycache__' not in q.parts and 'output' not in q.parts:
                add(q,top+'backbone_snapshots/SF/'+q.relative_to(project).as_posix())
        add(Path(spec['checkpoint']),top+'backbone_snapshots/SF/frozen.ckpt')
        z.writestr('BUNDLE_SHA256_MANIFEST.json',json.dumps(manifest,indent=2))
    write(ROOT/'DELIVERY_MANIFEST.json',dict(file=path.name,bytes=path.stat().st_size,sha256=sha(path),files=len(manifest),contract=contract(),incremental=True,dependency_archive='cross_backbone_risk_veto_validation_v1.zip',dependency_sha256='742bf471e274b4de5ffdfa3064af79b567c64ed436b31aa825f25b6ff9af5d45',regenerate_policy_features=True,all_new_models_and_scores_included=True,new_development_native_inputs_and_backbone_weights_included=True,local_model_training=False))
    print('ARCHIVE_READY',path.stat().st_size,len(manifest),flush=True)

if __name__=='__main__':main()
