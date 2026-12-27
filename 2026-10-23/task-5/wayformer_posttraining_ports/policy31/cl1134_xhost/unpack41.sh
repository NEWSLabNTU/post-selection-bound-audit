nvidia-smi --query-gpu=index --format=csv
set -eu
umask 077
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
date -Is
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 TMPDIR="$PWD"
nice -n 19 python3 -IBS - <<'PY'
from pathlib import Path
import hashlib,zipfile,json,re,shutil
packs={"cache0000.zip":"a82eb1f1bfa00a389931851b3e0018b3709d713a658cb53d70830b1979917ddd","cache0365.zip":"7637930f5f3465fc61d4437046ca83de82ee39fcdb82b6dfc532c1d6f4ea50ca","cache0730.zip":"c62cc5e9ace4f8e7b3399967e6023ac22783c98738ab7a5ee95455bbbf0d59a6","cache1095.zip":"e8b2ca741079db739189e33020717042f6d5272da718fd5a2f2e409ba89693a8","cache1460.zip":"a3b390252b4114cbc3c7763fdf0873cb9c193324955c77cfc389708f353702bc","cache1825.zip":"87cfa2af0161e0f421f1667155b03e02869512cf324bc17903712eb8f11536a2","cache2190.zip":"16a7f9478cc74e7f511fc5ba34f780b09f330fbf079112c521a741df5840fedf","cache2555.zip":"b332716f6913d0db29e1748dcbe77adc20247b64d47b6da05cdecfb79d30b7de"}
sha=lambda b:hashlib.sha256(b).hexdigest()
root=Path.cwd()
dest=root/'cache'
assert shutil.disk_usage(root).free>10000000000
dest.mkdir()
index='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
def put(name,b,h):
 assert sha(b)==h
 p=dest/name
 with p.open('xb') as f:f.write(b)
 assert sha(p.read_bytes())==h
for j,(name,h) in enumerate(packs.items()):
 p=root/'bundles'/name
 assert p.resolve()==p and sha(p.read_bytes())==h
 with zipfile.ZipFile(p) as z:
  if not j:
   b=z.read('INDEX.json')
   put('INDEX.json',b,index)
   rows=json.loads(b)['windows']
   assert len(rows)==len(set(r['window_id'] for r in rows))==2915
  part=rows[j*365:j*365+365]
  assert z.namelist()==(['INDEX.json'] if not j else [])+[r['window_id']+'.npz' for r in part]
  for r in part:
   n=r['window_id']+'.npz'
   assert re.fullmatch('[0-9a-f]{64}[.]npz',n)
   put(n,z.read(n),r['shard_sha256'])
 print(name,len(part),'verified')
print('CACHE',index,len(rows),sum(p.stat().st_size for p in dest.iterdir()))
PY
du -sB1 .
date -Is
