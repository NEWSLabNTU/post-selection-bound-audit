"""Shared parsing and the two derived margins for the dense07 trial (used by gate_pre.py and decide.py).

Record files are written by remote133.py: header lines, then the remote output; the script's JSON is the last
line that starts with '{'. Nothing here is typed from memory: totals and margins come from files on the PC.

Disk margin M (property 3): the largest change in other users' net use of the 133 project volume between two
consecutive readings on file, other users' change = change in available bytes + change in our ledgers' bytes.
Bytes per row: the largest sqlite_bytes / committed_rows of the 06 ledger among readings with at least 1,000 rows.
Remaining growth G = (rows left in 06 + rows left in 07) x bytes per row; 07 not started counts all its rows.
GPU margin (property 3): 07 runs the same model and entry as 06, so its steady memory is taken as the 06 writer's
current memory; the margin doubles it to cover the load transient. The co-tenant's memory is reported, not assumed.
"""
import datetime
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
R2 = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/retry_r2'
PREP = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133'
WINDOWS = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
WINDOWS_SHA = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'  # predict_ledger_133.py line 24
GPU = 'GPU-d009f623-6933-aef3-659f-46d609b322b8'


def total_rows():
    raw = WINDOWS.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == WINDOWS_SHA
    entry = (PREP / 'predict_ledger_133.py').read_text(encoding='utf-8').splitlines()[23]
    assert WINDOWS_SHA in entry, 'bound windows digest not on entry line 24'
    return sum(json.loads(x)['actions'] for x in raw.decode('utf-8').splitlines())


def ts(s):
    return datetime.datetime.fromisoformat(s)


def load(path):
    lines = Path(path).read_text(encoding='utf-8', errors='replace').splitlines()
    js = [x for x in lines if x.startswith('{')]
    return json.loads(js[-1])


def old_capacity_points():
    """(time, available bytes, our ledger bytes) for the readings taken before this trial."""
    pts = []
    t = (PREP / 'space_terminal.txt').read_text().splitlines()
    pts.append((ts(t[0].strip()), int(t[2].split()[3]), 0, 'prep133/space_terminal.txt'))
    t = (R2 / 'full_preflight.txt').read_text().splitlines()
    pts.append((ts(t[0].strip()), int(t[2].split()[3]), 0, 'retry_r2/full_preflight.txt'))
    for name in ('progress_20261207.txt',):
        j = json.loads((R2 / name).read_text().splitlines()[-1])
        pts.append((ts(j['time']), j['available_bytes'], j['sqlite_bytes'], 'retry_r2/' + name))
    return pts


def reading_point(j, name):
    ours = sum(v.get('sqlite_bytes', 0) for v in j['ledgers'].values())
    return (ts(j['start']), j['available_bytes'], ours, name)


def disk_margin(points):
    pts = sorted(points, key=lambda p: p[0])
    changes = []
    for a, b in zip(pts, pts[1:]):
        others = (a[1] - b[1]) - (b[2] - a[2])  # positive = other users took space
        changes.append(dict(from_=a[3], to=b[3], hours=(b[0] - a[0]).total_seconds() / 3600, others_used=others))
    m = max(abs(c['others_used']) for c in changes)
    return m, changes


def bytes_per_row(extra06=()):
    cands = []
    for name in ('full_progress_02.txt', 'diagnose_count.txt', 'progress_20261207.txt'):
        j = json.loads((R2 / name).read_text().splitlines()[-1])
        if j.get('committed_rows', 0) >= 1000:
            cands.append((j['sqlite_bytes'] / j['committed_rows'], 'retry_r2/' + name))
    for bytes_, rows, name in extra06:
        if rows >= 1000:
            cands.append((bytes_ / rows, name))
    return max(cands), cands


def gpu_state(j):
    line = [x for x in j['gpu']['stdout'].splitlines() if x.startswith(GPU)][0]
    _, total, free, used, util = [x.strip() for x in line.split(',')]
    apps = {}
    for x in j['gpu_apps']['stdout'].splitlines():
        u, pid, mem = [y.strip() for y in x.split(',')]
        if u == GPU:
            apps[int(pid)] = int(mem)
    return dict(total=int(total), free=int(free), used=int(used), util=int(util), apps=apps)


def rows_at(j, seed, which):
    led = j['ledgers'][str(seed)]
    point = led.get(which)
    return point
