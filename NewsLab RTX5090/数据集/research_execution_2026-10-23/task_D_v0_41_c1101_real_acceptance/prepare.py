import hashlib,json,shutil,tarfile
from pathlib import Path
R=Path(__file__).resolve().parent
C=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10_1')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(C/'HANDOFF.json')=='b17364ea5d87e63d33c4697a2fd52c827908eee293f7e421e4a84ff7e8136ead'
checks=[]
for line in (C/'SHA256SUMS.txt').read_text().splitlines():
    expected,name=line.split(None,1);name=name.strip().lstrip('*')
    actual=sha(C/name);assert actual==expected,(name,actual,expected)
    checks.append({'path':name,'sha256':actual})
P=R/'package';P.mkdir()
shutil.copytree(C/'code',P/'code')
(P/'tests').mkdir();shutil.copy2(C/'tests/test_process_fence.py',P/'tests/test_process_fence.py')
shutil.copytree(R.parent/'task_D_v0_34_c19_real_index_integration/package/D',P/'D')
shutil.copy2(R.parent/'task_D_v0_34_c19_real_index_integration/package/run_isolated.py',P/'base_isolated.py')
(P/'inputs').mkdir()
for name in ('ISOLATED_INPUT_LOCK.json','FULL_RECORDING_EXPECTED_SCENES.json','TINY_COMPANION_BOUND_ROW.json'):
    shutil.copy2(R.parent/'task_D_v0_39_full_recording_test_lock'/name,P/'inputs'/name)
with (R/'C_VERIFICATION.json').open('x') as f:json.dump({'pass':True,'files':checks,'production_authorized':False},f,indent=2)
files={str(p.relative_to(P)).replace('\\','/'):sha(p) for p in P.rglob('*') if p.is_file()}
with (P/'FILES.json').open('x') as f:json.dump(files,f,indent=2)
with tarfile.open(R/'package.tar','w') as t:t.add(P,arcname='package')
print(json.dumps({'verified_C_files':len(checks),'bundle_files':len(files),'tar_sha256':sha(R/'package.tar')}))
