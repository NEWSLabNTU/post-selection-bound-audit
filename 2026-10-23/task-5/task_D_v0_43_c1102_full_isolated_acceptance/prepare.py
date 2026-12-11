import hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parent
C=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10_2')
old=R.parent/'task_D_v0_41_c1101_real_acceptance'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(C/'HANDOFF.json')=='f44f2e34e6f8e46dff7f23500f5871526debddb6a62937823a24088a1fc1fbe7'
files=[]
for line in (C/'SHA256SUMS.txt').read_text().splitlines():
 h,n=line.split(None,1);n=n.strip().lstrip('*');assert sha(C/n)==h,n;files.append({'path':n,'sha256':h})
P=R/'package';P.mkdir();shutil.copytree(C/'code',P/'code');(P/'tests').mkdir()
shutil.copy2(C/'tests/test_process_fence.py',P/'tests/test_process_fence.py')
shutil.copy2(C/'font_discovery_policy.json',P/'font_discovery_policy.json')
shutil.copytree(old/'package/D',P/'D');shutil.copytree(old/'package/inputs',P/'inputs')
for n in ('base_isolated.py','run_lifecycle.py'):shutil.copy2(old/'package'/n,P/n)
with (R/'C_VERIFICATION.json').open('x') as f:json.dump({'pass':True,'files':files,'production_authorized':False},f,indent=2)
print(json.dumps({'C_files_verified':len(files),'C_code_files':len(list((P/'code').glob('*.py')))}))
