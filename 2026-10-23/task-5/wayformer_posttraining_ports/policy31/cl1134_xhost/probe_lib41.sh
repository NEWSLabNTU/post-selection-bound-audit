nvidia-smi --query-gpu=index --format=csv
date -Is
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY'
from pathlib import Path
import sys,importlib.metadata as md,hashlib
site=Path(sys.executable).parent.parent/'lib/python3.10/site-packages'
for d in md.distributions(path=[str(site)]):
 name=d.metadata['Name'].lower().replace('_','-')
 if name in 'torch scipy torchmetrics pytorch-lightning numpy pillow metadrive-simulator omegaconf scenarionet h5py hydra-core matplotlib tqdm wandb einops'.split():
  print('dist',name,d.version,hashlib.sha256((d.read_text('RECORD') or '').encode()).hexdigest())
for p in sorted(site.glob('*.pth')):
 if p.resolve()==p:
  print('pth',p.name,hashlib.sha256(p.read_bytes()).hexdigest())
  if p.name.startswith('__editable__'):print('location',p.read_text()[:210])
for p in ['unitraj/datasets/base_dataset.py','unitraj/train.py','unitraj/utils/utils.py']:
 f=Path('/mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj')/p
 if f.resolve()==f and f.is_file():print('repo',p,hashlib.sha256(f.read_bytes()).hexdigest())
PY
date -Is
