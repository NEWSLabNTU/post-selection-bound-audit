#!/bin/bash
# CL992-S3 phase B preparation, 142 read-only probe 1 (acceptance 7ff9cd05 S1, S3).
# Reads: /home/thsxw/wf_train/entry (13 entry files: list and SHA-256);
#        MTR run cl829-mtr-nuplan-s20261006-a0002: timing_rank0.jsonl, RUN_LINEAGE.jsonl, existence of run_end_record.json; /proc/632320;
#        /tmp3/thsxw_wf/cl807 top level (names, type, mtime; no descent);
#        df -B1, free -b, nvidia-smi query (read only); existence of /tmp3/thsxw_wf/womd_v1.
# Writes nothing.  Names with truth/sealed/confirmation/judgement, folders ending in _s or with a digit followed by s are not printed.
set -u
export LC_ALL=C
echo "=== clock"; date '+%F %T %z'; hostname
echo "=== nvidia-smi"; nvidia-smi --query-gpu=index,uuid,utilization.gpu,memory.used --format=csv,noheader 2>&1 | head -8
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader 2>&1 | head -12
echo "=== df"; df -B1 /tmp3 /home /tmp 2>&1
echo "=== free"; free -b
echo "=== womd_v1"; ls -ld /tmp3/thsxw_wf/womd_v1 2>&1
echo "=== entry sha256"
( cd /home/thsxw/wf_train/entry && sha256sum -- *.py 2>&1 )
exec /usr/bin/python3 -I -S -B - <<'PY'
import json, os, re, statistics, time
from pathlib import Path
from datetime import datetime
BAD = re.compile(r'(?i)(truth|sealed|confirmation|judgement)|真值|封存')
BADDIR = re.compile(r'(?i)(_s$|\ds)')
def stamp(t): return datetime.fromtimestamp(t).astimezone().isoformat(timespec='seconds')
def safe_ls(d):
    out, hidden = [], 0
    for e in sorted(os.scandir(d), key=lambda e: e.name):
        isdir = e.is_dir(follow_symlinks=False)
        if BAD.search(e.name) or (isdir and BADDIR.search(e.name)):
            hidden += 1; continue
        st = e.stat(follow_symlinks=False)
        out.append(('d' if isdir else 'l' if e.is_symlink() else 'f', e.name, st.st_size, stamp(st.st_mtime)))
    return out, hidden
print('=== entry dir listing')
rows, hidden = safe_ls('/home/thsxw/wf_train/entry')
for r in rows: print('ENTRY_LS', *r)
print('ENTRY_LS_HIDDEN', hidden)
print('=== MTR')
out = Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002'); rid = 'bb2dada56e5546769cbf5c08950e2de9'; run = out/'runs'/rid
timing = run/'timing_rank0.jsonl'
st = timing.stat()
print('MTR_TIMING_STAT', json.dumps(dict(dev=st.st_dev, ino=st.st_ino, size=st.st_size, mtime=stamp(st.st_mtime), now=stamp(time.time()))))
for p in (run/'run_end_record.json', out/'RUN_LINEAGE.jsonl', run/'RUN_LINEAGE.jsonl'):
    print('MTR_EXISTS', str(p), p.is_file())
try:
    actual = [v.decode() for v in (Path('/proc/632320')/'cmdline').read_bytes().split(b'\0') if v]
    print('MTR_PROC', json.dumps(actual))
except FileNotFoundError:
    print('MTR_PROC absent')
rows, bad = [], 0
with timing.open() as f:
    for s in f:
        try: rows.append(json.loads(s))
        except json.JSONDecodeError: bad += 1
print('MTR_TIMING_ROWS', len(rows), 'partial', bad)
print('MTR_TIMING_KEYS', sorted(rows[-1]))
for r in rows[:2] + rows[-3:]: print('MTR_TIMING_ROW', json.dumps(r, sort_keys=True))
epochs = sorted({r['epoch'] for r in rows})
print('MTR_EPOCHS', epochs[:3], '...', epochs[-3:], 'count', len(epochs))
# step intervals within one epoch, consecutive batch_idx only (epoch-crossing intervals excluded)
iv = []
for a, b in zip(rows, rows[1:]):
    if a['epoch'] == b['epoch'] and b['batch_idx'] == a['batch_idx'] + 1:
        iv.append((b['end_s'], b['end_s'] - a['end_s'], b['batch_s'] + b.get('before_batch_s', 0.), b['batch_s'], b.get('before_batch_s', 0.)))
last = rows[-1]['end_s']
for k in range(1, 7):
    lo, hi = last - 3600 * k, last - 3600 * (k - 1)
    w = [x for x in iv if lo < x[0] <= hi]
    if w:
        print('MTR_WINDOW_ROLLING', json.dumps(dict(hours_back=k, lo=lo, hi=hi, n=len(w), median_interval=statistics.median(x[1] for x in w),
              median_batch_plus_before=statistics.median(x[2] for x in w), median_batch=statistics.median(x[3] for x in w),
              median_before=statistics.median(x[4] for x in w))))
lp = out/'RUN_LINEAGE.jsonl'
if lp.is_file():
    lin = []
    for s in lp.read_text(errors='replace').splitlines():
        try: lin.append(json.loads(s))
        except json.JSONDecodeError: pass
    kinds = {}
    for r in lin: kinds[r.get('kind')] = kinds.get(r.get('kind'), 0) + 1
    print('MTR_LINEAGE_ROWS', len(lin), json.dumps(kinds, sort_keys=True))
    for r in lin[-3:]: print('MTR_LINEAGE_TAIL', json.dumps(r, sort_keys=True)[:600])
print('=== CL807 top level')
rows, hidden = safe_ls('/tmp3/thsxw_wf/cl807')
for r in rows: print('CL807_LS', *r)
print('CL807_LS_HIDDEN', hidden)
print('=== end', stamp(time.time()))
PY
