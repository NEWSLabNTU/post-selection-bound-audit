nvidia-smi --query-gpu=index --format=csv
date -Is
set -eu
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
export CUDA_VISIBLE_DEVICES=
nice -n 19 python3 -IBS - <<'PY'
from pathlib import Path
import hashlib,importlib.metadata as md,json
b=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3')
p=Path.cwd()/'bindings/packages.json'
assert p.resolve()==p and hashlib.sha256(p.read_bytes()).hexdigest()=='5ed87862b3f750a852edac4d055c394f79f64556938146830abe5a25ab44c946'
bindings=json.loads(p.read_bytes())
for rel in ['lib/python*/site-packages','envs/*/lib/python*/site-packages']:
 for s in sorted(b.glob(rel)):
  if s.resolve()!=s:continue
  found=[]
  for d in md.distributions(path=[str(s)]):
   if d._path.resolve()!=d._path: continue
   k=d.metadata['Name'].lower().replace('_','-')
   if k not in bindings:continue
   f=d._path/'RECORD'
   if f.resolve()!=f or not f.is_file():continue
   h=hashlib.sha256((d.read_text('RECORD') or '').encode()).hexdigest()
   found.append((k,d.version,d.version==bindings[k]['version'],h==bindings[k]['record_sha256']))
  print(s,'packages',len(found),'version matches',sum(x[2] for x in found),'record matches',sum(x[3] for x in found),sorted(found))
PY
date -Is
