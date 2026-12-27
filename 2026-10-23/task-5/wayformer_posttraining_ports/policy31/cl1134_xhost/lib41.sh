nvidia-smi --query-gpu=index --format=csv
date -Is
set -e
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY'
import sys,hashlib,importlib.metadata as md
from pathlib import Path
prefix=Path(sys.executable).parent.parent
site=prefix/'lib'/('python%d.%d'%sys.version_info[:2])/'site-packages'
print(sys.executable,sys.version,site)
for pkg in sorted(md.distributions(path=[str(site)]),key=lambda x:x.name.lower()):
 print('pkg',pkg.name,pkg.version)
repo=Path('/mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj')
for root in [repo/'unitraj/models/wayformer',repo/'unitraj/models/base_model',repo/'unitraj/configs/method']:
 print('root',root,root.is_dir())
 for p in sorted(root.glob('*')):
  if (p.suffix=='.py' or 'wayformer' in p.name) and p.is_file() and p.resolve()==p:print(p.relative_to(repo),hashlib.sha256(p.read_bytes()).hexdigest())
for p in [repo/'unitraj/models/base_model/base_model.py',repo/'unitraj/models/base_model.py',repo/'unitraj/models/__init__.py',repo/'unitraj/configs/config.yaml']:
 if p.is_file() and p.resolve()==p:print(p.relative_to(repo),hashlib.sha256(p.read_bytes()).hexdigest())
PY
date -Is
