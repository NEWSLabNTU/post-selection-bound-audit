#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
import json
from pathlib import Path
from shutil import disk_usage

base=Path('/tmp3/thsxw_wf')
parent=base/'cl807'
work=parent/'r4_scopefix_a03'
runs=json.loads((base/'formal_v3_2/daemon_state.json').read_bytes())['runs']
third=runs['formal-s20261008-v1']
if (third['state'],(third.get('result') or {}).get('completed_epochs'))!=('finished',150):
    raise ValueError('third seed is not completed')
if any(row['state']=='running' for row in runs.values()):
    raise ValueError('a registered training is running')
if parent.resolve()!=parent or parent.stat().st_dev!=Path('/tmp3').stat().st_dev or work.exists():
    raise ValueError('unexpected volume or existing destination')
if disk_usage(parent).free-1000000<10**12:
    raise ValueError('1 TB write-after floor')
work.mkdir()
(work/'inbox').mkdir()
print('CL807_SCOPEFIX_DEST_READY',str(work),flush=True)
CL807_PY
