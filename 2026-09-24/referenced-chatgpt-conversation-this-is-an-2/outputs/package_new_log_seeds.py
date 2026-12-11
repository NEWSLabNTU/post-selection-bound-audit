import ast
import hashlib
import json
from pathlib import Path
import zipfile

root=Path(__file__).parent/'new_log_seed_confirmation_v1'
for p in root.rglob('*.py'):ast.parse(p.read_text(encoding='utf-8'),feature_version=(3,9))
old=root.parent/'controlled_seed_extension_v1'
unchanged=['statistics.py','result_checks.py']+[p.relative_to(root).as_posix() for p in (root/'_engine').glob('*.py')]
for name in unchanged:assert (root/name).read_bytes()==(old/name).read_bytes(),name
oldnative=root.parent/'confirmation_experiment_v1/confirmation_experiment_v1'
for name in ('data.py','extract.py','common.py','deployment.py'):assert (root/'_native'/name).read_bytes()==(oldnative/name).read_bytes()
v=dict(cpu_tests_passed=22,python39_syntax_passed=True,unchanged_inference_and_statistics=unchanged,
       original_native_extractor_unchanged=True,actual_inventory_unattempted_parents=20,
       minimum_input_eligible_parents=10,actual_native_extraction_gpu_replay_and_inference='Pending user server execution; no local GPU test claimed.')
(root/'VALIDATION.json').write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
archive=root.with_suffix('.zip')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as f:
    for p in sorted(root.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts:f.write(p,p.relative_to(root.parent).as_posix())
with zipfile.ZipFile(archive) as f:assert f.testzip() is None
print(archive);print('bytes',archive.stat().st_size);print('SHA256',hashlib.sha256(archive.read_bytes()).hexdigest())
