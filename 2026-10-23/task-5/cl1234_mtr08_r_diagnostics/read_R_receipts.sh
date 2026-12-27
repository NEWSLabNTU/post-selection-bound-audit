#!/bin/bash
set -eu
python3 -IB - <<'PY'
import hashlib,json,os,pathlib,datetime
P=pathlib.Path
def sha(b):return hashlib.sha256(b).hexdigest()
def emit(**x): print(json.dumps(x,sort_keys=True,ensure_ascii=True))
M=P('/home/thsxw/mtr_formal_241/cl1138_gpu1')
D=P('/home/thsxw/labdrive_home')
roots={'08':M/'s08/out/s08_zero/zero','06':M/'out/s06_zero/zero'}
if os.path.ismount(D):
    roots['07']=D/'mtr_formal/womd_241_20261205/s07_noise_zero_20261214/zero'
emit(at=datetime.datetime.now().astimezone().isoformat(),roots={k:str(v) for k,v in roots.items()})
for seed,root in roots.items():
 for a in range(4500 if seed=='08' else 0,5858,750):
    b=min(a+750,5858)
    p=root/('seg_%04d_%04d'%(a,b))
    if not (p/'SEG_VERIFIED.json').is_file():
        emit(seed=seed,a=a,missing=True)
        continue
    raw=(p/'SEG_VERIFIED.json').read_bytes()
    v=(p/'SHA256SUMS.txt').read_bytes()
    x=(p/'R_WINDOWS.jsonl').read_bytes()
    t=json.loads(raw)
    assert t['seed']==20261000+int(seed) and t['set']=='zero' and t['range']==[a,b]
    assert sha(v)==t['sha256sums_sha256'] and sha(x)+'  R_WINDOWS.jsonl' in v.decode().splitlines()
    rows=[json.loads(z) for z in x.splitlines()]
    assert len(rows)==t['totals']['R_windows']==len(set(z['ordinal'] for z in rows))
    assert all(a<=z['ordinal']<b and z['pass']==(z['top1_same'] and z['max_six_m']<=.001) for z in rows)
    assert max(z['max_six_m'] for z in rows)==t['R']['max_six_m']
    assert sum(not z['pass'] for z in rows)==t['R']['windows_not_passed']
    assert t['R_registered']==('PASS' if all(z['pass'] for z in rows) else 'NOT_PASSED')
    full=[z for z in rows if z['full_batches_max_six_m']>1e-4 or z['full_batches_top1_differs']]
    entry=dict(seed=seed,a=a,b=b,ckpt=t['checkpoint_sha256'],receipt_sha=sha(raw),list_sha=sha(v),r_sha=sha(x),hosts=t['hosts'],totals=t['totals'],R=t['R'],over3=sum(z['above_1e-3'] for z in rows),only_top=sum(not z['top1_same'] and not z['above_1e-3'] for z in rows),both=sum(not z['top1_same'] and z['above_1e-3'] for z in rows),full=[{k:z[k] for k in ('ordinal','max_six_m','full_batches_max_six_m','rows','last_batch_rows','top1_same')} for z in full],peak_at=max(rows,key=lambda z:z['max_six_m'])['ordinal'],last128=sum(z['last_batch_rows']==128 and z['max_six_m']>0 for z in rows))
    if seed=='08':
        entry.update(receipt=raw.decode(),failed=''.join(l for l,z in zip(x.decode().splitlines(True),rows) if not z['pass']),diag=''.join(l for l,z in zip(x.decode().splitlines(True),rows) if z['above_1e-4'] and z['pass']))
    emit(**entry)
PY
