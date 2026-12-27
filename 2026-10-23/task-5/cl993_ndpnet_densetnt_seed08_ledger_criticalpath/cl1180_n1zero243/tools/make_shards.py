"""CL1180: the 5,858 windows in table order cut into 48 contiguous shards of about equal work, and each window's work.
work of a window = N1 draws x c, c = mean seconds of one S0 forward (input + model) of that window over six passes on 118 (CL1147 A, timing.jsonl), first forward of a pass left out.
Usage: python -B make_shards.py   writes shards/sNN.txt, shards/COST.json (window -> [draws, c]) and shards/SHARDS.json, all new"""
import hashlib, json
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parents[1]; CP = H.parent; T5 = CP.parent; N = 48
raw = (T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl').read_bytes(); assert hashlib.sha256(raw).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
rows = [json.loads(x) for x in raw.decode().splitlines()]; draws = {r['window_id']: (len(r['roster']) - 1) * len(r['outside']) for r in rows}; assert len(draws) == 5858 and sum(draws.values()) == 2996460
c = {w: [] for w in draws}; files = sorted((CP / 'cl1167_ndp_repeat243/data/s0_118').glob('a_*_p?/timing.jsonl')); assert len(files) == 6
for f in files:
    for t in map(json.loads, f.read_text().splitlines()):
        if t['arm'] == 'S0_0' and t['position'] > 0: c[t['window_id']].append(t['input'] + t['model'])
every = float(np.median([x for v in c.values() for x in v])); assert sum(not v for v in c.values()) == 1  # the first window of the passes takes the median of all
cost = {w: float(np.median(v)) if v else every for w, v in c.items()}; work = {w: draws[w] * cost[w] for w in draws}; total = sum(work.values())
out, cur, acc = [], [], 0.0
for r in rows:
    cur.append(r['window_id']); acc += work[r['window_id']]
    if len(out) < N - 1 and acc >= total * (len(out) + 1) / N: out.append(cur); cur = []
out.append(cur); flat = [w for x in out for w in x]; assert len(out) == N and len(flat) == len(set(flat)) == 5858 and set(flat) == set(draws)
doc = dict(table_sha256=hashlib.sha256(raw).hexdigest(), work_hours_118=total / 3600, shards=[])
for i, x in enumerate(out):
    b = ('\n'.join(x) + '\n').encode(); (H / f'shards/s{i:02d}.txt').open('xb').write(b); doc['shards'].append(dict(name=f's{i:02d}', windows=len(x), draws=sum(draws[w] for w in x), work_s=round(sum(work[w] for w in x), 1), sha256=hashlib.sha256(b).hexdigest()))
(H / 'shards/COST.json').open('x', newline='\n').write(json.dumps({w: [draws[w], round(cost[w], 6)] for w in draws}) + '\n'); (H / 'shards/SHARDS.json').open('x', newline='\n').write(json.dumps(doc, indent=1) + '\n')
d = [s['draws'] for s in doc['shards']]; k = [s['work_s'] for s in doc['shards']]
print('shards', N, 'draws', sum(d), min(d), max(d), 'work_s', min(k), max(k), 'total work hours per seed at the 118 one-process S0 speed', round(total / 3600, 2), 'mean c ms', round(1000 * total / sum(d), 2))
print('largest window draws', max(draws.values()), 'windows without draws', sum(v == 0 for v in draws.values()))
