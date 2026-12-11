"""Fix the first-hour window sample for N0 (DenseTNT, 133) from the label-free window table, before any forward.

Rule (fixed here, not tuned after a run):
  strata by L_w (outside candidates): 0 | 1-10 | 11-30 | 31-60 | 61-120 | >120
  target: TARGET main-loop forwards (actions) in the sample, about 15 min per arm at 59 forwards/s
  allocation: each stratum gets round(TARGET * its share of all actions / its mean actions per window) windows, at least 2
  selection inside a stratum: ascending sha256('n0-first-hour|' + window_id), first k
  run order: round robin over strata (stratum order as above), so a partial run stays balanced
Usage: python -B pick_first_hour_windows.py WINDOWS_JSONL OUT_LIST OUT_TABLE.json
"""
import hashlib, json, sys
from pathlib import Path

TARGET = 53000
EDGES = [(0, 0), (1, 10), (11, 30), (31, 60), (61, 120), (121, 10 ** 9)]
src = Path(sys.argv[1])
rows = [json.loads(x) for x in src.read_text().splitlines()]
assert hashlib.sha256(src.read_bytes()).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
assert len(rows) == 5858


def actions(r):
    n, L = len(r['roster']) - 1, len(r['outside'])
    return 1 + 2 * n + n * L


assert sum(actions(r) for r in rows) == sum(r['actions'] for r in rows) == 3299254
total = sum(r['actions'] for r in rows)
strata, picks = [], []
for lo, hi in EDGES:
    members = [r for r in rows if lo <= len(r['outside']) <= hi]
    a = sum(r['actions'] for r in members)
    k = max(2, round(TARGET * a / total / (a / len(members))))
    chosen = sorted(members, key=lambda r: hashlib.sha256(('n0-first-hour|' + r['window_id']).encode()).hexdigest())[:k]
    nL = sum((len(r['roster']) - 1) * len(r['outside']) for r in members)
    strata.append(dict(L=[lo, hi], windows=len(members), actions=a, n_times_L=nL, sampled=k,
                       sampled_actions=sum(r['actions'] for r in chosen),
                       sampled_n_times_L=sum((len(r['roster']) - 1) * len(r['outside']) for r in chosen),
                       sampled_ids=[r['window_id'] for r in chosen]))
    picks.append([r['window_id'] for r in chosen])
order = []
for i in range(max(len(p) for p in picks)):
    order += [p[i] for p in picks if i < len(p)]
assert len(order) == len(set(order))
Path(sys.argv[2]).write_text(''.join(w + '\n' for w in order))
table = dict(source=str(src), source_sha256='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90', target_actions=TARGET,
             strata=strata, windows=len(order), sample_actions=sum(s['sampled_actions'] for s in strata),
             sample_n_times_L=sum(s['sampled_n_times_L'] for s in strata),
             list_sha256=hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest())
Path(sys.argv[3]).write_text(json.dumps(table, indent=1))
for s in strata:
    print('stratum L', s['L'], 'windows', s['windows'], 'actions', s['actions'], 'sampled', s['sampled'], 'sampled actions', s['sampled_actions'])
print('sample windows', table['windows'], 'actions (M and V0 forwards)', table['sample_actions'], 'n*L (R0 forwards)', table['sample_n_times_L'],
      'list sha256', table['list_sha256'])
