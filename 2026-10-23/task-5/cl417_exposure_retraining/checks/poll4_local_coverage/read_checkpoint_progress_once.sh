nvidia-smi --query-gpu=index --format=csv,noheader -i 1
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
exec /usr/bin/timeout 25s python3 -I -B -S - <<'PY'
from pathlib import Path
import os, json, time, stat
root = Path('/home/thsxw/cl417_exposure/mx_r3/runtime/cl417-mx-s20261007-v3')
p = root / 'RUN_LINEAGE.jsonl'
assert p.resolve(strict=True) == p
with p.open('rb') as f:
    st = os.fstat(f.fileno())
    assert st.st_uid == os.getuid() and stat.S_ISREG(st.st_mode) and st.st_size < 4*1024*1024
    raw = f.read(st.st_size)
rows = [json.loads(line) for line in raw.splitlines(keepends=True) if line.endswith(b'\n')]
assert [r['run_id'] for r in rows if r.get('kind')=='run_start'] == ['a93dde243a8a4fddbdc3ff9f5bb9387b']
records = []
for r in rows:
    if r.get('kind') == 'checkpoint_complete':
        path = Path(r['checkpoint_path'])
        if root not in path.parents:
            exists = None
        else:
            exists = path.is_file() if path.resolve() == path else None
        records.append([r['epoch'], r.get('global_step'), exists, bool(r.get('checkpoint_sha256'))])
print(json.dumps(dict(asof=time.strftime('%Y-%m-%dT%H:%M:%S%z'), epochs_step_exists_digest=records, partial_tail=not raw.endswith(b'\n'))))
PY
