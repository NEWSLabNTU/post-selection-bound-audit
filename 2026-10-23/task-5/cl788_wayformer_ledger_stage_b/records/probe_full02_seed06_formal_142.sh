#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
import json
from pathlib import Path

home = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006')
formal = home/'formal'
step = json.loads((home/'formal.step.json').read_bytes())
controls = json.loads((home/'model_check.step.json').read_bytes())
complete = json.loads((formal/'COMPLETE.json').read_bytes())
if (step['status'],controls['status'],complete['actions'],complete['windows'],step['ledger']['sha256']) != (
        'completed','completed',2563170,2915,complete['ledger_sha256']):
    raise ValueError('formal not in the accepted completed state')
paths = dict(formal_header=formal/'HEADER.json',formal_index=formal/'INDEX.json',formal_complete=formal/'COMPLETE.json',
             formal_gpu=home/'formal.gpu.json',model_check=home/'model_check.json',final_checkpoint=home/'final_checkpoint.json')
snapshot = {}
for key,path in paths.items():
    digest = complete['ledger_sha256'] if key == 'formal_index' else sha256(path.read_bytes()).hexdigest()
    snapshot[key] = dict(path=str(path),sha256=digest,bytes=path.stat().st_size)
if (snapshot['formal_complete']['sha256'],snapshot['formal_gpu']['sha256'],snapshot['model_check']['sha256']) != (
        step['output']['sha256'],step['gpu']['receipt']['sha256'],controls['output']['sha256']):
    raise ValueError('formal snapshot differs from the step identities')
with paths['formal_index'].open('rb') as stream:
    if not stream.read(84).startswith(b'{"header_sha256":"'+snapshot['formal_header']['sha256'].encode()+b'"'):
        raise ValueError('formal index prefix differs from the final header')
print('FULL02_FORMAL06_EVIDENCE',json.dumps(snapshot,sort_keys=True),flush=True)
CL788_PY
