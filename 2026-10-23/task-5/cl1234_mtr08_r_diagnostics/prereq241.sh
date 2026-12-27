#!/bin/bash
set -eu
date -Is
nvidia-smi --query-gpu=index,name,memory.free,memory.total,driver_version --format=csv
df -B1 --output=target,avail /home /mnt/evo
python3 -IB - <<'PY'
import os, pathlib, hashlib,json
P=pathlib.Path
def sha(b):return hashlib.sha256(b).hexdigest()
M=P('/home/thsxw/mtr_formal_241/cl1138_gpu1')
N=P('/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205')
for root in (M/'out/s06_zero/zero',M/'s08/out/s08_zero/zero',N/'s07_noise_zero_20261214/zero'):
 p=root/'seg_5250_5858'
 if not (p/'SEG_VERIFIED.json').is_file():continue
 t=json.loads((p/'SEG_VERIFIED.json').read_bytes())
 v=(p/'SHA256SUMS.txt').read_bytes()
 x=(p/'R_WINDOWS.jsonl').read_bytes()
 assert sha(v)==t['sha256sums_sha256'] and sha(x)+'  R_WINDOWS.jsonl' in v.decode().splitlines()
 z,=[json.loads(y) for y in x.splitlines() if json.loads(y)['ordinal']==5660]
 y=(p/'n2/LEDGER.jsonl').read_bytes()
 assert sha(y)==t['n2_ledger_sha256']
 s,=[json.loads(line) for line in y.splitlines() if json.loads(line)['ordinal']==5660]
 assert s['window_id']==z['window_id']
 print('5660',t['seed'],z['window_id'],'N2_rows',s['n_rows'],'S0_batch',min(128,s['n_rows']),'N1_rows',z['rows'],'tail',z['last_batch_rows'],'full_max6',z['full_batches_max_six_m'],'full_max64',z['full_batches_max_64_m'],'same_top',z['top1_same'])
pkg=N/'s06_noise_zero_20261214/pkg'
print('07paths',[(str(x),x.is_dir()) for x in (N/'s07_noise_zero_20261214',N/'s07_noise_zero_20261214/zero')])
for f in ('queue.log','pull.log'):
 p=pkg/f
 if not p.is_file():print('missing',f);continue
 lines=p.read_text(errors='replace').splitlines()
 print(f,'latest',lines[-1][:165] if lines else 'empty')
 for x in [x for x in lines if ('ZQ_CLAIMED' in x or 'ZQ_ROW_DONE' in x or 'ZQ_STOP' in x or 'PULL_PLACED' in x or 'ZQ_STEP_END 07_order' in x)][-13:]:print(x[:160])
for root in [P('/home/thsxw'),P('/mnt/evo/thsxw'),P('/home/thsxw/labdrive_home'),P('/mnt/disk1/thsxw')]:
 a=root/'ndpnet_densetnt_evalprep_20261203'
 print('preflight',a,[(str(k),(a/k).exists()) for k in ['.','venv/bin/python','native_v1/windows.jsonl','entry','sources','weights/epoch32.ckpt']], 's08', (root/(a.name+'_s08_20261211')/'weights/epoch32.ckpt').exists())
for n in ['ndpnet','densetnt']:
 a=P('/home/thsxw/womd_recv_v1')/n
 print('receiver',n,[(k,(a/k).exists()) for k in ['.','venv/bin/python','native_v1/windows.jsonl','entry','sources','weights','LANDED_CL1169.json']])
PY
date -Is
