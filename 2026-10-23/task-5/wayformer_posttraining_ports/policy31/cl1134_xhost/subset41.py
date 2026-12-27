from pathlib import Path
import zipfile,json,hashlib,math
q=Path(__file__).resolve().parent
with zipfile.ZipFile(q/'inputs41/cache0000.zip') as z:b=z.read('INDEX.json')
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(b)=='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
rows=json.loads(b)['windows']
occ=[sum(x is not None for x in r['slot_ids']) for r in rows]
counts=[1+(n-1)*(1+len(r['candidate_ids'])) for r,n in zip(rows,occ)]
batches=[math.ceil(n/128) for n in counts]
# 2% of the original per-seed batch count, prefix in frozen order plus mandatory windows.
ix={occ.index(max(occ)),next(i for i,n in enumerate(counts) if n>128 and n%128)}
for i in range(len(rows)):
 if sum(batches[j] for j in ix)>=math.ceil(sum(batches)/50):break
 ix.add(i)
g=q.parents[2]/'cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_gpu.json'
gpu=json.loads(g.read_bytes())
assert len(gpu['forward_batches'])==sum(batches) and gpu['actions']==sum(counts)
for key in ['peak_reserved_bytes','peak_allocated_bytes']:
 n=max(r[key] for r in gpu['forward_batches'])
 print(key,n,n/1048576)
n=sum(batches[j] for j in ix)
out=dict(seeds=[20261006,20261007,20261008],batch=128,cache=sha(b),indices=sorted(ix),windows=[rows[i]['window_id'] for i in sorted(ix)])
p=q/'subset41.json'
with p.open('xb') as f:f.write(json.dumps(out,sort_keys=True,separators=(',',':')).encode())
print('subset',sha(p.read_bytes()),len(ix),sum(counts[j] for j in ix),n,'occupied',max(occ),'tail',next(counts[j]%128 for j in sorted(ix) if counts[j]>128 and counts[j]%128))
print('full',len(rows),sum(counts),sum(batches),'source',sha(g.read_bytes()))
print('six passes seconds at seed06 forward and wall rates, then full three seconds')
for k in ['forward_seconds','wall_seconds']:print(k,gpu[k]*6*n/sum(batches),gpu[k]*3)
print('subset raw arrays B',sum(counts[j] for j in ix)*3*(6*60*5*4+6*4+2))
