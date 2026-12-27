#!/bin/bash
set -eu
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/out/s08_zero/zero
date -Is
python3 -IB - <<'PY'
import json,hashlib,pathlib
for a,b in [(4500,5250),(5250,5858)]:
 p=pathlib.Path('seg_%d_%d'%(a,b))
 t=json.loads((p/'SEG_VERIFIED.json').read_bytes())
 v=(p/'SHA256SUMS.txt').read_bytes()
 assert hashlib.sha256(v).hexdigest()==t['sha256sums_sha256']
 x=(p/'R_WINDOWS.jsonl').read_bytes()
 assert (hashlib.sha256(x).hexdigest()+'  R_WINDOWS.jsonl') in v.decode().splitlines()
 r=[json.loads(z) for z in x.splitlines()]
 assert t['range']==[a,b]
 for kind in ['n1','n2']:
  d=(p/kind/'LEDGER.jsonl').read_bytes()
  assert hashlib.sha256(d).hexdigest()==t[kind+'_ledger_sha256']
  ords=[json.loads(v)['ordinal'] for v in d.splitlines()]
  assert len(ords)==len(set(ords)) and all(a<=k<b for k in ords)
  if kind=='n1':assert sorted(ords)==[z['ordinal'] for z in r] and len(r)==t['totals']['R_windows']
  else:assert sorted(ords)==list(range(a,b))
 print('failed_last_rows',sum(j['last_batch_rows'] for j in r if not j['pass']),'fullnonzero',sum(j['full_batches_max_six_m']>0 for j in r))
 bad=[z for z in r if z['full_batches_max_six_m']>1e-4]
 print(a,b,'V',t['totals'],'R fails',sum(not z['pass'] for z in r),'full_1e4',len(bad),'full_1e3',sum(z['full_batches_max_six_m']>1e-3 for z in r),'last128_windows',sum(z['last_batch_rows']==128 for z in r),'last128_diff',sum(z['last_batch_rows']==128 and z['max_six_m']>0 for z in r),'top1diff',sum(not z['top1_same'] for z in r),'full_peak',max(z['full_batches_max_six_m'] for z in r))
 print("full128_any",sum(j["last_batch_rows"]==128 and any(j[q] for q in ("max_six_m","max_prob","max_64_m","kept_ids_or_order_differ")) for j in r))
PY
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv
tmux list-panes -a -F '#{session_name} #{pane_dead}'
