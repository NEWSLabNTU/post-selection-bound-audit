#!/usr/bin/env bash
# CL807 seed 08 (dispatch 46d78c38 section 1 steps 2-3): create the two new roots and their inboxes for the SFTP upload.
# Writes only /tmp3/thsxw_wf/cl807/s08_gates_r1/inbox and /tmp3/thsxw_wf/cl807/s08_shard_test_r1/inbox.
set -eu
echo "=== date"; date -Iseconds
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
import json
from pathlib import Path
from shutil import disk_usage

base = Path('/tmp3/thsxw_wf')
parent = base / 'cl807'
roots = [parent / 's08_gates_r1', parent / 's08_shard_test_r1']
runs = json.loads((base / 'formal_v3_2/daemon_state.json').read_bytes())['runs']
third = runs['formal-s20261008-v1']
state = (third['state'], (third.get('result') or {}).get('completed_epochs'))
running = sorted(k for k, row in runs.items() if row['state'] == 'running')
print('CL807_S08_PREPARE_STATE', json.dumps(dict(third_seed=state, running=running, top=sorted(p.name for p in parent.iterdir()),
      free=disk_usage(parent).free), sort_keys=True), flush=True)
if parent.resolve() != parent or parent.stat().st_dev != Path('/tmp3').stat().st_dev:
    raise ValueError('unexpected volume')
if any(r.exists() for r in roots):
    raise ValueError('a seed-08 root already exists')
if disk_usage(parent).free - 10_000_000 < 10**12:
    raise ValueError('1 TB write-after floor')
for r in roots:
    r.mkdir()
    (r / 'inbox').mkdir()
    print('CL807_S08_DEST_READY', str(r), flush=True)
CL807_PY
