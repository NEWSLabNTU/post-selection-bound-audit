"""Freeze this new local candidate; never connects to any host."""
import hashlib,json
from pathlib import Path
H=Path(__file__).resolve().parent;P=H/'package'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,d):
    with p.open('x',encoding='utf-8') as f:json.dump(d,f,indent=2,sort_keys=True);f.write('\n')
put(P/'FILES.json',{p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()})
put(H/'LAUNCH_FILES.json',{n:sha(H/n) for n in ('deploy_once.py','candidate_chain.py','CHAIN_PATHS.json','package/FILES.json')})
print(json.dumps({'package_sha256':sha(P/'FILES.json'),'launch_sha256':sha(H/'LAUNCH_FILES.json')}))
