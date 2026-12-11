from pathlib import Path
import zipfile,json,hashlib,shutil
root=Path(__file__).absolute().parents[1]
with zipfile.ZipFile(root/'outputs/cross_backbone_selector_results_v2.zip') as z:
    manifest=json.loads(z.read('SHA256_MANIFEST.json'))
    name='tables/summary.json';data=z.read(name)
    assert hashlib.sha256(data).hexdigest()==manifest[name]
    p=root/'work/objective_snapshot/formal_reference'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
for model in ('SF','WF'):
    src=root/'work/local_baseline_validation'/model/'verification.json'
    dest=root/'outputs/objective_ablation/results_local_cpu/audit'/('baseline_portability_'+model+'.json')
    dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
print('ORIGINAL_BASELINE_REFERENCE_AND_PORTABILITY_AUDIT_SAVED')
