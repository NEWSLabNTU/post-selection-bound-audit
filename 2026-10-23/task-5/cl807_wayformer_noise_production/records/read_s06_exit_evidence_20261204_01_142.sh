#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

root=Path('/tmp3/thsxw_wf/cl807/production_s20261006_r1')
trace=root.parent/'s06_production_r4/production_exec_01'
for p in (trace/'exit.txt',root/'records/N1b_a0_S.gpu.json',root/'records/N1b_a0_S.gpu.before.json',
          root/'records/N1b_a0_S.gpu.mtr_admission.json'):
    if not p.is_file():
        print('CL807_S06_EXIT_EVIDENCE_ABSENT',str(p));continue
    raw=p.read_bytes();doc=json.loads(raw) if p.suffix=='.json' else raw.decode()
    if p.name=='N1b_a0_S.gpu.json':
        samples=doc.get('during',[])
        summary={k:v for k,v in doc.items() if k not in ('during','forward_batches')}
        summary.update(during_count=len(samples),last_samples=samples[-4:],forward_batch_count=len(doc.get('forward_batches',[])))
        doc=summary
    print('CL807_S06_EXIT_EVIDENCE',json.dumps(dict(path=str(p),sha256=sha256(raw).hexdigest(),
        bytes=len(raw),mtime=datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='milliseconds'),data=doc),sort_keys=True),flush=True)
for name in ('stdout.txt','stderr.txt'):
    p=trace/name;raw=p.read_bytes()
    print('CL807_S06_ORIGINAL_LOG',json.dumps(dict(path=str(p),sha256=sha256(raw).hexdigest(),bytes=len(raw),
        raw_text=raw[-30000:].decode('utf-8','replace')),sort_keys=True),flush=True)
print('CL807_S06_EXIT_EVIDENCE_READ_AT',datetime.now().astimezone().isoformat(timespec='milliseconds'))
PY
