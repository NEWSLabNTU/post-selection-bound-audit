#!/usr/bin/env bash
set -euo pipefail
assets_root="${1:-/root/autodl-tmp/confirmation_assets_v1}"
env_root="/root/autodl-tmp/envs/confirmation"
source /root/miniconda3/etc/profile.d/conda.sh
if [[ ! -x "$env_root/bin/python" ]]; then
  conda create -y -p "$env_root" python=3.9.25 pip
fi
conda activate "$env_root"
python -m pip install torch==2.7.1 torchvision==0.22.1 torchaudio==2.7.1 \
  --index-url https://download.pytorch.org/whl/cu118
python -m pip install -r "$assets_root/requirements_other.txt"
python -m pip install --no-deps --no-build-isolation -e "$assets_root/nuplan-devkit"
python - <<'PY'
import sys, numpy, torch, pytorch_lightning, nuplan
print('Python:',sys.version.split()[0])
print('NumPy:',numpy.__version__)
print('PyTorch:',torch.__version__,'CUDA:',torch.version.cuda)
print('Lightning:',pytorch_lightning.__version__)
print('nuPlan:',list(nuplan.__path__))
print('GPU currently available:',torch.cuda.is_available())
PY
