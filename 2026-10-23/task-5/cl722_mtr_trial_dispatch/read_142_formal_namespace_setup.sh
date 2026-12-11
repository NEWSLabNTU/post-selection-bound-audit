nvidia-smi -L
set -eu
CUDA_VISIBLE_DEVICES='' timeout 20s /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path

path = Path('/home/thsxw/wf_train/entry/train_entry.py')
lines = path.read_text(encoding='utf-8').splitlines()
for n in range(119, 147):
    print(f'FORMAL_NAMESPACE {n + 1}: {lines[n]}')
PY
