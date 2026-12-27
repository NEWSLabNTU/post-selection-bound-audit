nvidia-smi --query-gpu=index,uuid,memory.free --format=csv
set -eu
date -Is
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 19 python3 -IBS - <<'PY'
from pathlib import Path
import hashlib,json,zipfile,io,csv
R=Path.cwd()
def sha(b):return hashlib.sha256(b).hexdigest()
def read(name,h):
 p=R/name
 assert p.resolve()==p and R in p.parents
 data=p.read_bytes()
 assert sha(data)==h
 return data
sub=json.loads(read('subset41.json','d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026'))
refs=json.loads(read('refs41.json','5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296'))
index=json.loads(read('cache/INDEX.json',sub['cache']))['windows']
assert len(index)==2915
for i,r in enumerate(index):
 assert all(v[i][0]==r['window_id'] for v in refs.values())
subset=sub['indices']
keys=sub['windows']
assert [index[i]['window_id'] for i in subset]==keys
for identity in csv.DictReader(read('identity.tsv','84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579').decode().splitlines(),delimiter='\t'):
 s=identity['seed']
 read('weights/'+s+'.ckpt',identity['checkpoint_sha256'])
 rows=refs[s]
 count=total=0
 for off in range(0,len(subset),8):
  p=R/'sample'/('sample_'+s+'_'+str(off)+'.zip')
  assert p.resolve()==p
  with zipfile.ZipFile(p) as z:
   assert z.namelist()==[w+'.npz' for w in keys[off:off+8]]
   for i in subset[off:off+8]:
    w,n,meta,h,*a=rows[i]
    b=z.read(w+'.npz')
    assert sha(b)==h
    with zipfile.ZipFile(io.BytesIO(b)) as file:
     for k,x in zip(['trajectory','probability','top1'],a):
      value=file.read(k+'.npy')
      header_end=10 if value[6]==1 else 12
      off0=header_end+int.from_bytes(value[8:header_end],'little')
      assert sha(value[off0:])==x
    count+=1
    total+=n
  print('archive',p.name,p.stat().st_size,sha(p.read_bytes()))
 print(s,'sample verified',count,total,'all',len(rows),sum(x[1] for x in rows))
print('no comparison directory',not (R/'comparison').exists())
print('no pending extra references',not (R/'extra').exists())
PY
du -sB1 .
du -sb .
du -sB1 cache bundles sample weights
df -PB1 .
date -Is
