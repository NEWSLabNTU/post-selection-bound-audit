#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
print('OBSERVED',datetime.now().astimezone().isoformat(),flush=True)
for seed in (20261006,20261007,20261008):
 p=Path('/tmp3/thsxw_wf/formal_logs')/f'formal-s{seed}-v1.out'
 with p.open('rb') as f:
  size=p.stat().st_size; offset=max(0,size-65536); f.seek(offset); b=f.read(65536)
 lines=b.splitlines()
 if offset: lines=lines[1:]
 rows=[json.loads(x) for x in lines if x.startswith(b'{')]
 print('STDOUT_TERMINAL',json.dumps(dict(path=str(p),bytes=size,offset=offset,tail_sha256=sha256(b).hexdigest(),tail=b.decode(errors='replace'),last_json=rows[-1] if rows else None),sort_keys=True),flush=True)
PY
