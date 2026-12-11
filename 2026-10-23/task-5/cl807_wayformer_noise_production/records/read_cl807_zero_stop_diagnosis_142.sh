#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

root=Path('/tmp3/thsxw_wf/cl807/r4_s04_a02')
files=(
 'records/zero_rehearsal_resume.gpu.before.json',
 'records/zero_rehearsal_resume.gpu.json',
 'records/zero_production_admission.json',
 'records/zero_exec_02/stdout.txt',
 'records/zero_exec_02/stderr.txt',
 'records/zero_exec_02/exit.txt',
)
for name in files:
    p=root/name
    raw=p.read_bytes()
    print('CL807_ZERO_STOP_FILE',json.dumps(dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest(),
          mtime=datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='milliseconds')),sort_keys=True))
    if name.endswith('before.json') or name.endswith('_admission.json'):
        print('CL807_ZERO_STOP_RECORD',json.dumps(dict(name=name,data=json.loads(raw)),sort_keys=True))
    elif name.endswith('.gpu.json'):
        doc=json.loads(raw)
        batches=doc['forward_batches']
        print('CL807_ZERO_REHEARSAL_GPU',json.dumps(dict(
            status=doc['status'],started=doc['started'],ended=doc['ended'],
            actions=doc['actions'],peak_allocated_bytes=max(x['peak_allocated_bytes'] for x in batches),
            peak_reserved_bytes=max(x['peak_reserved_bytes'] for x in batches),
            batch_count=len(batches)),sort_keys=True))
    else:
        print('CL807_ZERO_ORIGINAL_TEXT',json.dumps(dict(name=name,text=raw.decode('utf-8')),sort_keys=True))
for scope in ('rehearsal','production'):
    for gate in ('R','V'):
        path=root/f'records/{scope}_{gate}.json'
        print('CL807_ZERO_STOP_GATE',json.dumps(dict(scope=scope,gate=gate,exists=path.is_file()),sort_keys=True))
CL807_PY
