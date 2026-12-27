#!/bin/bash
set -eu
date -Is
Z=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
grep -E 'ZQ_(CLAIMED|ROW_DONE|STOP|DONE|STEP 07_|STEP_END 07_)' "$Z/queue.log" | tail -n 20 | cut -c1-180
tail -n 1 "$Z/queue.log" | cut -c1-180
for f in "$Z"/claims/zero__07__*; do [ -f "$f" ] && echo "$(basename "$f") $(cut -c1-100 "$f")"; done
python3 -IB - <<'PY'
import json,hashlib,pathlib
R=pathlib.Path('/mnt/wd/thsxw/thsxw_mtr_womd07_139_zero_20261214/zero')
sha=lambda b:hashlib.sha256(b).hexdigest()
for a in range(0,5858,750):
 b=min(a+750,5858)
 p=R/('seg_%04d_%04d'%(a,b))
 if not (p/'SEG_VERIFIED.json').is_file():print('no_final',a,b);continue
 raw=(p/'SEG_VERIFIED.json').read_bytes()
 t=json.loads(raw)
 v=(p/'SHA256SUMS.txt').read_bytes()
 x=(p/'R_WINDOWS.jsonl').read_bytes()
 assert t['seed']==20261007 and t['set']=='zero' and t['range']==[a,b]
 assert sha(v)==t['sha256sums_sha256'] and sha(x)+'  R_WINDOWS.jsonl' in v.decode().splitlines()
 rows=[json.loads(z) for z in x.splitlines()]
 assert len(rows)==t['totals']['R_windows']==len(set(z['ordinal'] for z in rows))
 assert all(a<=z['ordinal']<b and z['pass']==(z['top1_same'] and z['max_six_m']<=.001) for z in rows)
 assert max(z['max_six_m'] for z in rows)==t['R']['max_six_m']
 assert sum(not z['pass'] for z in rows)==t['R']['windows_not_passed']
 print('R07',json.dumps(dict(receipt=sha(raw),R=t['R'],span=[a,b],totals=t['totals'],over3=sum(z['above_1e-3'] for z in rows),both=sum(not z['top1_same'] and z['above_1e-3'] for z in rows),peak=max(rows,key=lambda z:z['max_six_m'])['ordinal'],full=[(z['ordinal'],z['full_batches_max_six_m']) for z in rows if z['full_batches_max_six_m']>1e-4])),flush=True)
PY
date -Is
