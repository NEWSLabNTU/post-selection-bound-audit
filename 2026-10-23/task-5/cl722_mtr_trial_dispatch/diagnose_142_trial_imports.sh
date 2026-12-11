nvidia-smi -L
set -eu
CUDA_VISIBLE_DEVICES='' timeout 20s /home/thsxw/cl464/venv310/bin/python -I -S -B - <<'PY'
import re
from pathlib import Path

root = Path('/home/thsxw/wf_train/entry')
for name in ('entry_launcher.py', 'train_entry.py'):
    source = root / name
    with source.open(encoding='utf-8') as stream:
        for number, line in enumerate(stream, 1):
            if re.search(r'namespace|[Mm]oduleType|__path__|sys\.modules|unitraj\.models|unitraj\.datasets|[Nn]atten', line):
                print(f'FORMAL_IMPORT {name}:{number}: {line.rstrip()}')
PY
