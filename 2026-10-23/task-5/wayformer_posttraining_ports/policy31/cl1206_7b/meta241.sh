nvidia-smi --query-gpu=index,name,uuid,memory.total,memory.free,driver_version --format=csv || exit 3
set -eu
date -Is
v=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
nice -n 19 "$v/bin/python" -IBS - <<'PY'
from pathlib import Path
import sys, hashlib, json, importlib.metadata as md
base=Path(sys.executable).parent.parent
def sha(raw):return hashlib.sha256(raw).hexdigest()
def show(tag,obj):print(tag,json.dumps(obj,sort_keys=True,separators=(',',':')))
show('PY',[sys.executable,sys.version,sha(Path(sys.executable).read_bytes())])
for d in sorted(md.distributions(path=[str(base/'lib'/('python%d.%d'%sys.version_info[:2])/'site-packages')]),key=lambda d:str(d._path)):
 if not d._path.resolve().is_relative_to(base):continue
 r=d._path/'RECORD'
 show('PKG',[d.metadata['Name'],d.version,sha(r.read_bytes()) if r.is_file() and r.resolve().is_relative_to(base) else None])
root=Path('/home/thsxw/cl788')
raw=(root/'full01_20261130_s05/full/cache/INDEX.json').read_bytes()
assert sha(raw)=='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
show('CACHE',{k:v for k,v in json.loads(raw)['bindings'].items() if k.endswith('_sha256')})
for i in (6,7,8):
 tag='full_s%02d'%i
 p=root/'wayformer_nuplan_postfit_cl1025/blindfit_wf_a01/full'/tag
 raw=(p/'binding.json').read_bytes()
 rec=json.loads((p/'public'/tag/'RECEIPT.json').read_bytes())
 b=json.loads(raw)
 assert b['mode']=='standin' and b['system']==20261000+i and rec['status']=='SUCCESS' and rec['binding_sha256']==sha(raw)
 show('BIND',[i,sha(raw),rec['handoff_sha256'],{k:b[k] for k in ('inputs','runtime','expected_fold_counts','code','system','schema')}])
PY
date -Is
