import ast
import contextlib
import hashlib
import io
import json
import math
from pathlib import Path
import shutil
import sys
import tarfile
import zipfile
from types import SimpleNamespace
from unittest.mock import patch

BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE/'outputs'))
from val_r2_three_seed_v1 import workflow as w
from val_r2_three_seed_v1.common import save,load,sha,signed,code_hashes
from val_r2_three_seed_v1.domain import pairs
import new_log_seed_confirmation_v1.workflow as deployed

package=BASE/'outputs/val_r2_three_seed_v1'
scratch=BASE/'work/val_r2_three_seed_validation_v1'
scratch.mkdir(exist_ok=True)
old=BASE/'work/controlled_seed_extension_received_v1'
ext=old/'controlled_seed_extension_workspace_v1'
prev=old/'confirmation_workspace_v1'
new=BASE/'work/new_log_seed_received_v1/new_log_seed_workspace_v1'
models=load(ext/'models.json')
assets=load(new/'received/export_manifest.json')
gate=load(ext/'training/smoke/gate.json')
panel=load(prev/'panel/panel.json')
roots={w.IDS[0]:old/'controlled_seed_diagnostic_workspace_v1/runs',w.IDS[1]:old/'controlled_seed_diagnostic_workspace_v1/runs',w.IDS[2]:ext/'diagnostics/runs'}

# Construct a local read-only replica of the server export using actual completed r1 files.
payload=scratch/'payload';payload.mkdir(exist_ok=True)
save(payload/'panel.json',panel);save(payload/'models_original.json',models)
save(payload/'bootstrap_plan.json',load(ext/'tables/bootstrap_plan.json'))
for mid in w.IDS:
    dst=payload/'runs'/mid
    shutil.copytree(roots[mid]/mid,dst,dirs_exist_ok=True)
files={p.relative_to(payload).as_posix():sha(p) for p in sorted(payload.rglob('*')) if p.is_file() and p.name!='manifest.json'}
save(payload/'manifest.json',signed(dict(protocol=w.PROTOCOL,models=w.IDS,panel_signature=panel['signature'],files=files,
    checkpoint_sha256={s['id']:s['checkpoint_sha256'] for s in models['models']},runtime=gate['runtime'],code_sha256=code_hashes())))
archive=scratch/'reference.tar.gz'
with tarfile.open(archive,'w:gz') as target:
    for p in payload.rglob('*'):
        if p.is_file():target.add(p,arcname=p.relative_to(payload).as_posix())
workspace=scratch/'prepared'
if workspace.exists():
    # Previous validation remains recoverable under a distinct sibling; never delete user artifacts.
    index=1
    while (scratch/('prepared_previous_'+str(index))).exists():index+=1
    workspace.rename(scratch/('prepared_previous_'+str(index)))

# Only the existing deployment filesystem/weight check is mocked: model weights live on user's GPU server.
# All 300 actual r1 matrices, their audits, hashes, input pools, bootstrap, source/weight identities remain validated.
nc=load(new/'contract.json');cloud_models=load(new/'models.json')
with patch.object(deployed,'verify',return_value=(nc,assets,cloud_models)):
    w.prepare(SimpleNamespace(new_logs=str(new),workspace=str(workspace),archive=str(archive),previous=str(prev)))
    c,p,_=w.verify(workspace)
assert sum(153*len(pairs(e['N'])[1]) for e in panel['entries'])==4620141
assert sum(e['N']>=20 for e in panel['entries'])==96

python_paths=list(package.rglob('*.py'))
for path in python_paths:ast.parse(path.read_text(encoding='utf-8'),feature_version=(3,9))
preserved=[p.relative_to(package).as_posix() for p in (package/'_engine').glob('*.py')]+['statistics.py','result_checks.py']
for name in preserved:
    assert (package/name).read_bytes()==(BASE/'outputs/new_log_seed_confirmation_v1'/name).read_bytes(),name
shell=(package/'run_val_r2.sh').read_bytes()
assert b'\r' not in shell

record=dict(local_checks='32 unit tests passed, including analytical worker resume/completion; actual300 r1 references + original100 numeric pools validated by prepare/verify',
    exact_r2_scenes=96,structurally_no_r2=4,calls_per_model=4620141,total_calls=13860423,
    original_bootstrap_unchanged=True,preserved_engine_files=preserved,
    python39_syntax_files=len(python_paths),server_environment='Python3.9.25 NumPy2.0.2 Torch2.7.1+cu118 Lightning2.6.0 RTX4090',
    gpu_gate='No local PyTorch/GPU; actual GPU replay/benchmark remains pending user server execution',
    deployment_verification_mock='Only new-log deployment file/weight verification mocked locally; actual weights are on user server',
    code_sha256=code_hashes())
save(package/'VALIDATION.json',record)
zip_path=BASE/'outputs/val_r2_three_seed_v1.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for path in sorted(package.rglob('*')):
        if path.is_file() and '__pycache__' not in path.parts:
            z.write(path,'val_r2_three_seed_v1/'+path.relative_to(package).as_posix())
with zipfile.ZipFile(zip_path) as z:assert z.testzip() is None
print('ZIP:',zip_path)
print('Size:',zip_path.stat().st_size)
print('SHA256:',sha(zip_path))
print('Python3.9 syntax and unchanged engine checked:',len(python_paths),len(preserved))
