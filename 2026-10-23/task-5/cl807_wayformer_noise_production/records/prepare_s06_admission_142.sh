#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from shutil import disk_usage
p=Path('/tmp3/thsxw_wf/cl807/s06_admission_prep')
if p.exists() or p.parent.resolve()!=p.parent or disk_usage(p.parent).free-1000000<10**12:raise ValueError('admission preparation destination or disk floor differs')
p.mkdir()
print('CL807_S06_ADMISSION_PREP_READY',str(p))
PY
