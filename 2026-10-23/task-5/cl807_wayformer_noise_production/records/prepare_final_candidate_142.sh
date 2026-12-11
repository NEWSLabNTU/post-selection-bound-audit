#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from shutil import disk_usage
p=Path('/tmp3/thsxw_wf/cl807/final_prepare_20261203')
if p.exists() or p.parent.resolve()!=p.parent or disk_usage(p.parent).free-1000000<10**12:raise ValueError('fresh prepare directory or disk admission failed')
p.mkdir()
print('CL807_CANDIDATE_PREPARE_READY',str(p))
PY
