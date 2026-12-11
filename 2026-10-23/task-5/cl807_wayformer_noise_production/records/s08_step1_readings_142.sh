#!/usr/bin/env bash
# CL807 07/08 gates dispatch 46d78c38, section 7 step 1 for seed 20261008: readings on 142 without writes.
# Derived from s07_step1_readings_142.sh. Adds: the 08 DELIVERY and its final_checkpoint.json (a small JSON record),
# the listing of the 08 checkpoints folder and the sha256 of the checkpoint file it names, and the seed-07 shard state.
# Run once through ssh142.py with --timeout 600 (the checkpoint hash reads one file of a few hundred MB).
set -u
echo "=== date"; date -Iseconds
echo "=== uptime"; uptime
echo "=== meminfo"; grep -E '^(MemTotal|MemAvailable|SwapFree):' /proc/meminfo
echo "=== df /tmp3"; df -B1 /tmp3
echo "=== gpu list"; nvidia-smi -L
echo "=== gpu compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
echo "=== cl807 top level"; ls -la --time-style=full-iso /tmp3/thsxw_wf/cl807
echo "=== 08 checkpoints folder"; ls -la --time-style=full-iso /tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints
echo "=== seed-07 cpu-shard processes"; ps -u "$(id -un)" -o pid,etime,rss,args | grep -F 'cpu-shard' | grep -v grep || echo "none"
/usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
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
R = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
S = R / 'seed_20261008'
# 1. seed-08 DELIVERY and its final checkpoint record
out['s08_delivery'] = dict(sha256=sha(S / 'DELIVERY.json'))
delivery = json.loads((S / 'DELIVERY.json').read_bytes())
fc = delivery['artefacts']['final_checkpoint']
fi = delivery['artefacts']['formal_index']
out['s08_delivery'].update(final_checkpoint=fc, formal_index=fi, method=delivery['method'], seed=delivery['seed'])
final = json.loads(Path(fc['path']).read_bytes())
out['s08_final_checkpoint'] = dict(file_sha256=sha(fc['path']), record=final)
ck = Path(final['path'])
st = ck.stat()
out['s08_checkpoint_file'] = dict(path=str(ck), bytes=st.st_size,
    mtime=datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(timespec='seconds'), sha256=sha(ck))
# 2. seed-08 formal header fields compared by run_cl807_r2.py:98-102
F8 = S / 'formal'
h = json.loads((F8 / 'HEADER.json').read_bytes())
out['s08_formal'] = dict(index_sha256=sha(F8 / 'INDEX.json'), header_sha256=sha(F8 / 'HEADER.json'),
    complete_present=(F8 / 'COMPLETE.json').is_file(),
    checkpoint_sha256=h['model']['checkpoint_sha256'], epoch=h['model']['epoch'], store=h['store'],
    batch_size=h['batch_size'], code_sha256=h['code_sha256'], cache_sha256=h['cache_sha256'],
    header_keys=sorted(h), model_keys=sorted(h['model']))
# 3. training daemon state
runs = json.loads(Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json').read_bytes())['runs']
t = runs['formal-s20261008-v1']
out['daemon'] = dict(run='formal-s20261008-v1', state=t['state'], completed_epochs=(t.get('result') or {}).get('completed_epochs'),
    running=[k for k, v in runs.items() if v.get('state') == 'running'])
# 4. certificate launches (all three seeds) and the 08 access/delivery state
out['certificate_launches'] = {s: dict(certificate=alive(R / f'seed_{s}/certificate_r7_a01/launch.json'),
                                       serial=alive(R / f'seed_{s}/serial.launch.json'))
                               for s in ('20261006', '20261007', '20261008')}
out['certificate_launches']['continuation_20261206_01'] = alive(R / 'continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.launch.json')
out['s08_access_check_sha256'] = sha(S / 'certificate_r7_a01/access_check.json')
# 5. MTR timing: median step interval per complete server-clock hour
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
out['mtr'] = dict(timing_mtime=datetime.fromtimestamp(st.st_mtime, tz).isoformat(timespec='seconds'),
    end_s_is_unix=unix, anchor_offset_s=offset, bad_lines=bad, last_row=last,
    run_end_record=(run / 'run_end_record.json').is_file(),
    hours_newest_first=[dict(hour=datetime.fromtimestamp(hb, tz).isoformat(timespec='minutes'), intervals=len(hours[hb]['gap']),
        median_interval_s=round(statistics.median(hours[hb]['gap']), 4), median_batch_plus_before_s=round(statistics.median(hours[hb]['sum']), 4))
        for hb in reversed(complete)])
# 6. CL807 seed roots and the seed-07 shard progress (names only)
top = sorted(os.listdir('/tmp3/thsxw_wf/cl807'))
out['cl807_seed_roots'] = [n for n in top if 's07' in n or 's08' in n or '20261007' in n or '20261008' in n]
G7 = Path('/tmp3/thsxw_wf/cl807/s07_gates_r1')
names = os.listdir(G7 / 'cpu_windows')
out['s07_shards'] = dict(done=sorted(n for n in os.listdir(G7 / 'cpu_shards') if n.startswith('DONE_')),
    production=sum(n.startswith('production') and n.endswith('.json') for n in names),
    rehearsal=sum(n.startswith('rehearsal') and n.endswith('.json') for n in names))
print('CL807_S08_STEP1', json.dumps(out, sort_keys=True), flush=True)
PY
echo "=== date end"; date -Iseconds
