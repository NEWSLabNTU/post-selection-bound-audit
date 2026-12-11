#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
df -B1 /tmp3
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');seven=root/'seed_20261007';eight=root/'seed_20261008'
def read(p):return json.loads(p.read_bytes())
def digest(p):return sha256(p.read_bytes()).hexdigest()
paths={'certificate_launch':seven/'certificate_r7_a01/launch.json','certificate_plan':seven/'certificate_r7_a01/PLAN.json','scope_launch':seven/'S07_SCOPE.launch.json','formal_gpu':seven/'formal.gpu.json'}
refs={k:dict(path=str(p),sha256=digest(p)) for k,p in paths.items()}
launch=read(paths['certificate_launch']);plan=read(paths['certificate_plan']);scope=read(paths['scope_launch'])
terminal=read(seven/'S07_SCOPE.terminal.json') if (seven/'S07_SCOPE.terminal.json').is_file() else None
assert plan['seed']==launch['seed']==scope['seed']==20261007 and plan['parent_pid']==launch['pid'],'07 lineage differs'
print('CL788_S08_SEGMENTED_PREFLIGHT',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),seed08_directory_exists=eight.exists(),seed08_members=sorted(p.name for p in eight.iterdir()) if eight.is_dir() else [],refs=refs,certificate_launch=launch,certificate_plan_summary=dict(seed=plan['seed'],parent_pid=plan['parent_pid'],workers=len(plan['assignments']),cache_sha256=plan['cache_sha256']),scope_launch=scope,scope_terminal=terminal,parallel_worker_results=[p.name for p in (seven/'certificate_r7_a01').glob('parallel_*.json')]),sort_keys=True),flush=True)
PY
