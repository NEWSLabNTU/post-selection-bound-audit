"""Verified results and byte-preserved frozen input snapshot, without credentials."""
from pathlib import Path
import hashlib,json,zipfile
here=Path(__file__).absolute().parent;workspace=here.parents[1]
data=workspace/'work/objective_snapshot'
audit=json.loads((here/'results_local_cpu/audit/final_protocol_audit.json').read_text());assert audit['passed']
def pack(path,files):
    checks={}
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for source,name in files:
            blob=source.read_bytes();checks[name]=hashlib.sha256(blob).hexdigest();z.writestr(name,blob)
        z.writestr('SHA256_MANIFEST.json',json.dumps(checks,indent=2))
    with zipfile.ZipFile(path) as z:
        for name,h in checks.items():assert hashlib.sha256(z.read(name)).hexdigest()==h
    return dict(path=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),files=len(checks))
files=[]
for p in here.rglob('*'):
    if p.is_file() and '__pycache__' not in p.parts and p.name!='DELIVERY_MANIFEST.json' and not p.name.endswith('.partial'):
        files.append((p,'objective_ablation/'+str(p.relative_to(here)).replace('\\','/')))
for p in (here.parent/'cross_backbone_validation/cross_backbone').glob('*.py'):
    files.append((p,'cross_backbone_validation/cross_backbone/'+p.name))
files.append((here.parent/'cross_backbone_validation/config.server.json','cross_backbone_validation/config.server.json'))
files.append((here.parent/'wf_diagnostics/metrics.py','wf_diagnostics/metrics.py'))
result=pack(here.parent/'cross_backbone_objective_ablation_results_v1.zip',files)
features=[(p,str(p.relative_to(data)).replace('\\','/')) for p in (data/'features').rglob('*.npz')]
features += [(data/name,name) for name in ('panel.json','PROVENANCE.json')]
features += [(p,'formal_reference/'+str(p.relative_to(data/'formal_reference')).replace('\\','/')) for p in (data/'formal_reference/gains').rglob('*') if p.is_file()]
for folder in ('training','tables'):
    features += [(p,'formal_reference/'+str(p.relative_to(data/'formal_reference')).replace('\\','/')) for p in (data/'formal_reference'/folder).rglob('*') if p.is_file()]
validation=workspace/'work/local_baseline_validation'
features += [(p,'local_baseline_validation/'+str(p.relative_to(validation)).replace('\\','/')) for p in validation.rglob('*') if p.is_file()]
snapshot=pack(here.parent/'objective_ablation_frozen_inputs_v1.zip',features)
manifest=dict(completed=True,main_models=120,probes=2,CPU_only=True,platform='Windows PyTorch2.7.1+cpu NumPy2.0.2',
    original_baseline_600_decisions_exact=True,original_parameters_bitwise_equal=False,
    all_main_models_retrained_in_same_environment=True,server_results_mixed=False,result_archive=result,frozen_input_archive=snapshot)
(here/'DELIVERY_MANIFEST.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps(manifest,indent=2))
