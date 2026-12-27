nvidia-smi --query-gpu=index --format=csv
set -e
date -Is
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1
nice -n 19 python3 -IBS - <<'PY'
import json,hashlib,zipfile,io,re,ast,struct,time
from pathlib import Path
sha=lambda b:hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':')).encode()
def bound(p,h):
 assert p.resolve()==p
 b=p.read_bytes()
 assert sha(b)==h,(p,sha(b),h)
 return b
def rows(data):
 start=data.index(b'"windows":[')+11
 assert data[start:start+1]==b'{'
 while True:
  end=data.find(b'},{',start)
  # boundaries of actions also contain objects. Use the decoder and count bytes.
  block=262144
  while True:
   buf=data[start:start+block].decode('utf-8','ignore')
   try:r,n=json.JSONDecoder().raw_decode(buf);break
   except json.JSONDecodeError:
    if start+block>=len(data):raise
    block*=2
  yield r
  start+=len(buf[:n].encode())
  if data[start:start+1]==b']':break
  assert data[start:start+1]==b','
  start+=1
def array_digests(data,n):
 vals=[]
 with zipfile.ZipFile(io.BytesIO(data)) as z:
  assert sorted(z.namelist())==['probability.npy','top1.npy','trajectory.npy']
  for k,typ,shape in [('trajectory','<f4',(n,6,60,5)),('probability','<f4',(n,6)),('top1','<i2',(n,))]:
   a=z.read(k+'.npy')
   assert a[:6]==b'\x93NUMPY'
   off=10 if a[6]==1 else 12
   dataoff=off+int.from_bytes(a[8:off],'little')
   head=ast.literal_eval(a[off:dataoff].decode())
   assert head==dict(descr=typ,shape=shape,fortran_order=False)
   vals.append(sha(memoryview(a)[dataoff:]))
 return vals
cache=json.loads(bound(Path('/home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json'),'7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'))['windows']
for seed,idx in [(20261006,'0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95'),(20261007,'e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59'),(20261008,'23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798')]:
 d=Path('/home/thsxw/cl812_s%02d_rehearsal_01/ledgers/formal'%(seed%100))
 s=time.monotonic()
 data=bound(d/'INDEX.json',idx)
 print('INDEX',seed,idx,flush=True)
 total=0
 for i,r in enumerate(rows(data)):
  wid=r['window_id']
  assert re.fullmatch('[a-f0-9]{64}',wid) and all(r[k]==cache[i][k] for k in ('window_id','key','slot_ids','candidate_ids'))
  n=len(r['actions'])
  assert r['batches']==[[j,min(j+128,n)] for j in range(0,n,128)] and n==len(r['input_sha256'])
  sh=r.pop('shard_sha256')
  arr=array_digests(bound(d/(wid+'.npz'),sh),n)
  print('REF',seed,i,wid,n,sha(canon(r)),sh,*arr)
  total+=n
 assert i+1==len(cache)
 print('DONE',seed,len(cache),total,time.monotonic()-s,flush=True)
 del data
PY
date -Is
