#!/usr/bin/env bash
# CL807 07/08 gates dispatch 46d78c38, section 7 step 1: readings on 142 without writes.
# Run once through ssh142.py with --timeout 300. Basis: the seed-06 MTR reader parsed the same timing
# file in one call (#2108 era readers finished within seconds); 300 s is a wide margin for a larger file.
set -u
echo "=== date"; date -Iseconds
echo "=== uptime"; uptime
echo "=== meminfo"; grep -E '^(MemTotal|MemAvailable|SwapFree):' /proc/meminfo
echo "=== df /tmp3"; df -B1 /tmp3
echo "=== gpu list"; nvidia-smi -L
echo "=== gpu compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
echo "=== cl807 top level"; ls -la --time-style=full-iso /tmp3/thsxw_wf/cl807
echo "=== seed-06 gate root records (names only)"; ls -1 /tmp3/thsxw_wf/cl807/r4_scopefix_a03/records | head -80
/usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime, timezone
from hashlib import sha256
import json, os, statistics, time
from pathlib import Path

def sha(p):
    h = sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def alive(path):
    if not path.is_file():
        return None
    rec = json.loads(path.read_bytes())
    try:
        cmd = [v.decode() for v in (Path('/proc') / str(rec['pid']) / 'cmdline').read_bytes().split(b'\0') if v]
    except FileNotFoundError:
        return dict(pid=rec.get('pid'), alive=False)
    return dict(pid=rec.get('pid'), alive=cmd[:len(rec['command'])] == rec['command'])

out = {}
# 1. seed-07 formal header fields compared by run_cl807_r2.py:98-102
F7 = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal')
h = json.loads((F7 / 'HEADER.json').read_bytes())
out['s07_formal'] = dict(index_sha256=sha(F7 / 'INDEX.json'), header_sha256=sha(F7 / 'HEADER.json'),
    complete_present=(F7 / 'COMPLETE.json').is_file(),
    checkpoint_sha256=h['model']['checkpoint_sha256'], epoch=h['model']['epoch'], store=h['store'],
    batch_size=h['batch_size'], code_sha256=h['code_sha256'], cache_sha256=h['cache_sha256'],
    header_keys=sorted(h), model_keys=sorted(h['model']))
# 2. training daemon state
runs = json.loads(Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json').read_bytes())['runs']
t = runs['formal-s20261008-v1']
out['daemon'] = dict(run='formal-s20261008-v1', state=t['state'], completed_epochs=(t.get('result') or {}).get('completed_epochs'),
    running=[k for k, v in runs.items() if v.get('state') == 'running'])
# 3. 08 certificate state
R = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
A = R / 'seed_20261008/certificate_r7_a01'
names = os.listdir(A / 'ledger')
js = {n[:-5] for n in names if len(n) == 69 and n.endswith('.json')}
nz = {n[:-4] for n in names if len(n) == 68 and n.endswith('.npz')}
out['s08_certificate'] = dict(terminal=(A / 'terminal.json').is_file(),
    continuation_terminal=(R / 'continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.terminal.json').is_file(),
    certificate_launch=alive(A / 'launch.json'),
    serial_launch=alive(R / 'seed_20261008/serial.launch.json'),
    continuation_launch=alive(R / 'continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.launch.json'),
    pairs=len(js & nz), expected=2915, attempt_top=sorted(os.listdir(A)))
# 4. MTR timing: median step interval per complete server-clock hour
run = Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9')
tf = run / 'timing_rank0.jsonl'
st = tf.stat()
rows, bad = [], 0
with tf.open() as f:
    for s in f:
        try:
            rows.append(json.loads(s))
        except json.JSONDecodeError:
            bad += 1
now = time.time()
last = rows[-1]
unix = abs(last['end_s'] - now) < 86400
offset = 0.0 if unix else st.st_mtime - last['end_s']
hours = {}
prev = None
for r in rows:
    if prev is not None and r['epoch'] == prev['epoch']:
        wall = r['end_s'] + offset
        hb = int(wall // 3600) * 3600
        q = hours.setdefault(hb, dict(gap=[], sum=[]))
        q['gap'].append(r['end_s'] - prev['end_s'])
        q['sum'].append(r['batch_s'] + r.get('before_batch_s', 0.0))
    prev = r
current = int(now // 3600) * 3600
complete = [hb for hb in sorted(hours) if hb + 3600 <= current][-7:]
tz = datetime.now().astimezone().tzinfo
out['mtr'] = dict(timing_inode=st.st_ino, timing_dev=st.st_dev, timing_mtime=datetime.fromtimestamp(st.st_mtime, tz).isoformat(timespec='seconds'),
    end_s_is_unix=unix, anchor_offset_s=offset, bad_lines=bad, last_row=last,
    run_end_record=(run / 'run_end_record.json').is_file(),
    hours_newest_first=[dict(hour=datetime.fromtimestamp(hb, tz).isoformat(timespec='minutes'), intervals=len(hours[hb]['gap']),
        median_interval_s=round(statistics.median(hours[hb]['gap']), 4), median_batch_plus_before_s=round(statistics.median(hours[hb]['sum']), 4))
        for hb in reversed(complete)])
lin = run.parent.parent / 'RUN_LINEAGE.jsonl'
out['mtr']['lineage_lines'] = sum(1 for _ in lin.open()) if lin.is_file() else None
# 5. seed-07 / seed-08 CL807 roots
top = sorted(os.listdir('/tmp3/thsxw_wf/cl807'))
out['cl807_seed_roots'] = [n for n in top if 's07' in n or 's08' in n or '20261007' in n or '20261008' in n]
print('CL807_S07_STEP1', json.dumps(out, sort_keys=True), flush=True)
PY
echo "=== date end"; date -Iseconds
