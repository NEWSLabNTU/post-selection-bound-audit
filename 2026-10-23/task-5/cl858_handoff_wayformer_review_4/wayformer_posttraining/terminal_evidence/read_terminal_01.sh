#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
R=Path('/tmp3/thsxw_wf')
def emit(tag, obj): print(tag, json.dumps(obj,sort_keys=True),flush=True)
def doc(p):
 b=p.read_bytes(); emit('FILE',dict(path=str(p),sha256=sha256(b).hexdigest(),bytes=len(b),text=b.decode())); return json.loads(b)
emit('OBSERVED',datetime.now().astimezone().isoformat())
d=doc(R/'formal_v3_2/daemon_state.json')
for name,row in sorted(d['runs'].items()):
 if name not in ('formal-s20261006-v1','formal-s20261007-v1','formal-s20261008-v1'): raise ValueError('unexpected run')
 p=R/'train'/name
 emit('TOP',dict(path=str(p),names=sorted(x.name for x in p.iterdir())))
 b=(p/'RUN_LINEAGE.jsonl').read_bytes(); lines=b.splitlines(); emit('LINEAGE',dict(path=str(p/'RUN_LINEAGE.jsonl'),sha256=sha256(b).hexdigest(),rows=len(lines),first=json.loads(lines[0]),last=json.loads(lines[-1])))
 rid=json.loads(lines[-1])['run_id']; q=p/'runs'/rid
 emit('RUN_TOP',dict(path=str(q),names=sorted(x.name for x in q.iterdir())))
 pid=row.get('pid'); cp=Path('/proc')/str(pid)/'cmdline'
 emit('PROCESS',dict(run=name,pid=pid,cmdline=cp.read_bytes().decode(errors='replace') if cp.exists() else None))
emit('DAEMON_TOP',dict(names=sorted(x.name for x in (R/'formal_v3_2').iterdir())))
PY
