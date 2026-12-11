set -eu
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import hashlib,json,sys
from pathlib import Path
import numpy as np
base=Path('/home/thsxw/cl131')
names=['cl169_posthoc_s3/store/store_s2.npz','formal_s20261007/ledger/HEADER.json','formal_s20261007/cache_v2/HEADER.json','cl151_scoring/out/actions.csv','cl151_scoring/out/windows.csv','cl151_scoring/out/SUMMARY.json','cl152_desc/inputs/development_v2_full_recordings.csv','cl152_desc/inputs/a3_783.csv']
for name in names:
 p=base/name
 if not p.is_file(): print(json.dumps({'missing':str(p)})); continue
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''): h.update(b)
 print(json.dumps({'path':str(p),'sha256':h.hexdigest()}))
sys.path.insert(0,str(base/'formal_s20261007/code'))
from cl131 import ledger as L,cache_build as CB
lr=L._ledger_rows(str(base/'formal_s20261007/ledger'))
_,cr=CB.cache_index(str(base/'formal_s20261007/cache_v2'))
wid=sorted(lr)[0]
arrays,side=L.load_shard(str(base/'formal_s20261007/ledger'),lr[wid])
meta,carr=CB.load_window(str(base/'formal_s20261007/cache_v2'),cr[wid])
print(json.dumps({'ledger_shapes':{k:list(v.shape) for k,v in arrays.items()},'side_keys':list(side),'cache_keys':list(carr),'meta_keys':list(meta),'windows':len(lr)}))
with np.load(base/'cl169_posthoc_s3/store/store_s2.npz',allow_pickle=False) as z:
 print(json.dumps({'store_header':json.loads(bytes(z['header_json'])),'store_keys':z.files}))
print('SUMMARY', (base/'cl151_scoring/out/SUMMARY.json').read_text())
PY
