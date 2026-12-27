#!/bin/bash
# CL1240 r2, read-only prerequisite inventory on 241. No prediction, no placement.
set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free --format=csv
base=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08
interp="$base/rt08/runtime/bin/python"
test "$(sha256sum "$interp" | cut -c1-64)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 15 "$interp" -IB - <<'PY'
from pathlib import Path as P
import json,hashlib,subprocess,importlib.util
base=P('/home/thsxw/mtr_formal_241/cl1138_gpu1/s08')
rt=base/'rt08'
out=base/'out'
pkg=base/'pkg'
picked=[3020,971,4379,2194,4454,4886,3577,191,998,3042,1956,519,5301,5820,3674,475,318,3698,1928,2008,5305,2014,2045,2621,1032,2333,2309,1765,1781,5030,4940,3804,1065,3045,214,2510,1519,1731,1050,1190,5069,4240,2410,3970,3903,2303,1528,1463,2385,1691,3098,4496,4584,441,3394,95,5591,4509,3798,4989,1235,3755,2809,5649]
assert len(picked)==len(set(picked))==64
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<22),b''):h.update(b)
    return h.hexdigest()
def pin(p,exp):
    got=digest(p)
    print('PIN',p,exp,got)
    assert got==exp
def obj(p):return json.loads(p.read_bytes())
def relative(p):
    assert not P(p).is_absolute() and '..' not in P(p).parts
    return P(p)
def h(a):return hashlib.sha256(a).hexdigest()
ck='372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6'
pin(rt/'epoch=040-bc75ecbce4eb34e50.ckpt.replica',ck)
pin(rt/'config_s08_a0004.json','b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b')
pin(pkg/'host_check.py','e27598899d7e9e31d42b7c690485fed6c9087336f12ea15bd321e5823c2b691e')
pin(pkg/'verify_zero_seg.py','b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12')
pin(pkg/'formal_LEDGER_s08.jsonl','0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55')
pin(rt/'full_inputs/INPUT.json','a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390')
checks=list(out.glob('s08_check*/HOST_CHECK*.json'))
supported=set()
for p in checks:
    x=obj(p)
    print('HOST_RECORD',p,digest(p),x['seed'],x['gpu_uuid'],x['packing'],x['pass'])
    if x['seed']==20261008 and x['checkpoint_sha256']==ck and x['pass'] and x['runtime']==str(rt):
        z=P(x['receipt'])
        assert out in z.resolve().parents
        pin(z,x['receipt_sha256'])
        supported.add((x['gpu_uuid'],x['packing']))
cards=subprocess.check_output(['nvidia-smi','--query-gpu=uuid','--format=csv,noheader'],text=True).strip().splitlines()
for i,g in enumerate(cards):
    print('COVERAGE',i,g,'formal',int((g,'formal') in supported),'certificate',int((g,'certificate') in supported))
spec=importlib.util.spec_from_file_location('check',pkg/'verify_zero_seg.py')
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
rows=v.lines_of(pkg/'formal_LEDGER_s08.jsonl')
items=obj(rt/'full_inputs/INPUT.json')['windows']
assert len(rows)==len(items)==5858
pinseg={4500:'f03ce24f550e395818f1f9453b4b8680a7b7ef15d0727fa7d31d86062f5dbe1e',5250:'9b30dd5de7e735f2bb8d2b468e2483f4f57d790a125ccf80f6b0b80e925e17f3'}
n2={}
for lo in range(0,5858,750):
    sg=out/'s08_zero/zero'/('seg_%04d_%04d'%(lo,min(lo+750,5858)))
    p=sg/'SEG_VERIFIED.json'
    if not p.is_file():
        print('NO_SEGMENT_RECEIPT',lo)
        continue
    if lo not in pinseg:
        print('NO_PREVIOUS_PIN',lo)
        continue
    pin(p,pinseg[lo])
    rec=obj(p)
    assert rec['checkpoint_sha256']==ck
    ix=sg/'n2/LEDGER.jsonl'
    pin(ix,rec['n2_ledger_sha256'])
    for row in v.lines_of(ix):
        if row['ordinal'] in picked:
            assert row['ordinal'] not in n2
            n2[row['ordinal']]=(ix.parent/relative(row['file']),row)
n_ok=0
for k in picked:
    f=rows[k]; item=items[k];meta=item['meta']
    assert f['window_id']==meta['window_id']
    ip=rt/'full_inputs'/relative(item['file'])
    raw=ip.read_bytes()
    assert h(raw)==item['sha256']
    keys=v.key_list(meta)
    assert len(keys)==f['n_actions'] and keys[0]==(0,-1,-1)
    status='NO_LOCAL_REFERENCE'; ref=base/'ref_formal'/relative(f['file'])
    if ref.is_file():
        a,side=v.read_shard(ref,f['sha256'])
        assert v.check_keys(a,meta)==len(keys) and side['checkpoint_sha256']==ck and side['input_sha256']==item['sha256']
        status='DIRECT_MATCH'
    if k in n2:
        p,row=n2[k]
        assert row['window_id']==f['window_id']
        a,side=v.read_shard(p,row['sha256'])
        assert v.check_keys(a,meta)==len(keys) and side['seed']==20261008 and side['epsilon_m']==0 and side['batches']==v.chunks(len(keys))
        assert v.formal_sha(a,side,item,raw,20261008,ck)==f['sha256']
        status='N2_MATCH'
    n_ok+=int(status!='NO_LOCAL_REFERENCE')
    print('WINDOW',k,len(keys),1+sum(t[0]==2 for t in keys),status,f['sha256'],item['sha256'],h(v.canon(keys)),flush=True)
print('SUMMARY expected',len(picked),'matched_on_241',n_ok,'missing',len(picked)-n_ok)
print('HOLD_PREDEPLOY' if n_ok<len(picked) or any((g,'formal') not in supported for g in cards) else 'REFER_FOR_REVIEW')
PY
date -Is
