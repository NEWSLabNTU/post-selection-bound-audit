#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
R=Path('/tmp3/thsxw_wf')
def emit(tag,obj): print(tag,json.dumps(obj,sort_keys=True),flush=True)
def doc(p):
 b=p.read_bytes(); emit('FILE',dict(path=str(p),sha256=sha256(b).hexdigest(),bytes=len(b),text=b.decode())); return json.loads(b)
emit('OBSERVED',datetime.now().astimezone().isoformat())
d=json.loads((R/'formal_v3_2/daemon_state.json').read_bytes())
for name in ('formal-s20261006-v1','formal-s20261007-v1','formal-s20261008-v1'):
 p=R/'train'/name
 lines=[json.loads(x) for x in (p/'RUN_LINEAGE.jsonl').read_bytes().splitlines()]
 last=lines[-1]; q=p/'runs'/last['run_id']
 doc(q/'run_record.json'); doc(q/'run_end_record.json')
 launch=d['launch_records'][name]
 for k in ('config','application'):
  z=Path(launch[k]); assert z.parent==R/'formal_v3_2/configs'
  obj=doc(z); assert sha256(z.read_bytes()).hexdigest()==launch[k+'_sha256']
 ck=Path(last['checkpoint_path']); assert ck.parent==p/'checkpoints'
 h=sha256()
 with ck.open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 emit('CHECKPOINT',dict(path=str(ck),bytes=ck.stat().st_size,observed=h.hexdigest(),expected=last['checkpoint_sha256'],match=h.hexdigest()==last['checkpoint_sha256']))
 emit('EPOCHS',dict(run=name,epochs=[x['epoch'] for x in lines if x.get('kind')=='checkpoint_complete']))
emit('LOG_NAMES',sorted(x.name for x in (R/'formal_v3_2/logs').iterdir()))
PY
