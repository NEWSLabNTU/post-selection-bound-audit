#!/bin/bash
# Read only on 142; prints bounded terminal handoff metadata, never copies weights.
set -eu
python3 -I -B - <<'PY'
from pathlib import Path
import json,hashlib
root=Path('/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1').resolve()
rows=[json.loads(s) for s in (root/'RUN_LINEAGE.jsonl').read_bytes().splitlines()]
starts=[r for r in rows if r['kind']=='run_start']
assert len(starts)==1,'unexpected run lineage; check approved launch'
start=starts[0]
rd=(root/'runs'/start['run_id']).resolve()
assert rd.is_relative_to(root)
f=rd/'run_end_record.json'
if not f.is_file():
 ck=[r for r in rows if r['kind']=='checkpoint_complete']
 print('WAIT_FINAL_RECEIPT',ck[-1]['epoch'] if ck else 0)
 raise SystemExit(0)
r=json.loads(f.read_bytes())
assert r['run_id']==start['run_id'] and r['terminal_state']=='finished'
assert r['completed_epochs']==r['target_epochs']==150
t=r['last_complete_checkpoint']
assert t['epoch']==150 and sum(1 for k in rows if k['kind']=='checkpoint_complete' and k['epoch']==150 and k['checkpoint_sha256']==t['checkpoint_sha256'] and k['run_id']==r['run_id'])==1
p=Path(t['checkpoint_path']).resolve()
assert p.is_relative_to(root)
h=hashlib.sha256()
with p.open('rb') as s:
 for b in iter(lambda:s.read(8388608),b''):h.update(b)
assert h.hexdigest()==t['checkpoint_sha256']
print('P1_TERMINAL_CKPT_VERIFIED',json.dumps({'run':r['run_id'],'epoch':150,'step':t['global_step'],'receipt':str(f),'checkpoint':str(p),'sha256':h.hexdigest(),'bytes':p.stat().st_size}))
PY

