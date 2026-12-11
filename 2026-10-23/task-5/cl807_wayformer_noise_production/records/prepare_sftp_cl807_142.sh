#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from pathlib import Path
from shutil import disk_usage
import json

volume = Path('/tmp3')
parent = Path('/tmp3/thsxw_wf/cl807')
run = parent / 'r4_20261130_a01'
archive_bytes = 781262
free = disk_usage(volume).free
if free - archive_bytes < 10**12 or parent.resolve() != parent:
    raise ValueError('CL807 volume admission failed')
parent.mkdir(exist_ok=True)
if parent.stat().st_dev != volume.stat().st_dev:
    raise ValueError('CL807 parent is not on /tmp3')
run.mkdir()
(run / 'inbox').mkdir()
print('CL807_SFTP_READY', json.dumps(dict(run=str(run), inbox=str(run/'inbox'),
      available=disk_usage(run).free, reserve_bytes=10**12), sort_keys=True), flush=True)
CL807_PY
