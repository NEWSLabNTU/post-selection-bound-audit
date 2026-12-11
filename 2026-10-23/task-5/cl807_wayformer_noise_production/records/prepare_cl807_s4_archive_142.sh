#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from hashlib import sha256
import json
import os
from pathlib import Path
from shutil import disk_usage

base = Path('/tmp3/thsxw_wf')
volume = Path('/tmp3')
parent = base / 'cl807'
old = parent / 'r4_20261130_a01/inbox/cl807.tar.gz'
new = parent / 'r4_s04_a02'
want_sha = 'f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9'
runs = json.loads((base/'formal_v3_2/daemon_state.json').read_bytes())['runs']
third = runs['formal-s20261008-v1']
if (third['state'], (third.get('result') or {}).get('completed_epochs')) != ('finished',150):
    raise ValueError('Supplement 04 requires finished and 150 completed epochs')
if any(row['state'] == 'running' for row in runs.values()):
    raise ValueError('a registered training is running')
if parent.resolve() != parent or old.resolve() != old or parent.stat().st_dev != volume.stat().st_dev or new.exists():
    raise ValueError('unexpected task volume, source or fresh destination')
source = old.read_bytes()
if (len(source), sha256(source).hexdigest()) != (781262, want_sha):
    raise ValueError('original deployed archive differs from the authorised bytes')
if disk_usage(volume).free - len(source) < 10**12:
    raise ValueError('write-after 1 TB floor reached')
new.mkdir()
(new/'inbox').mkdir()
target = new/'inbox/cl807.tar.gz'
with target.open('xb') as file:
    file.write(source)
    file.flush()
    os.fsync(file.fileno())
reread = target.read_bytes()
available = disk_usage(volume).free
if sha256(reread).hexdigest() != want_sha or len(reread) != len(source) or available < 10**12:
    raise ValueError('archive copy SHA, size or floor differs')
print('CL807_S4_ARCHIVE_READY', json.dumps(dict(source=str(old), target=str(target),
      sha256=want_sha, bytes=len(reread), available=available), sort_keys=True), flush=True)
CL807_PY
