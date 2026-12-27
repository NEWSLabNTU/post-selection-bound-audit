from pathlib import Path
import hashlib,json,random,sys
P=Path(__file__).resolve().parent
D=P.parent/'cl1234_mtr08_r_diagnostics'
SHA=[["R_FAILED_s08_4500_5250.jsonl","a42fd0ea280502ae9776f3e36ad906c39f1216078261cc94a5e8ad40dcd6ebd7"],["R_FAILED_s08_5250_5858.jsonl","f6766e21335663c543aa8abc05fd0176018a50f09f9563028521aa6bcad82c2b"]]
SEED=20261215
rows=[]
for name,expected in SHA:
    raw=(D/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==expected
    rows.extend(map(json.loads,raw.splitlines()))
assert len(rows)==len({r['ordinal'] for r in rows})==119
fixed=[5660,4615,5304]
assert all(not x['pass'] and x['above_1e-3'] and x['top1_same'] for x in rows)
assert [x['ordinal'] for x in rows if x['full_batches_max_six_m']>0]==[5660]
pool=sorted(x['ordinal'] for x in rows if x['ordinal'] not in fixed and x['full_batches_max_six_m']==0)
assert len(pool)==116
chosen=random.Random(SEED).sample(pool,10)
out=dict(python=sys.version.split()[0],seed=SEED,rule='sorted eligible ordinals, random.Random(seed).sample without replacement',pool_size=len(pool),pool_sha256=hashlib.sha256(json.dumps(pool).encode()).hexdigest(),fixed08=fixed,random08=chosen,seed06=[1162],s0_short_in_all=sum(x['rows']+32<128 for x in rows),sample08=[dict(ordinal=x['ordinal'],first=min(128,x['rows']+32),n1=x['rows'],tail=x['last_batch_rows']) for x in rows if x['ordinal'] in fixed+chosen])
with (P/'SAMPLE_CL1237.json').open('x') as f:json.dump(out,f,indent=2)
print(out)
