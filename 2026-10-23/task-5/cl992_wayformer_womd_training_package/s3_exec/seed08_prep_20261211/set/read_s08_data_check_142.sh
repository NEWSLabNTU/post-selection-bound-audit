#!/usr/bin/env bash
set -eu
date -Iseconds
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -B -I -S - <<'PY'
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,subprocess
root=Path('/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1-readcheck')
name='womd-s20261008-v1-readcheck'
p=subprocess.check_output(['ps','-eo','pid,stat,etimes,args'],text=True)
live=[x for x in p.splitlines() if name in x and ' --stop-after data' in x]
print('READCHECK_PROCESSES',json.dumps(live))
lineage=root/'RUN_LINEAGE.jsonl'
if not lineage.exists():
    print('READCHECK_NOT_YET_RUN_START',root.exists())
    raise SystemExit(0)
starts=[r for r in map(json.loads,lineage.read_bytes().splitlines()) if r.get('kind')=='run_start']
a,=starts
assert (a['root_id'],a['mode'])==(name,'segment')
run=root/'runs'/a['run_id']
ev=[r for r in map(json.loads,(run/'run_events.jsonl').read_bytes().splitlines()) if r.get('kind') in ('run_end','gpu_bus_checked')]
print('READCHECK_FINAL_EVENTS',json.dumps(ev))
if not any(x.get('kind')=='run_end' and x.get('stopped_after')=='data' for x in ev):
    raise SystemExit(0)
reference=Path('/tmp3/thsxw_wf/womd_v1/logs/p10/p10_sample_identity_manifest.jsonl').read_bytes()
result=(run/'sample_manifest.jsonl').read_bytes()
assert sha256(reference).hexdigest()=='42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a'
assert sha256(result).hexdigest()==a['manifest_sha256']
r,s=Counter(reference.splitlines()),Counter(result.splitlines())
assert r==s and len(r)==sum(r.values())==486484
assert not list((root/'checkpoints').iterdir())
print('READCHECK_CONTENT_PASS',len(r),a['manifest_sha256'])
PY

